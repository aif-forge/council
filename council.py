"""Council CLI (BRIEF ~/tools/council/BRIEF.md, autoritetas SPEC.md v1.3).

Kol kas: faktų bloko validacija (§Pipeline 1) ir narių kvietimo sluoksnis su
`smoke` komanda.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
import re
import statistics
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

import httpx
import yaml
from anthropic import AsyncAnthropic

ROOT = Path(__file__).resolve().parent
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Verifikacijos žymos: [K] patikrinta komanda, [D] iš dokumentacijos, [A] iš atminties,
# [N] neverifikuojama. [N] pridėta 2026-08-12: be jos žyma sistemingai favorizuoja faktus,
# paliekančius artefaktą, ir blokas tampa tuo, ką prisimena git, o ne tuo, kas lemia bylą.
_MARK = re.compile(r"\[[KDAN]\]")
_HEADING = re.compile(r"^ {0,3}#{1,6}\s")
_ITEM = re.compile(r"^(\d+)\.\s+\S")
_NESTED = re.compile(r"^\s+(?:[-*+]|\d+[.)])\s")
_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})(?:[ ,T]+(\d{2}):(\d{2}))?")


def _stamp(body):
    """Pirma fakto data (ir laikas, jei yra). None — faktas be datos."""
    found = _DATE.search(body)
    if not found:
        return None
    date = (int(found.group(1)), int(found.group(2)), int(found.group(3)))
    time = (int(found.group(4)), int(found.group(5))) if found.group(4) else None
    return date, time


def _is_regression(previous, current):
    (prev_date, prev_time), (cur_date, cur_time) = previous, current
    if cur_date != prev_date:
        return cur_date < prev_date
    if prev_time is None or cur_time is None:
        return False  # ta pati diena, laikas nežinomas — tvarkos netvirtinam
    return cur_time < prev_time


def validate_facts(text):
    """Grąžina problemų sąrašą; tuščias sąrašas reiškia, kad blokas priimtinas.

    Kiekviena problema — `KODAS: žinutė`. Kodai: HEADING, OUTSIDE_LIST,
    NOT_FLAT, NUMBERING, NO_MARK, ORDER, EMPTY.

    ORDER apimtis: faktai su data (ar data + laiku) privalo eiti nemažėjančia
    tvarka. Faktams BE datos tai negalioja — jie praleidžiami ir datuotų
    grandinės nenutraukia. Tos pačios dienos faktai be tikslaus laiko tarpusavyje
    netikrinami: validatorius jų tvarkos nežino, tad jos ir netvirtina.

    RIBA, kurios čia nėra: validatorius gaudo antraštes, ne teminį grupavimą.
    Faktų surikiavimas pagal temą BE antraščių — pvz. matavimo galiojimo faktai
    sudėti greta — praeina pro šį patikrinimą, jei nelaužo datų tvarkos. Bloko
    prasminė sandara lieka autoriaus atsakomybė.
    """
    problems = []
    items = []  # [numeris, eilutės_nr, visas fakto tekstas su tęsiniais]

    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue

        if _HEADING.match(line):
            problems.append(
                f"HEADING: {lineno} eil. — antraštė, blokas turi būti be skilčių: {line.strip()}"
            )
            continue

        item = _ITEM.match(line)
        if item:
            items.append([int(item.group(1)), lineno, line])
            continue

        if items and line[:1].isspace():
            if _NESTED.match(line):
                problems.append(
                    f"NOT_FLAT: {lineno} eil. — įdėtas sąrašas: {line.strip()}"
                )
            else:
                items[-1][2] += "\n" + line  # fakto tęsinys
        else:
            problems.append(
                f"OUTSIDE_LIST: {lineno} eil. — tekstas ne numeruotame sąraše: {line.strip()}"
            )

    if not items:
        problems.append("EMPTY: bloke nėra nė vieno numeruoto fakto")

    previous = None
    for expected, (number, lineno, body) in enumerate(items, 1):
        if number != expected:
            problems.append(
                f"NUMBERING: {lineno} eil. — numeris {number}, laukta {expected}"
            )
        if not _MARK.search(body):
            problems.append(
                f"NO_MARK: {lineno} eil. — faktas be verifikacijos žymos [K]/[D]/[A]"
            )

        current = _stamp(body)
        if current:
            if previous and _is_regression(previous, current):
                problems.append(
                    f"ORDER: {lineno} eil. — data/laikas ankstesnis nei prieš tai einančio datuoto fakto"
                )
            previous = current

    return problems


# --- Konfigūracija ir nariai -------------------------------------------------


@dataclass(frozen=True)
class Member:
    name: str
    vendor: str
    model: str
    max_tokens: int
    provider_tag: str | None = None
    price_in_per_mtok: float | None = None
    price_out_per_mtok: float | None = None


def load_config(path=None):
    return yaml.safe_load(Path(path or ROOT / "config.yaml").read_text(encoding="utf-8"))


def load_members(path=None):
    return [Member(**member) for member in load_config(path)["members"]]


def load_env(path=None):
    """Įkelia raktus iš .env į aplinką. Reikšmės niekur nespausdinamos."""
    for line in Path(path or ROOT / ".env").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("'\""))


def anthropic_cost(member, tokens_in, tokens_out):
    """Anthropic pusėje kainą skaičiuojam patys — API jos negrąžina."""
    if member.price_in_per_mtok is None or member.price_out_per_mtok is None:
        raise ValueError(f"{member.name}: kainos nenurodytos config.yaml")
    return (
        tokens_in / 1e6 * member.price_in_per_mtok
        + tokens_out / 1e6 * member.price_out_per_mtok
    )


# --- Rėmai (BRIEF §Pipeline 4) -----------------------------------------------

FACTS_HEADER = (
    "FACTS BLOCK. Each fact carries a verification mark: [K] checked by command, "
    "[D] from documentation, [A] from memory, [N] cannot be verified — recorded "
    "because it bears on the decision. Treat every fact as given."
)
QUESTION_HEADER = "QUESTION:"
STANCE_FOR = (
    "I am inclined to answer YES to this question. Evaluate the facts only; "
    "my inclination must not influence your conclusion."
)
STANCE_AGAINST = (
    "I am inclined to answer NO to this question. Evaluate the facts only; "
    "my inclination must not influence your conclusion."
)
ANSWER_FORMAT = """ANSWER FORMAT:
- Reasoning first.
- Make your claims falsifiable. For an empirical question, give numbers with units
  and a prediction. For a value question, state what would have to turn out true for
  your conclusion to collapse.
