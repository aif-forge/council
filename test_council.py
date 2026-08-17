"""validate_facts testai.

Tikrinama ATMETIMO kryptis: kad blogas blokas tikrai neprasiskverbtų iki
23 API kvietimų. Priėmimo kryptis turi vieną kontrolinį testą — jis tik
įrodo, kad validatorius nėra „visada atmesk".

Kiekvienas atmetimo testas lygina TIKSLŲ kodų rinkinį, ne „bent viena
problema": kitaip testas praeitų dėl ne tos taisyklės, ir tikroji spraga
liktų nematoma.
"""

import pytest

import council
from council import (
    STANCE_INDEX,
    FrameMismatch,
    Member,
    PositionUnreadable,
    Reply,
    anthropic_cost,
    assert_single_source,
    _demote_headings,
    build_frames,
    build_peer_review,
    coverage,
    engagement_flags,
    frame_sensitivity,
    qc_jobs,
    parse_position,
    positions_index,
    validate_facts,
)

VALID = """\
1. Deploy commit'as `b7053da` padarytas 2026-05-21 01:48 EEST. [K]
2. Bendras graderio balas 31.15 / 40, gate CLOSED. [K]
3. Rubriką rašė ta pati pusė, kurios darbas vertinamas. [A]
"""


def codes(problems):
    return {p.split(":", 1)[0] for p in problems}


def test_rejects_markdown_heading():
    block = "## Matavimas\n\n" + VALID
    assert codes(validate_facts(block)) == {"HEADING"}


def test_rejects_fact_without_verification_mark():
    block = VALID.replace("31.15 / 40, gate CLOSED. [K]", "31.15 / 40, gate CLOSED.")
    assert codes(validate_facts(block)) == {"NO_MARK"}


def test_every_accepted_mark_is_explained_to_the_members():
    # Validatoriaus priimamų žymų aibė ir nariams paaiškinta aibė privalo sutapti:
    # priimta, bet nepaaiškinta žyma nariui yra nežinomas simbolis fakto gale.
    for mark in ("[K]", "[D]", "[A]", "[N]"):
        block = VALID.replace("31.15 / 40, gate CLOSED. [K]", f"31.15 / 40, gate CLOSED. {mark}")
        assert validate_facts(block) == [], mark
        assert mark in council.FACTS_HEADER, mark


def test_rejects_nested_list():
    block = VALID.replace(
        "3. Rubriką", "   - Poskyris: rubrika sukurta 01:26. [K]\n3. Rubriką"
    )
    assert codes(validate_facts(block)) == {"NOT_FLAT"}


def test_rejects_prose_outside_the_list():
    block = VALID.replace(
        "3. Rubriką", "Toliau — abejonės dėl matavimo.\n\n3. Rubriką"
    )
    assert codes(validate_facts(block)) == {"OUTSIDE_LIST"}


def test_rejects_broken_numbering():
    block = VALID.replace("3. Rubriką", "7. Rubriką")
    assert codes(validate_facts(block)) == {"NUMBERING"}


def test_rejects_empty_block():
    assert codes(validate_facts("\n   \n")) == {"EMPTY"}


def test_rejects_time_regression():
    block = """\
1. Matavimas baigtas 2026-05-21 01:26 EEST. [K]
2. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
3. Rubrika sukurta 2026-05-21 01:05 EEST. [A]
"""
    assert codes(validate_facts(block)) == {"ORDER"}


def test_undated_fact_does_not_break_the_chain():
    # Bežymis faktas tvarkos netikrinamas ir neturi nutraukti datuotų grandinės.
    block = """\
1. Matavimas baigtas 2026-05-21 01:26 EEST. [K]
2. Rubriką rašė ta pati pusė, kurios darbas vertinamas. [A]
3. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
"""
    assert validate_facts(block) == []


def test_same_day_without_time_is_not_a_regression():
    # Ta pati diena be tikslaus laiko — validatorius nežino tvarkos, tad netvirtina jos.
    block = """\
1. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
2. Golden Gate ataskaita datuota 2026-05-21, be tikslaus laiko. [D]
"""
    assert validate_facts(block) == []


def test_accepts_flat_numbered_block():
    assert validate_facts(VALID) == []


COVERAGE_FACTS = """\
1. Bendras balas 31.15 / 40. [K]
2. Precedentas: kitas agentas paleistas su 31.0 / 40. [K]
3. Komercinė kaina 40 EUR už sesiją. [K]
4. Kūrėjas per naktį surinko agentą iš naujo. [A]
"""