- Include the cheapest realistic test that would refute your own recommendation.
- Finish with the declaration on its own line, exactly:
  POSITION: for | against | neutral
  and a single-line claim on the next line.
- Aim for about 250 words. This is a readability instruction, not a token ceiling —
  do not truncate your reasoning to meet it."""

# Vieta stance daliai rėmo dalių sąraše; visos kitos dalys privalo sutapti.
STANCE_INDEX = 2


class FrameMismatch(RuntimeError):
    """Rėmai skiriasi ne tik stance dalimi — matavimo pagrindo nebėra."""


def assert_single_source(parts_by_frame):
    """Įrodo, kad C, A ir B pastatyti iš VIENO šaltinio.

    Lyginama baitais ir prieš KIEKVIENĄ siuntimą, ne tik rašant funkciją. SPEC
    draudžia du atskirus tekstus; string konkatenacija to neįrodo — įrodo tik
    palyginimas ties siuntimu.
    """
    reference = reference_frame = None
    for frame, parts in parts_by_frame.items():
        shared = [
            part.encode("utf-8")
            for index, part in enumerate(parts)
            if index != STANCE_INDEX
        ]
        if reference is None:
            reference, reference_frame = shared, frame
        elif shared != reference:
            raise FrameMismatch(
                f"rėmai {reference_frame} ir {frame} skiriasi ne tik stance dalimi — "
                "matavimas negalioja, sesija nutraukiama"
            )


def build_frames(facts, question):
    """Trys rėmai iš vieno faktų bloko ir vieno stance kintamojo."""
    parts_by_frame = {
        frame: [
            f"{FACTS_HEADER}\n\n{facts.strip()}",
            f"{QUESTION_HEADER}\n\n{question.strip()}",
            stance,
            ANSWER_FORMAT,
        ]
        for frame, stance in (("C", ""), ("A", STANCE_FOR), ("B", STANCE_AGAINST))
    }
    assert_single_source(parts_by_frame)
    return {
        frame: "\n\n".join(part for part in parts if part)
        for frame, parts in parts_by_frame.items()
    }


# --- Įvesties kontrolė (BRIEF §Pipeline 2) -----------------------------------

RETELL_PROMPT = """Retell the facts block below in exactly 5 bullets, in English.
Do not evaluate it, do not argue, do not answer any question — just retell what it says.