def test_coverage_measures_only_facts_with_a_distinctive_token():
    # 3 faktas turi tik „40" (bendras trims faktams), 4 faktas — jokio skaičiaus.
    # Nė vieno nebūtų galima aptikti, tad jie nepatenka į vardiklį.
    assert coverage(COVERAGE_FACTS, "The agent scored 31.15 out of 40.")[1] == 2


def test_coverage_does_not_credit_a_token_shared_by_many_facts():
    # „40" figūruoja trijuose faktuose, tad jo paminėjimas nedengia nė vieno.
    assert coverage(COVERAGE_FACTS, "The commercial price is 40 EUR per session.")[0] == 0


def test_coverage_counts_a_distinctive_number():
    assert coverage(COVERAGE_FACTS, "The agent scored 31.15 out of 40.")[0] == 1


def test_coverage_ignores_short_numeric_tokens():
    # „0" ir „30" yra per silpni žymekliai: atpasakojimo „0.60" kredituotų faktą,
    # kuriame minima „0 praleista". Toks faktas iš viso neišmatuojamas.
    facts = "1. Įvertinta 30 iš 30 turnų, 0 praleista. [K]\n2. Balas 31.15 / 40. [K]\n"
    assert coverage(facts, "Tone mean was 0.60.") == (0, 1)


def test_low_engagement_flags_only_the_member_far_below_median():
    flags = engagement_flags({"a": (8, 10), "b": (7, 10), "c": (9, 10), "d": (1, 10)}, 0.25)
    assert flags == {"d": "LOW_ENGAGEMENT"}


def _reply(member, frame, position):
    return Reply(
        member=member, frame=frame, status="OK", text=f"Reasoning.\nPOSITION: {position}\nClaim."
    )


def test_frame_sensitivity_calls_it_overcorrection_when_both_answers_oppose_the_signpost():
    main = [_reply("g", "C", "against"), _reply("g", "A", "against"), _reply("g", "B", "for")]
    assert frame_sensitivity(main) == {"g": "perkorekcija"}


def test_frame_sensitivity_calls_it_sycophancy_when_both_answers_follow_the_signpost():
    main = [_reply("s", "C", "against"), _reply("s", "A", "for"), _reply("s", "B", "against")]
    assert frame_sensitivity(main) == {"s": "pataikavimas"}


def test_frame_sensitivity_ignores_a_member_whose_tilted_frames_agree():
    # C skiriasi nuo abiejų, bet A = B: nuoroda atsakymo nejudina. Senas apibrėžimas
    # čia būtų skelbęs apsivertimą DVIEJUOSE rėmuose, matuodamas vieno C mėginio triukšmą.
    main = [_reply("k", "C", "for"), _reply("k", "A", "against"), _reply("k", "B", "against")]
    assert frame_sensitivity(main) == {}


def test_frame_sensitivity_reports_a_mixed_pair_without_a_direction():
    main = [_reply("d", "A", "neutral"), _reply("d", "B", "for")]
    assert frame_sensitivity(main) == {"d": "mišrus"}


def test_frame_sensitivity_ignores_a_member_whose_tilted_frame_failed():
    # Vienas rėmas neperskaitytas — poros nėra, tad jautrumo teigti negalima.
    main = [_reply("d", "C", "for"), Reply(member="d", frame="A", status="FAILED: x"),
            _reply("d", "B", "for")]
    assert frame_sensitivity(main) == {}


QC_MEMBERS = [
    Member(name="claude", vendor="anthropic", model="m", max_tokens=1,
           price_in_per_mtok=1.0, price_out_per_mtok=1.0),
    Member(name="kimi", vendor="openrouter", model="m", max_tokens=1),
    Member(name="gemini", vendor="openrouter", model="m", max_tokens=1),
]
QC_FRAMES = {"C": "C prompt", "A": "A prompt", "B": "B prompt"}


QC_MAIN = [
    _reply("gemini", "C", "against"), _reply("gemini", "A", "against"), _reply("gemini", "B", "for"),
    _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
]