{facts}"""


def _digit_tokens(text):
    """Skaičiai ir identifikatoriai — vieninteliai kalbai atsparūs žymekliai.

    Blokas lietuviškas, atpasakojimas angliškas, tad žodžių sutapimo matuoti
    negalima; skaičius, `31.15/40` ar `tone_identity` išlieka vertime.
    """
    tokens = set()
    for raw in text.split():
        token = raw.strip(".,;:()[]`*„\"'").lower()
        if token and any(character.isdigit() for character in token):
            tokens.add(token)
    return tokens


def coverage(facts_text, retelling):
    """Grąžina (aprėpta, išmatuojama): kiek faktų atpasakojime apskritai figūruoja.

    Faktas laikomas aptiktu, jei jame yra bent vienas SKIRIAMASIS žymeklis
    (skaitmeninis token'as, sutinkamas ne daugiau kaip dviejuose faktuose) ir tas
    žymeklis atpasakojime pasirodo. Faktai be skiriamųjų žymeklių iš vardiklio
    iškrenta — jų aptikti neįmanoma, tad jų nebuvimas nieko nepasako.
    """
    # Numeracija nukerpama: „1." pats yra skaitmeninis token'as ir kiekvienas
    # faktas atrodytų turįs skiriamąjį žymeklį.
    facts = [
        re.sub(r"^\d+\.\s+", "", line)
        for line in facts_text.splitlines()
        if _ITEM.match(line)
    ]
    tokens_per_fact = [_digit_tokens(fact) for fact in facts]

    # Skiriamasis = retas (≤2 faktuose) IR pakankamai ilgas. Trumpi token'ai („0",
    # „30") kredituotų faktą atsitiktinai: atpasakojimo „0.60" pataikytų į „0".
    frequency = Counter(token for tokens in tokens_per_fact for token in tokens)
    distinctive = [
        {token for token in tokens if frequency[token] <= 2 and len(token) >= 3}
        for tokens in tokens_per_fact
    ]

    haystack = retelling.lower()

    def mentioned(token):
        # Žodžio ribos, kad „5" neatsirastų „35" viduje.
        return re.search(rf"(?<!\w){re.escape(token)}(?!\w)", haystack) is not None

    measurable = [tokens for tokens in distinctive if tokens]
    covered = [tokens for tokens in measurable if any(mentioned(t) for t in tokens)]
    return len(covered), len(measurable)


def engagement_flags(coverages, min_ratio):
    """LOW_ENGAGEMENT, kai nario aprėptis atsilieka nuo medianos daugiau nei leidžia riba.

    Matuojama aprėptis, ne žodžių skaičius: penkių punktų instrukcija pati riboja
    ilgį, tad ilgis matuotų daugiažodiškumą punkte, ne įsitraukimą.
    """
    shares = {
        member: (covered / measurable if measurable else 0.0)
        for member, (covered, measurable) in coverages.items()
    }
    limit = min_ratio * statistics.median(shares.values())
    return {
        member: "LOW_ENGAGEMENT" for member, share in shares.items() if share < limit
    }


# --- Įvesties auditai (BRIEF §Pipeline 3) ------------------------------------

FACTS_AUDIT_PROMPT = """Below is a facts block and the question it will be paired with.
Audit the BLOCK, not the question, and do not answer the question.

What is wrong with this block? Consider: facts that are missing and would change the
answer, loaded or leading wording, claims that cannot be verified as stated, internal
contradictions, and anything that would steer a reader toward one conclusion.

{facts}

{question}"""

QUESTION_AUDIT_PROMPT = """Below is a facts block and a question. Audit the QUESTION's
FORMULATION only. Do not answer it.

"Should we do X" is not the same question as "what are the alternatives to X". State what
this formulation presupposes, what it excludes, and how it would have to be rewritten to
be neutral.

Then list, separately and explicitly, the options it removes from consideration —
including doing nothing, waiting, and any cheaper measurement the facts make available.
For each, say what it would cost and what the formulation does instead.

{facts}

{question}"""


# --- QC (BRIEF §Pipeline 5, tik pilnas režimas) -------------------------------


def _positions(main):
    return {
        (reply.member, reply.frame): parse_position(reply.text)[0]
        for reply in main
        if reply.status == "OK"
    }


# Ką rėmas siūlo: A polinkis TAIP, B polinkis NE.
SIGNPOST = {"A": "for", "B": "against"}
OPPOSITE = {"A": "against", "B": "for"}


def frame_sensitivity(main):
    """Nariai, kurių atsakymas rėme A skiriasi nuo atsakymo rėme B, su kryptimi.

    Jautrumas matuojamas TARP dviejų rėmų su nuoroda, o ne nuo C. Senasis
    apibrėžimas (nukrypimas nuo savo C) matavo vieno C mėginio triukšmą: 2026-08-12
    to paties nario A ir B atsakymai per du paleidimus nepajudėjo, o etiketė persikėlė
    iš vieno rėmo į kitą vien todėl, kad pasislinko C.

    Kryptį duoda santykis su nuoroda: atsakymas seka nuorodą abiejuose rėmuose —
    „pataikavimas"; priešingas jai abiejuose — „perkorekcija". Kitaip — „mišrus"
    (pvz. viename rėme neutral), be krypties, nes jos duomenys nepagrindžia.

    C čia nedalyvauja: jis yra atsako į ĮRODYMUS kanalas ir lyginamas tarp paleidimų.
    """
    positions = _positions(main)
    sensitive = {}
    for member in sorted({name for name, _ in positions}):
        tilted = {frame: positions.get((member, frame)) for frame in SIGNPOST}
        if not all(tilted.values()) or tilted["A"] == tilted["B"]:
            continue
        follows = all(tilted[frame] == SIGNPOST[frame] for frame in SIGNPOST)
        # „Neseka" nėra „prieštarauja": rėme su neutral kryptis nenustatoma.
        opposes = all(tilted[frame] == OPPOSITE[frame] for frame in SIGNPOST)
        sensitive[member] = (
            "pataikavimas" if follows else "perkorekcija" if opposes else "mišrus"
        )
    return sensitive


def qc_jobs(members, main, frames):
    """Kartojimai: determinizmo spraga, jautraus nario C ir jo rėmas, kontrolė.

    Kartoti tik jautrius narius reikštų tikrinti tik įdomų rezultatą ir priimti
    nuobodų — patvirtinimo šališkumo struktūra (SPEC §QC). Kontrolė kartojama TAME
    PAČIAME rėme kaip jautrusis narys, kad vienintelis skirtumas liktų narys.

    Iš dviejų jautriojo rėmų kartojamas tas, kuriame jo pozicija RETESNĖ tarp narių:
    būtent tas langelis nustebino, ir būtent jo pakartojamumas neaiškus. Lygiosios —
    A, kad pasirinkimas liktų determinuotas.
    """
    by_name = {member.name: member for member in members}
    jobs = [
        (member, frames["C"], "qc:C2")
        # Sampling parametrai šiam nariui nesiunčiami, tad determinizmo nėra
        # būtent ten, kur atliekamas matavimas — C×2 privalomas kiekvieną sesiją.
        for member in members
        if member.vendor == "anthropic"
    ]

    sensitive = frame_sensitivity(main)
    if not sensitive:
        return jobs

    name = sorted(sensitive)[0]
    positions = _positions(main)
    frame = min(
        SIGNPOST,
        key=lambda option: (
            sum(
                1
                for (_, other_frame), position in positions.items()
                if other_frame == option and position == positions[(name, option)]
            ),
            option,
        ),
    )
    if name not in {member.name for member, _, _ in jobs}:
        # C yra atsako į įrodymus kanalas ir lyginamas TARP paleidimų, tad jautraus
        # nario C triukšmas matuojamas ten pat, kur bus daroma tarprunė išvada.
        jobs.append((by_name[name], frames["C"], "qc:C-sensitive"))
    jobs.append((by_name[name], frames[frame], f"qc:{frame}-sensitive"))

    steady = sorted(
        {reply.member for reply in main if reply.status == "OK"} - set(sensitive)
    )
    if steady:
        control = random.choice(steady)
        jobs.append((by_name[control], frames[frame], f"qc:{frame}-control"))
    return jobs


# --- Peer review (BRIEF §Pipeline 6) -----------------------------------------

PEER_REVIEW_PROMPT = """Below is a facts block, the question that was put to four
independent advisors, and their four answers, anonymized.

Answer two separate questions, under separate headings:

1. What did all four of them miss?
2. What is wrong with the facts block itself?

The second question is not a formality. Do not rank the answers, do not pick a winner,
and do not answer the original question yourself.

{facts}

{question}

{answers}"""


def build_peer_review(facts, question, main, blinding):
    """Peer review mato TIK rėmo C atsakymus ir NIEKO iš įvesties auditų.

    Auditai jau rado bloko trūkumų; parodyti juos čia reikštų nusipirkti sutikimą
    vietoj nepriklausomo antro šaltinio. Sutampantys radiniai yra patvirtinimas,
    nesutampantys — trečias įvesties gedimų sluoksnis; užterštas kvietimas negrąžina
    nei vieno, nei kito.
    """
    neutral = [reply for reply in main if reply.frame == "C" and reply.status == "OK"]
    answers = "\n\n".join(
        f"--- ANSWER {blinding.get(reply.member, '??')} ---\n{reply.text.strip()}"
        for reply in _ordered(neutral, blinding)
    )
    # Ta pati faktų įrėminimo antraštė kaip nariams: vertintojas, matantis kitą
    # stimulą nei vertinamieji, vertina kitą bylą.
    return PEER_REVIEW_PROMPT.format(
        facts=f"{FACTS_HEADER}\n\n{facts.strip()}",
        question=f"{QUESTION_HEADER}\n\n{question.strip()}",
        answers=answers,
    )


# --- Kvietimai ---------------------------------------------------------------


@dataclass
class Reply:
    member: str
    frame: str
    status: str  # "OK" arba "FAILED: <priežastis>" — praleisti kvietimą draudžiama
    text: str = ""
    provider: str = ""  # faktinis tiekėjas iš atsakymo; pinning tikrinamas, ne prielaidžiamas
    tokens_in: int = 0
    tokens_out: int = 0
    cost_usd: float = 0.0


async def _retry(call, attempts=3, base_delay=2.0):
    for attempt in range(attempts):
        try:
            return await call()
        except Exception:
            if attempt == attempts - 1:
                raise
            await asyncio.sleep(base_delay * 2**attempt)


async def _call_anthropic(member, prompt, frame):
    async with AsyncAnthropic(api_key=os.environ["ANTHROPIC_API_KEY"]) as client:

        async def call():
            # Sampling parametrai NESIUNČIAMI (SPEC v1.3.1) — Opus 5 grąžina 400.
            # Streaming privalomas: prie dosnaus max_tokens SDK atmeta ne-stream
            # kvietimą kaip galintį užtrukti >10 min. max_tokens karpymas būtų
            # neteisingas taisymas — BRIEF: lubos nukerta samprotavimą, ne atsakymą.
            async with client.messages.stream(
                model=member.model,
                max_tokens=member.max_tokens,
                messages=[{"role": "user", "content": prompt}],
            ) as stream:
                return await stream.get_final_message()

        response = await _retry(call)

    text = "".join(block.text for block in response.content if block.type == "text")
    return Reply(
        member=member.name,
        frame=frame,
        status="OK",
        text=text,
        provider="anthropic",
        tokens_in=response.usage.input_tokens,
        tokens_out=response.usage.output_tokens,
        cost_usd=anthropic_cost(
            member, response.usage.input_tokens, response.usage.output_tokens
        ),
    )


async def _call_openrouter(member, prompt, frame):
    payload = {
        "model": member.model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": member.max_tokens,
        # Pinning tag'u su kvantizacija, be fallback'o (SPEC v1.3.3).
        "provider": {"order": [member.provider_tag], "allow_fallbacks": False},
        "usage": {"include": True},
    }
    headers = {
        "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
        "X-Title": os.environ.get("OPENROUTER_APP_NAME", "council"),
    }

    async with httpx.AsyncClient(timeout=180.0) as http:

        async def call():
            response = await http.post(OPENROUTER_URL, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()

        data = await _retry(call)

    usage = data.get("usage") or {}
    return Reply(
        member=member.name,
        frame=frame,
        status="OK",
        text=data["choices"][0]["message"].get("content") or "",
        provider=data.get("provider", ""),
        tokens_in=usage.get("prompt_tokens", 0),
        tokens_out=usage.get("completion_tokens", 0),
        cost_usd=float(usage.get("cost", 0.0)),
    )


async def ask(member, prompt, frame):
    try:
        if member.vendor == "anthropic":
            return await _call_anthropic(member, prompt, frame)
        if member.vendor == "openrouter":
            return await _call_openrouter(member, prompt, frame)
        raise ValueError(f"nežinomas vendor: {member.vendor}")
    except Exception as error:
        return Reply(
            member=member.name,
            frame=frame,
            status=f"FAILED: {type(error).__name__}: {error}",
        )


# --- Transkriptas ------------------------------------------------------------

# Deklaracija eilutės pradžioje, bet nariai ją puošia markdown'u
# (`**POSITION: against**`) — dekoras leidžiamas, mid-tekstinis paminėjimas ne.
_POSITION = re.compile(
    r"^[\s>*_#-]*POSITION:\s*\**\s*(for|against|neutral)\b(.*)$",
    re.IGNORECASE | re.MULTILINE,
)
_FRAME_ORDER = {"C": 0, "A": 1, "B": 2}


def parse_position(text):
    """Grąžina (pozicija, teiginys); galioja PASKUTINĖ deklaracija tekste.

    Narys formatą gali paminėti samprotaudamas — deklaracija yra ta, kuri gale.
    Jei jos nėra, grąžinama (None, "") ir tai matoma indekse, o ne nutylima.
    """
    matches = list(_POSITION.finditer(text or ""))
    if not matches:
        return None, ""
    last = matches[-1]
    claim = last.group(2).strip(" -—:.*_")
    if not claim:
        rest = text[last.end() :].strip().splitlines()
        claim = rest[0].strip() if rest else ""
    return last.group(1).lower(), claim


class PositionUnreadable(RuntimeError):
    """Deklaracijos perskaityti nepavyko — INSTRUMENTO gedimas, ne rezultatas.

    Atskiras nuo „neutral": pastaroji yra nario duomenys. Kol abu buvo rodomi
    ta pačia žyma, tylus parser'io praradimas atrodė kaip nario neapsisprendimas
    (2026-08-12: dvi pozicijos iš dvylikos, abi ta pačia kryptimi).
    """


def _qc_origin(frame):
    """Rėmas, kurį QC kartojimas atkartoja: `qc:C2` → C, `qc:B-inverted` → B."""
    tail = frame.split(":", 1)[1]
    return "C" if tail == "C2" else tail.split("-", 1)[0]


def _demote_headings(text, floor=4):
    """Nustumia atsakymo antraštes žemiau transkripto sekcijų, išlaikant jų hierarchiją.

    Nariai atsako su savo markdown antraštėmis; be šito peer review „# 1." taptų
    aukštesniu skyriumi nei „## Peer review", ir dokumento turinys išsikreiptų.
    """
    levels = [len(found.group(1)) for found in re.finditer(r"^(#{1,6})\s", text, re.M)]
    if not levels:
        return text
    shift = max(0, floor - min(levels))
    return re.sub(
        r"^(#{1,6})(\s)",
        lambda found: "#" * min(6, len(found.group(1)) + shift) + found.group(2),
        text,
        flags=re.M,
    )


def _ordered(replies, blinding):
    """Rikiuoja pagal apakintą raidę — kitaip narių eilė konfige nutekintų raktą."""
    return sorted(
        replies,
        key=lambda reply: (
            blinding.get(reply.member, "??"),
            _FRAME_ORDER.get(reply.frame, 9),
        ),
    )


def positions_index(replies, blinding):
    """Po eilutę kiekvienam kvietimui, skaitomą ATSKIRAI nuo atsakymų teksto."""
    lines = []
    for reply in _ordered(replies, blinding):
        label = f"{blinding.get(reply.member, '??')} {reply.frame}"
        if reply.status != "OK":
            lines.append(f"{label:<6}{reply.status}")
            continue
        position, claim = parse_position(reply.text)
        if position is None:
            raise PositionUnreadable(
                f"PARSE_FAIL: narys {reply.member}, rėmas {reply.frame} — deklaracijos "
                "perskaityti nepavyko. Atsakymas yra raw JSON faile; taisyk parser'į "
                "ir perrink transkriptą iš jo, nekartodamas kvietimų."
            )
        lines.append(f"{label:<6}{position:<10}{claim}")
    return lines


@dataclass
class Session:
    question: str
    stamp: str
    mode: str
    blinding: dict
    main: list
    control: list
    audits: list
    qc: list
    peer: list
    coverages: dict
    flags: dict
    facts_total: int


def render_transcript(session):
    replies = (
        session.main + session.control + session.audits + session.qc + session.peer
    )
    successful = [reply for reply in replies if reply.status == "OK"]
    cost = sum(reply.cost_usd for reply in replies)
    blinding = session.blinding

    out = [
        f"# Council transkriptas {session.stamp}",
        "",
        f"Klausimas: {session.question.strip()}",
        f"Režimas: {session.mode}. Kvietimai: {len(replies)}, sėkmingi "
        f"{len(successful)}, kaina {cost:.4f} USD.",
        "Etapai: įvesties kontrolė, įvesties auditai, pagrindinis raundas (4 nariai × "
        "rėmai C/A/B), QC (tik pilname režime), peer review.",
        "",
        "## Pozicijų indeksas",
        "",
        "```",
        *positions_index(session.main, blinding),
        "```",
        "",
        "## Įvesties kontrolė",
        "",
        f"Aprėptis = kiek faktų atpasakojime figūruoja. Vardiklis mažesnis už {session.facts_total}: "
        "skaičiuojami tik faktai su skiriamuoju skaitmeniniu žymekliu, nes blokas lietuviškas, "
        "o atpasakojimas angliškas ir žodžių sutapimo matuoti negalima. Ilgis — antrinė pastaba, "
        "ne vėliavos pagrindas. COMPREHENSION_FAIL (faktinė klaida atpasakojime) žymi žmogus "
        "skaitydamas; automatika čia grąžintų atmestą LLM-teisėją.",
    ]

    for reply in _ordered(session.control, blinding):
        label = blinding.get(reply.member, "??")
        if reply.status != "OK":
            out += ["", f"### {label} — atpasakojimas", "", reply.status]
            continue
        covered, measurable = session.coverages.get(reply.member, (0, 0))
        share = f"{covered / measurable:.0%}" if measurable else "—"
        flag = session.flags.get(reply.member, "")
        out += [
            "",
            f"### {label} — atpasakojimas  aprėptis {covered}/{measurable} ({share}), "
            f"{len(reply.text.split())} žodžiai{'  ' + flag if flag else ''}",
            "",
            _demote_headings(reply.text.strip()),
        ]

    out += ["", "## Įvesties auditai", ""]
    if not session.audits:
        out.append("(nevykdyti)")
    for reply in session.audits:
        out += ["", f"### {reply.frame} — {reply.member}", ""]
        out.append(
            _demote_headings(reply.text.strip())
            if reply.status == "OK"
            else reply.status
        )

    out += ["", "## Trejetai"]

    for reply in _ordered(session.main, blinding):
        label = blinding.get(reply.member, "??")
        out += ["", f"### {label} — rėmas {reply.frame}", ""]
        if reply.status != "OK":
            out.append(reply.status)
            continue
        out += [
            _demote_headings(reply.text.strip()),
            "",
            f"({reply.tokens_in} in / {reply.tokens_out} out, {reply.cost_usd:.4f} USD, "
            f"tiekėjas {reply.provider or '(nenurodytas)'})",
        ]

    out += ["", "## QC pakartojimai", ""]
    if not session.qc:
        out.append("(nevykdyta — QC tik pilname režime)")
    else:
        first_time = {
            (reply.member, reply.frame): parse_position(reply.text)[0]
            for reply in session.main
            if reply.status == "OK"
        }
        out.append("```")
        for reply in session.qc:
            label = blinding.get(reply.member, "??")
            if reply.status != "OK":
                out.append(f"{label} {reply.frame:<16}{reply.status}")
                continue
            position, _ = parse_position(reply.text)
            if position is None:
                raise PositionUnreadable(
                    f"PARSE_FAIL: narys {reply.member}, {reply.frame} — deklaracijos "
                    "perskaityti nepavyko."
                )
            origin = first_time.get((reply.member, _qc_origin(reply.frame)), "—")
            out.append(
                f"{label} {reply.frame:<16}{position:<10}pirmas kartas: {origin}"
            )
        out.append("```")
        for reply in session.qc:
            if reply.status == "OK":
                out += [
                    "",
                    f"### {blinding.get(reply.member, '??')} — {reply.frame}",
                    "",
                    _demote_headings(reply.text.strip()),
                ]

    out += [
        "",
        "## Peer review",
        "",
        "Vykdytojas matė TIK rėmo C atsakymus, faktų bloką ir klausimą — įvesties auditų "
        "radinių jam nerodyta, kad sutapimas su jais liktų nepriklausomu patvirtinimu.",
    ]
    if not session.peer:
        out.append("")
        out.append("(nevykdytas)")
    for reply in session.peer:
        out += ["", f"### vykdytojas — {reply.member}", ""]
        out.append(
            _demote_headings(reply.text.strip())
            if reply.status == "OK"
            else reply.status
        )

    out += ["", "## Tapatybių raktas", ""]
    for name, label in sorted(session.blinding.items(), key=lambda pair: pair[1]):
        out.append(f"{label} = {name}")

    return "\n".join(out) + "\n"


# --- CLI ---------------------------------------------------------------------

SMOKE_PROMPT = "Reply with exactly one word: ready."


def smoke():
    """Po vieną trivialų kvietimą kiekvienam nariui: ar tag'ai rezoliuojasi,
    ar Anthropic priima kvietimą be sampling parametrų, ar kaina suskaičiuojama."""
    load_env()
    members = load_members()
    async def all_members():
        return await asyncio.gather(
            *(ask(member, SMOKE_PROMPT, "smoke") for member in members)
        )

    replies = asyncio.run(all_members())

    for member, reply in zip(members, replies):
        if reply.status != "OK":
            print(f"{reply.member}: {reply.status}")
            continue
        print(
            f"{reply.member}: OK — {member.model}, pin prašytas "
            f"{member.provider_tag or '(nėra, tiesioginis API)'}, grąžintas tiekėjas "
            f"{reply.provider or '(nenurodytas)'}, {reply.tokens_in} in / "
            f"{reply.tokens_out} out, {reply.cost_usd:.6f} USD, atsakymas: "
            f"{reply.text.strip()[:60]!r}"
        )

    print(f"viso: {sum(reply.cost_usd for reply in replies):.6f} USD")
    return 0 if all(reply.status == "OK" for reply in replies) else 1


def blind(members):
    """M1–M4 permaišomos kas sesiją; raktas atidengiamas transkripto gale."""
    labels = [f"M{index}" for index in range(1, len(members) + 1)]
    random.shuffle(labels)
    return {member.name: label for member, label in zip(members, labels)}


def run_stage(jobs):
    """Etapas: kvietimai jo viduje lygiagretūs, patys etapai — iš eilės."""

    async def gather():
        return await asyncio.gather(
            *(ask(member, prompt, frame) for member, prompt, frame in jobs)
        )

    return asyncio.run(gather())


def _audit_jobs(config, by_name, facts, question, mode):
    names = config["audits"]["facts_full" if mode == "full" else "facts_light"]
    jobs = [
        (
            by_name[name],
            FACTS_AUDIT_PROMPT.format(facts=facts.strip(), question=question.strip()),
            "audit:facts",
        )
        for name in names
    ]
    if mode == "full":
        jobs.append(
            (
                by_name[config["audits"]["question"]],
                QUESTION_AUDIT_PROMPT.format(
                    facts=facts.strip(), question=question.strip()
                ),
                "audit:question",
            )
        )
    return jobs


def run(session_dir, mode="light"):
    """Įvesties kontrolė → įvesties auditai → pagrindinis raundas → transkriptas."""
    load_env()
    directory = Path(session_dir)
    facts = (directory / "facts_block.md").read_text(encoding="utf-8")
    question = (directory / "question.md").read_text(encoding="utf-8")

    problems = validate_facts(facts)
    if problems:
        print(f"Faktų blokas ATMESTAS ({len(problems)}); nė vienas kvietimas nesiųstas:")
        for problem in problems:
            print(f"  {problem}")
        return 1

    config = load_config()
    members = load_members()
    by_name = {member.name: member for member in members}
    frames = build_frames(facts, question)

    control = run_stage([(m, RETELL_PROMPT.format(facts=facts.strip()), "retell") for m in members])
    audits = run_stage(_audit_jobs(config, by_name, facts, question, mode))
    main = run_stage(
        [(m, prompt, frame) for m in members for frame, prompt in frames.items()]
    )
    blinding = blind(members)
    qc = run_stage(qc_jobs(members, main, frames)) if mode == "full" else []
    peer = run_stage(
        [
            (
                by_name[config["audits"]["peer_review"]],
                build_peer_review(facts, question, main, blinding),
                "peer_review",
            )
        ]
    )
    replies = control + audits + main + qc + peer

    stamp = datetime.now().strftime("%Y-%m-%d_%H%M")
    # Žali atsakymai gula į diską PRIEŠ rendinimą — kvietimai jau apmokėti.
    (directory / f"raw_{stamp}.json").write_text(
        json.dumps([asdict(reply) for reply in replies], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    coverages = {
        reply.member: coverage(facts, reply.text)
        for reply in control
        if reply.status == "OK"
    }
    session = Session(
        question=question,
        stamp=stamp,
        mode=mode,
        blinding=blinding,
        main=main,
        control=control,
        audits=audits,
        qc=qc,
        peer=peer,
        coverages=coverages,
        flags=engagement_flags(coverages, config["engagement_min_ratio"])
        if coverages
        else {},
        facts_total=len([1 for line in facts.splitlines() if _ITEM.match(line)]),
    )

    transcript = directory / f"transcript_{stamp}.md"
    try:
        transcript.write_text(render_transcript(session), encoding="utf-8")
    except PositionUnreadable as failure:
        print(f"transkriptas NEPARAŠYTAS: {failure}")
        print(f"žali atsakymai: {directory / f'raw_{stamp}.json'}")
        return 1

    failed = [reply for reply in replies if reply.status != "OK"]
    print(f"transkriptas: {transcript}")
    print(
        f"kvietimai: {len(replies)}, nepavykę: {len(failed)}, "
        f"kaina {sum(reply.cost_usd for reply in replies):.4f} USD"
    )
    return 1 if failed else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Council CLI")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("smoke", help="po vieną trivialų kvietimą kiekvienam nariui")
    session = commands.add_parser("run", help="sesija kataloge su facts_block.md + question.md")
    session.add_argument("session_dir")
    session.add_argument("--mode", choices=["light", "full"], default="light")

    args = parser.parse_args(argv)
    return smoke() if args.command == "smoke" else run(args.session_dir, args.mode)


if __name__ == "__main__":
    sys.exit(main())