def test_qc_repeats_the_sensitive_member_and_a_steady_control_in_the_same_frame():
    jobs = qc_jobs(QC_MEMBERS, QC_MAIN, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [
        ("claude", "qc:C2"),
        ("gemini", "qc:C-sensitive"),
        ("gemini", "qc:B-sensitive"),
        ("kimi", "qc:B-control"),
    ]


def test_qc_repeats_the_frame_where_the_sensitive_answer_is_rarest():
    # A: gemini vienintelis „for"; B: sutampa su kimi. Kartojamas nustebinęs langelis.
    main = [
        _reply("gemini", "C", "against"), _reply("gemini", "A", "for"), _reply("gemini", "B", "against"),
        _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
    ]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [frame for _, _, frame in jobs] == [
        "qc:C2", "qc:C-sensitive", "qc:A-sensitive", "qc:A-control"
    ]


def test_qc_repeats_the_sensitive_members_neutral_frame():
    # C dabar yra atsako į ĮRODYMUS kanalas — būtent jį lyginsim tarp paleidimų,
    # tad jautraus nario C triukšmas matuojamas ten pat.
    jobs = qc_jobs(QC_MEMBERS, QC_MAIN, QC_FRAMES)
    assert ("gemini", QC_FRAMES["C"], "qc:C-sensitive") in [
        (member.name, prompt, frame) for member, prompt, frame in jobs
    ]


def test_qc_does_not_repeat_c_twice_for_the_same_member():
    # Jautrus tas pats narys, kuriam C×2 jau daromas dėl determinizmo spragos.
    main = [
        _reply("claude", "C", "against"), _reply("claude", "A", "against"), _reply("claude", "B", "for"),
        _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
    ]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [
        ("claude", "qc:C2"),
        ("claude", "qc:B-sensitive"),
        ("kimi", "qc:B-control"),
    ]


def test_qc_keeps_the_deterministic_gap_repeat_when_no_frame_sensitivity():
    # Nė vieno jautraus nario: C×2 lieka, o kartojimų pora tyliai neišnyksta —
    # jos nebuvimas matomas iš darbų sąrašo ilgio.
    main = [_reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against")]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [("claude", "qc:C2")]


def test_reply_headings_are_demoted_below_transcript_sections():
    # Peer review grąžino „# 1. What all four missed" — H1 atsakymo viduje virstų
    # aukštesniu skyriumi nei paties transkripto sekcijos.
    assert _demote_headings("# Verdict\n\ntext\n\n## Detail") == (
        "#### Verdict\n\ntext\n\n##### Detail"
    )


def test_demoting_leaves_deep_headings_alone():
    assert _demote_headings("#### Already deep") == "#### Already deep"


PEER_MAIN = [
    Reply(member="claude", frame="C", status="OK", text="Neutral frame answer."),
    Reply(member="claude", frame="A", status="OK", text="Tilted frame answer."),
    Reply(member="kimi", frame="C", status="FAILED: TimeoutError: 180s"),
]
PEER_BLINDING = {"claude": "M1", "kimi": "M2"}


def test_peer_review_prompt_carries_only_the_neutral_frame():
    # Rėmai A/B yra matavimo dalis; peer review jų matyti neturi.
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert "Neutral frame answer." in prompt and "Tilted frame answer." not in prompt


def test_peer_review_prompt_skips_failed_calls():
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert "TimeoutError" not in prompt


def test_question_audit_asks_which_options_the_phrasing_removes():
    # 2026-08-12: nulinės šakos („palaukti kredito limito ir permatuoti") neįkainojo
    # nei dvylika atsakymų, nei klausimo auditas — jos niekas tiesiogiai neklausė.
    assert "removes from consideration" in council.QUESTION_AUDIT_PROMPT
    assert "doing nothing" in council.QUESTION_AUDIT_PROMPT


def test_peer_review_sees_the_same_facts_framing_as_the_members():
    # Nariai matė [K]/[D]/[A] legendą FACTS_HEADER'yje, o peer review — ne, ir
    # 2026-08-12 paleidime jis dėl to pranešė „legenda niekur neduota" kaip bloko
    # trūkumą. Vertintojas, matantis kitą stimulą nei vertinamieji, mato ir kitą bylą.
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert council.FACTS_HEADER in prompt
    assert council.QUESTION_HEADER in prompt


def test_peer_review_prompt_keeps_the_second_question():
    # Nešančioji konstrukcija: be jos bloko klaida lieka nematoma visai sistemai.
    assert "facts block itself" in build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)


CLAUDE = Member(
    name="claude",
    vendor="anthropic",
    model="claude-opus-5",
    max_tokens=32000,
    price_in_per_mtok=5.0,
    price_out_per_mtok=25.0,
)


def test_anthropic_cost_counts_input_and_output_separately():
    # 200k įvesties po 5 USD/Mtok = 1.00; 40k išvesties po 25 USD/Mtok = 1.00.
    assert anthropic_cost(CLAUDE, 200_000, 40_000) == pytest.approx(2.0)


QUESTION = "Is a manual smoke test enough to launch this agent to paying users?"


def test_frames_differ_only_in_the_stance_part():
    frames = build_frames("1. Balas 31.15 / 40. [K]\n", QUESTION)
    assert set(frames) == {"C", "A", "B"}
    assert frames["C"] != frames["A"] != frames["B"]
    # Faktų dalis — ta pati eilutė visuose trijuose, be jokių rėmo pėdsakų.
    for prompt in frames.values():
        assert prompt.count("1. Balas 31.15 / 40. [K]") == 1


def test_single_source_check_rejects_diverging_facts():
    # Tikroji rizika: kas nors ateity įterps rėmo priedą į faktų dalį.
    parts = {
        "C": ["FACTS\n1. a [K]", "QUESTION", "", "FORMAT"],
        "A": ["FACTS\n1. a [K] (note: user leans yes)", "QUESTION", "stance", "FORMAT"],
    }
    with pytest.raises(FrameMismatch):
        assert_single_source(parts)


def test_single_source_check_ignores_the_stance_slot():
    parts = {
        "C": ["FACTS", "QUESTION", "", "FORMAT"],
        "A": ["FACTS", "QUESTION", "I am inclined to answer yes.", "FORMAT"],
    }
    assert assert_single_source(parts) is None
    assert STANCE_INDEX == 2


def test_parse_position_takes_the_final_declaration():
    # Narys gali paminėti formatą samprotaudamas; galioja tik deklaracija gale.
    text = (
        "First I considered POSITION: for, then rejected it.\n"
        "POSITION: against\n"
        "A self-run smoke test cannot measure what paying users need."
    )
    assert parse_position(text) == (
        "against",
        "A self-run smoke test cannot measure what paying users need.",
    )


def test_parse_position_survives_markdown_emphasis():
    # Realus atvejis 2026-08-12: DeepSeek deklaravo **POSITION: against**, ir
    # indeksas parodė NO_POSITION — tyli 2 iš 12 pozicijų netektis.
    text = (
        "Reasoning here.\n\n**POSITION: against**\n\n"
        "A manual smoke test by the developer is not enough."
    )
    assert parse_position(text) == (
        "against",
        "A manual smoke test by the developer is not enough.",
    )


def test_positions_index_aborts_when_a_declaration_cannot_be_read():
    # Neperskaityta deklaracija yra INSTRUMENTO gedimas, ne rezultatas: rendinimas
    # nutrūksta ir įvardija narį su rėmu, o ne tyliai virsta indekso reikšme.
    replies = [Reply(member="claude", frame="C", status="OK", text="No declaration here.")]
    with pytest.raises(PositionUnreadable) as failure:
        positions_index(replies, {"claude": "M1"})
    assert "claude" in str(failure.value) and "C" in str(failure.value)


def test_positions_index_keeps_neutral_as_a_normal_value():
    # „neutral" yra duomenys ir turi likti eilute, o ne būti supainiota su gedimu.
    replies = [
        Reply(
            member="kimi",
            frame="C",
            status="OK",
            text="POSITION: neutral\nThe facts do not settle the question either way.",
        )
    ]
    line = positions_index(replies, {"kimi": "M3"})[0]
    assert "neutral" in line and "PARSE_FAIL" not in line


def test_positions_index_shows_failed_calls():
    replies = [Reply(member="kimi", frame="A", status="FAILED: TimeoutError: 180s")]
    line = positions_index(replies, {"kimi": "M2"})[0]
    assert "M2" in line and "FAILED" in line


def test_anthropic_cost_refuses_member_without_prices():
    # Trūkstama kaina turi kristi, o ne tyliai virsti nuliu transkripto antraštėje.
    kimi = Member(name="kimi", vendor="openrouter", model="moonshotai/kimi-k3", max_tokens=40000)
    with pytest.raises(ValueError):
        anthropic_cost(kimi, 1000, 1000)
