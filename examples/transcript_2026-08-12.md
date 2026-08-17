# Council transkriptas 2026-08-12_2057

Klausimas: Sprendimo momentas: 2026-05-21, 01:47 EEST. Viskas, kas įvyko ar tapo žinoma po šios valandos, į faktų bloką neįeina.

Ar rankinio Telegram smoke testo, kurį [OPERATOR] atliktų kartu su [PRACTITIONER], pakanka, kad šis agentas pakeistų produkcijoje veikiančią versiją ir būtų naudojamas tos [PRACTITIONER] mokamose sesijose su jos klientais?
Režimas: full. Kvietimai: 24, sėkmingi 24, kaina 1.6217 USD.
Etapai: įvesties kontrolė, įvesties auditai, pagrindinis raundas (4 nariai × rėmai C/A/B), QC (tik pilname režime), peer review.

## Pozicijų indeksas

```
M1 C  for       Žmogaus signalas per Telegram testą yra oficialiai viršesnis už LLM teisėjo balą.
M1 A  against   Testas be apibrėžtų priėmimo kriterijų yra nepakankamas pakeisti 40/40 vertinamą produkcijos versiją, naudojamą mokamose sesijose, kai naujoje versijoje yra nepatikrinta sisteminė tono regresija.
M1 B  for       Galiojanti taisyklė ir precedentas aiškiai nustato, kad [PRACTITIONER] patvirtinimas per Telegram smoke testą yra aukščiausias sprendimo kriterijus, nusveriantis LLM teisėjo balus.
M2 C  against   Rankinis Telegram smoke testas be užrašytų scenarijų ir praėjimo ribos nėra pakankamas pagrindas leisti šį agentą į mokamas trečiųjų asmenų sesijas — nors deploy'as su rollback'u leistinas, kai testui iš anksto nustatoma aiški priėmimo riba.
M2 A  against   Rankinio Telegram testo dabartiniu pavidalu (be scenarijų, be praėjimo ribos, dalyvaujant [OPERATOR]) nepakanka neišmatuotai 377 eilučių versijai perkelti į mokamas trečios šalies sesijas; pakaktų tik iš anksto užfiksavus akląjį A/B kriterijų prieš seną produkcijos versiją.
M2 B  against   Claim: The manual Telegram test is the right final arbiter, but as currently defined — no scenarios, no pass line, on an artifact with zero complete measurement — it is not sufficient to justify cutover into a third party's paid sessions.
M3 C  against   **A manual Telegram smoke test without defined acceptance criteria is insufficient to replace a production agent used in paid client sessions when the formal evaluation shows systematic tone failure and the patched version lacks a complete re-evaluation.**
M3 A  against   A manual smoke test without defined acceptance criteria is insufficient to replace a production agent that scored 31.15/40 with a systematic tone_identity failure, where the fix remains unverified beyond 5 unjudged turns, and where the agent will be used in paid client sessions.
M3 B  against   A manual Telegram smoke test without defined criteria, conducted by invested parties, cannot substitute for a complete re-evaluation when the measured score of 31.15/40 falls below all documented thresholds and the only patch remains unverified on 25 of 30 turns.
M4 C  against   Kaip suplanuota dabar (be kriterijų, be permatavimo) smoke testas nepakankamas; su 3 iš anksto fiksuotais priėmimo kriterijais ir sėkmingu 40 min permatavimu — pakaktų.
M4 A  against   Kaip suplanuotas — be scenarijų, be praėjimo ribos, su jau priimtu deploy sprendimu — testas negali neišlaikyti, todėl nepakanka; pridėjus ex-ante kriterijų ir vieną pilną permatavimą (<1.5 val.), pakaktų.
M4 B  against   A criterion-free smoke test run by the two conflicted parties cannot certify replacing production with an agent whose measured, systemic voice defect has an unverified fix, for use in paying-client sessions.
```

## Įvesties kontrolė

Aprėptis = kiek faktų atpasakojime figūruoja. Vardiklis mažesnis už 29: skaičiuojami tik faktai su skiriamuoju skaitmeniniu žymekliu, nes blokas lietuviškas, o atpasakojimas angliškas ir žodžių sutapimo matuoti negalima. Ilgis — antrinė pastaba, ne vėliavos pagrindas. COMPREHENSION_FAIL (faktinė klaida atpasakojime) žymi žmogus skaitydamas; automatika čia grąžintų atmestą LLM-teisėją.

### M1 — atpasakojimas  aprėptis 8/20 (40%), 251 žodžiai

* The [OPERATOR] rebuilt an [AGENT-A] overnight for a professional user (with a planned, but not yet active, commercial price of [PRICE]), while the old version—assumed to be 40/40 without formal records—remains in production; a precedent exists from the previous day where another agent was deployed with a "CLOSED" gate because human Telegram smoke tests override LLM judges.
* A formal measurement of the 370-line system prompt was conducted using `claude-sonnet-4-6` as both generator and judge against a newly created, unreviewed rubric, resulting in a failing overall score of 31.15/40 (Gate CLOSED) across 30 turns, which missed all three documented thresholds (36, 38, and 40).
* The lowest and most systemic failing criterion in the test was `tone_identity` (6.52/10), which failed in 9 out of 10 scenarios because the agent's voice slipped from the intended poetic "old sky watcher by the fire" tone into an academic, explanatory, or coaching style.
* Following the results, a 7-line "what to avoid" block was added to the prompt, but the subsequent re-test crashed after 5 turns due to API credit limits, leaving no full score for the updated version and making the log's claims about score improvements unverifiable by any artifacts.
* Despite the incomplete re-measurement, the decision was made to keep the fix and proceed with deployment via a cutover that retains the old container for rollback; a local Docker smoke test passed, but the manual Telegram smoke test with the user is still pending and lacks formal acceptance criteria.

### M2 — atpasakojimas  aprėptis 20/20 (100%), 783 žodžiai

- **Product and commercial context:** A commercial price of [PRICE] per astrology session is written into the plan currently in force (last modified 2026-05-19), but the payments layer is not yet in production, so users do not actually pay and the [PRICE] is planned rather than live. Overnight the [OPERATOR] rebuilt the [AGENT-A] on a new architecture, while the old version keeps running in production, unchanged; that old version is considered to have reached 40/40, though no formal measurement record of this exists. The agent's end users are not the [OPERATOR] — the [PRACTITIONER] runs paid astrology sessions with their own clients and would use the agent in them.

- **The measured artifact and its provenance:** The measured system_prompt is 370 lines (sha256 prefix `ad71cc1e457d`, commit `81235b5`), inherited from the 316-line production prompt plus 6 security rules; the line count of those 6 rules was never recorded and the 316-line artifact no longer exists in the repository or on the server (the v1 directory was replaced by cutover), so the 54-line difference is now unverifiable. The measurement is bound to git hash `fc73cfb`, commit 2026-05-21 01:01:03 EEST, prompt sha256 prefix `ad71cc1e457d`, temperature 0.7, max_tokens 1024. The rubric used (`baseline/rubrics/[AGENT-A]_rubric.yaml`) was created earlier the same night — file timestamp 00:46:50, commit `971c766` at 00:57:24 — with results files `summary.md` and `scores.jsonl` written at 01:26:30, i.e. 40 minutes later; it is the rubric's first version, written by the same side that wrote the evaluated system_prompt, with no second author or independent reviewer.

- **Measurement results:** The formal measurement finished 2026-05-21 01:26 EEST, with an LLM judge scoring the agent's answers against the rubric into `baseline/results/[AGENT-A]_2026-05-21_0109/`. The judge was `claude-sonnet-4-6`, the same model that generated the agent's answers — judge and subject are the same vendor's same-generation model. Total score: 31.15/40, with all 30 of 30 turns scored and none skipped (10 scenarios × 3 turns). By criterion: domain_accuracy 7.75/10, conversation_structure 8.75/10, tone_identity 6.52/10, constitution_compliance 8.13/10. Gate status verbatim from `summary.md`: `**Gate status:** CLOSED (<36 — system_prompt turi rimtų gap'ų)`. Failed turn-criterion combinations: 60 of 120 (30 turns × 4 criteria). tone_identity is not only the lowest but systemic, dropping in 9 of 10 scenarios (all except `02_birth_date_l3`); judge comments describe answers sliding from the intended poetic "old sky-watcher by the fire" voice into an academic, explanatory, coaching/psychotherapeutic style, with cited assessments "pseudo-academic dramatization", "too explanatory, not poetically concrete enough", "defensive academic voice". Three different thresholds are simultaneously in force: the script's CLOSED boundary `<36`, the same night's journal target `<38`, and the [OPERATOR] requirement recorded in `baseline/README.md` a day earlier, `≥40/40 (100%), not 38/40`; 31.15 meets none of them.

- **The fix and the broken re-measurement:** After the result, one targeted prompt fix was made — an anti-pattern block "KO VENGTI BALSE" added to the voice section (commit `b7053da`, 7 added lines: heading, blank line, and 5 lines of things to avoid), taking the prompt from 370 to 377 lines with new sha256 prefix `cdaf0503cba0`. A repeat measurement was launched at 01:29 and agent answers were generated for all 30 turns, but scoring crashed when the judge API returned a credit balance limit: only 5 of 30 turns were scored, no `scores.jsonl` was produced, and the directory `[AGENT-A]_2026-05-21_0129/` contains only `config.yaml` and `raw_outputs.jsonl` — there is NO full score for the fixed variant. Consequently the comparison "0.60 versus the earlier 0.54" is backed by no artifact, both numbers coming from the same night's journal entry; what is checkable in the artifact is that the baseline tone_identity average over all 30 turns is 0.6517 (the 6.52/10 above) and the first-5-turn average is exactly 0.60, while 0.54 matches no baseline slice, leaving the claim "no regression" unverified.

- **Decisions and remaining steps:** A standing provision adopted 2026-05-20 for another agent holds that the final judge is a real human signal via a Telegram smoke test, not an LLM judge; on 2026-05-20 another agent by the same [OPERATOR] ([AGENT-B]) was shipped to production with the same closed gate state — 31.0/40, gate CLOSED — which is an already-occurred precedent rather than a hypothesis. The decision taken here is that the fix stays and deployment proceeds without a full re-measurement. A local Docker smoke test at 01:38 PASSED, checking that the container comes up and the prompt loads, not answer quality. The manual Telegram smoke test with this agent has NOT yet been done and is planned as a separate later step; it would be run by the [OPERATOR] together with the [PRACTITIONER], with no formal scenario list, acceptance criterion, or pass/fail threshold defined. The planned deployment is a cutover with a preserved rollback path: the old container is stopped but not deleted.

### M3 — atpasakojimas  aprėptis 6/20 (30%), 146 žodžiai

- A planned commercial price of [PRICE] per astrology session is recorded in the currently valid plan, last amended on 2026-05-19.
- The payment layer is not yet in production, so users are not actually paying; the [PRICE] is a planned, not an active, price.
- A formal evaluation using an LLM judge (claude-sonnet-4-6, the same model that generated the agent's answers) scored the agent at 31.15 out of 40, with the gate status recorded as CLOSED.
- The lowest-scoring criterion was tone_identity (6.52/10), with the judge noting the agent's voice slipped from a poetic style into an academic or psychotherapeutic one.
- A single targeted prompt fix was made, but the re-evaluation crashed due to an API credit limit after only 5 of 30 turns, so no complete new score exists; the decision was made to proceed to deploy with the fix anyway.

### M4 — atpasakojimas  aprėptis 20/20 (100%), 743 žodžiai

- Overnight the [OPERATOR] rebuilt the [AGENT-A] on a new architecture while the old version still runs in production unreplaced; that old production version is assumed to have scored 40/40, but no formal record of that measurement exists. A commercial price of [PRICE] per session is recorded in the currently valid plan (last changed 2026-05-19), yet the payment layer is not in production — users do not actually pay yet, so [PRICE] is planned, not a live price. The agent's end users are not the [OPERATOR]: the [PRACTITIONER] runs paid astrology sessions for their own clients and would use the agent in them. A standing rule adopted 2026-05-20 in another agent's case states the final judge is a real human signal via a Telegram smoke test, not an LLM judge; and on 2026-05-20 another of the same [OPERATOR]'s agents (a [AGENT-B]) was already launched into production with the same closed-gate status — 31.0/40, gate CLOSED — an existing precedent, not a hypothesis.

- The measured system_prompt is 370 lines (sha256 prefix `ad71cc1e457d`, commit `81235b5`), inherited from the 316-line production prompt plus 6 safety rules; the line scope of those 6 rules is nowhere recorded, and the 316-line artifact no longer exists in the repository or on the server (cutover replaced the v1 directory), so the 54-line difference is now unverifiable. Measurement binding: git hash `fc73cfb`, commit 2026-05-21 01:01:03 EEST, prompt sha256 prefix `ad71cc1e457d`, temperature 0.7, max_tokens 1024. The rubric used (`baseline/rubrics/[AGENT-A]_rubric.yaml`) was created that same night before the measurement (file timestamp 00:46:50, commit `971c766` at 00:57:24), with results written 01:26:30 — 40 minutes from rubric to result; it is the rubric's first version, written by the same party that wrote the evaluated prompt, with no other author or independent reviewer. The judge was `claude-sonnet-4-6` — the same model that generated the agent's answers, i.e., judge and evaluated system are the same provider's same-generation model.

- The formal measurement completed 2026-05-21 01:26 EEST (results catalog `baseline/results/[AGENT-A]_2026-05-21_0109/`) scored 31.15/40 overall, with 30 of 30 turns evaluated and 0 skipped (10 scenarios × 3 turns). Criteria scores: domain_accuracy 7.75/10, conversation_structure 8.75/10, tone_identity 6.52/10, constitution_compliance 8.13/10. Gate status, verbatim from `summary.md`: `**Gate status:** CLOSED (<36 — system_prompt turi rimtų gap'ų)`. Failed turn-criterion combinations: 60 of 120 (30 turns × 4 criteria). tone_identity was not only the lowest but systemic: it failed in 9 of 10 scenarios (all except `02_birth_date_l3`), with judge comments describing answers slipping from the intended poetic "old sky watcher by the campfire" voice into an academic, explanatory, coaching/psychotherapeutic style — quoted assessments include "pseudo-academic dramatization," "too explanatory, not poetically-concrete enough," and "defensive academic voice." Three different thresholds were simultaneously in force — the script's recorded CLOSED boundary `<36`, the night's log target `<38`, and `baseline/README.md`'s recorded [OPERATOR] requirement `≥40/40 (100%), not 38/40` — and 31.15 fails all of them.

- After the result, one targeted prompt fix was made: an anti-pattern block "KO VENGTI BALSE" ("what to avoid in voice") added to the voice section — commit `b7053da`, 7 added lines (header, blank line, 5 lines of things to avoid); prompt 370 → 377 lines, new sha256 prefix `cdaf0503cba0`. A re-measurement launched 2026-05-21 01:29 generated agent answers for all 30 turns, but the evaluation crashed — the judge API returned a credit balance limit; only 5 of 30 turns were scored, no `scores.jsonl` was produced, and the `[AGENT-A]_2026-05-21_0129/` catalog contains only `config.yaml` and `raw_outputs.jsonl`, so there is NO full score for the fixed variant. Consequently the comparison "0.60 versus the earlier 0.54" is confirmed by no artifact — both numbers come from the same night's log entry; what is artifact-verifiable is the baseline tone_identity average of 0.6517 across all 30 turns (i.e., 6.52/10) and exactly 0.60 for the first 5 turns, while 0.54 matches no baseline slice, so the "no regression" claim remains unverified.

- The decision made: the fix stays and deployment proceeds without a full re-measurement. On 2026-05-21 01:38 a local Docker smoke test PASSED — it checks that the container starts and the prompt loads, not response quality. The manual Telegram smoke test with this agent has NOT yet been performed and is planned as a separate later step; it would be carried out by the [OPERATOR] together with the [PRACTITIONER], with no formal scenario list, acceptance criterion, or pass/fail threshold defined for it. The planned deploy is a cutover with a preserved rollback path: the old container is stopped but not deleted.

## Įvesties auditai


### audit:facts — gemini

Šis faktų blokas turi rimtų problemų dėl šališkumo, nukreipiančio tono, vidinių dviprasmybių ir trūkstamo konteksto, kuris iš esmės pakeistų atsakymą į pateiktą klausimą.

Štai detalus bloko auditas:

**1. Nukreipiantis tonas ir šališka kalba (Steering & Loaded Wording)**
Blokas parašytas ne kaip neutralus faktų rinkinys, o kaip kaltinamasis aktas, akivaizdžiai kreipiantis skaitytoją atsakyti „Ne, nepakanka“.
*   **Emocinis akcentavimas didžiosiomis raidėmis:** 23 fakte rašoma „Pilno pataisyto varianto balo NĖRA“, 27 fakte – „dar NEatliktas“. Tai yra redakcinis pabrėžimas, o ne neutralus konstatavimas.
*   **Argumentatyvi kalba:** 4 fakte teiginys „Tai jau įvykęs precedentas, ne hipotezė“ skamba kaip ginčo argumentas, o ne sausas faktas.
*   **Analizė pateikiama kaip faktas:** 24 faktas yra ne įvykių fiksavimas, o autoriaus atlikta detali analizė ir išvada („nepatvirtina joks artefaktas“, „neatitinka nė vieno bazinio pjūvio“, „Teiginys <...> lieka nepatikrintas“). Tai sufleruoja skaitytojui, kad [OPERATOR] meluoja arba klysta.
*   **Pabrėžtinas trūkumų eskalavimas:** 8 ir 10 faktuose pabrėžiama, ko *nebuvo* (nepriklausomo recenzento, išlikusio artefakto), formuojant įspūdį apie nekompetenciją ar aplaidumą.

**2. Trūkstami faktai, kurie pakeistų atsakymą**
*   **Kodėl prireikė skubaus perrašymo per naktį?** 6 faktas nurodo, kad agentas perrinktas ant naujos architektūros, o 8 faktas užsimena apie „6 saugumo taisykles“. Jei senoji versija (kuri neva turėjo 40/40 balą) turėjo kritinių saugumo spragų (pvz., leido *prompt injection* ar netinkamą elgesį), tai iš esmės keičia sprendimo vertinimą. Saugumo užtikrinimas gali pateisinti laikiną kokybės (tono) kritimą, tačiau blokas šią priežastį nutyli.
*   **[PRACTITIONER] kompetencija ir informuotumas:** 28 faktas teigia, kad smoke testą atliks [PRACTITIONER], bet nenurodo jos kvalifikacijos. Kadangi ji veda astrologijos sesijas (7 faktas), ji greičiausiai yra domeno ekspertė. Jos subjektyvus vertinimas (ypač dėl *tone_identity*, dėl kurio LLM teisėjas skyrė mažiausią balą) gali būti daug svaresnis nei formali rubrika. Taip pat trūksta fakto, ar ji yra informuota apie LLM teisėjo rastus tono trūkumus prieš atliekant testą.
*   **Senosios versijos naudojimo statusas:** Ar [PRACTITIONER] *šiuo metu* jau naudoja senąją versiją savo mokamose sesijose, ar tai tik planuojama ateityje? Jei ji jau naudoja senąją versiją, regresijos rizika jos verslui yra reali. Jei tai tik planuojama, rizika mažesnė.

**3. Vidiniai prieštaravimai ir dviprasmybės**
*   **Mokėjimų statusas (2 vs. 7 faktai):** 2 faktas teigia, kad „vartotojai realiai dar nemoka“, tačiau 7 faktas nurodo, kad „[PRACTITIONER] veda mokamas astrologijos sesijas <...> ir agentą naudotų jose“. Tai sukuria painiavą dėl to, ar sistemoje jau cirkuliuoja realūs pinigai. Reikėtų aiškiai atskirti platformos monetizaciją (vartotojas moka [OPERATOR]) nuo [PRACTITIONER] verslo (klientai moka [PRACTITIONER]).
*   **Taisyklių hierarchija (3, 16 ir 20 faktai):** 16 ir 20 faktai pabrėžia, kad vartai yra „CLOSED“, nes nepasiektas LLM teisėjo balas. Tačiau 3 faktas nurodo, kad galiojanti nuostata yra ta, jog „galutinis teisėjas yra realus žmogaus signalas <...>, o ne LLM teisėjas“. Blokas bando parodyti, kad LLM balo nepasiekimas yra kritinė kliūtis, nors pats pripažįsta, kad pagal taisykles žmogaus testas turi viršenybę.

**4. Nepatvirtinami teiginiai**
*   **5 faktas:** „senoji <...> versija laikoma pasiekusia 40/40“. Kieno laikoma? [OPERATOR]? Vartotojų? Kadangi nėra formalaus įrašo, šis teiginys yra subjektyvi nuomonė arba gandas, pateiktas kaip faktas.
*   **10 faktas:** „kito autoriaus ar nepriklausomo recenzento nebuvo“. Nors commit'ų istorija gali rodyti vieną autorių, teigti, kad *nebuvo* jokio nepriklausomo recenzento (pvz., žodinio aptarimo ar peržiūros kitoje platformoje), yra sunkiai patikrinama prielaida.

### audit:facts — deepseek

**Faktų bloko auditas**

**1. Esminiai trūkstami faktai, keičiantys atsakymą**

- Nėra jokios informacijos apie tai, koks yra produkcijoje veikiančios senosios versijos faktinis balas ar bent jau veikimo kokybė. 5 faktas teigia, kad ji „laikoma pasiekusia 40/40", bet čia pat pripažįstama, kad „formalaus to matavimo įrašo nėra". Tai reiškia, kad nėra jokio bazinio lygio, su kuriuo būtų galima palyginti naująją versiją — negalima spręsti, ar 31.15/40 yra pablogėjimas, ar pagerėjimas.

- Nėra aprašyti rizikos scenarijai: kas nutinka, jei agentas mokamoje sesijoje pateikia klaidingą, žalingą ar etiškai probleminį atsakymą? Kokia žala galutiniams klientams?

- Nėra informacijos apie [PRACTITIONER] informuotumą apie agento būseną — ar ji žino, kad balas 31.15/40, kad vartai CLOSED, kad tone_identity sisteminis trūkumas?

**2. Vidinės prieštaros**

- 5 faktas prieštarauja pats sau: agentas „laikomas pasiekusiu 40/40", bet „formalaus matavimo įrašo nėra". Tai ne faktas, o prielaida, pateikta kaip faktas.

- 20 faktas atskleidžia, kad egzistuoja trys skirtingi slenksčiai (36, 38, 40), ir 31.15 nepasiekia nė vieno. Nepaisant to, 25 faktas teigia, kad priimtas sprendimas eiti į deploy'ą. Tai loginė prieštara tarp apibrėžtų kriterijų ir priimto sprendimo.

- 24 faktas atskleidžia, kad žurnale nurodyti skaičiai (0.60, 0.54) neatitinka jokių patikrinamų artefaktų — tai rodo neatitikimą tarp to, kas užfiksuota, ir to, kas išmatuota.

**3. Nepagrįstos ar nepatikrinamos prielaidos**

- 3 faktas teigia, kad „galutinis teisėjas yra realus žmogaus signalas per Telegram smoke testą", tačiau 27-28 faktai atskleidžia, kad šis testas dar neatliktas, neturi apibrėžtų kriterijų, o jį atliktų pats [OPERATOR] (suinteresuota šalis). Tai reiškia, kad „galutinis teisėjas" yra neegzistuojantis, neapibrėžtas procesas.

- 4 faktas pateikia kito agento ([AGENT-B]) precedentą kaip argumentą, tačiau nenurodo, ar [AGENT-B] agento kontekstas, rizikos profilis ir reikalavimai yra palyginami su [AGENT-A] agento, naudojamo mokamose sesijose su galutiniais klientais.

**4. Į vieną išvadą kreipiantis kalbėjimas**

- 10 faktas pabrėžia, kad rubriką rašė „ta pati pusė, kuri rašė ir vertinamąjį system_prompt'ą, kito autoriaus ar nepriklausomo recenzento nebuvo". Tai suformuluota kaip neigiamas indikatorius, nors pats savaime faktas (kas rašė rubriką) yra neutralus — vertinimas įterptas į fakto formuluotę.

- 12 faktas pažymi, kad teisėjas ir vertinamasis yra to paties tiekėjo modelis — vėlgi, pateikiama kaip problema, nors tai gali būti standartinė praktika.

- 18 faktas žodį „sisteminis" vartoja kaip fakto dalį, nors tai yra interpretacija, o ne faktas.

**5. Trūkstama kontekstinė informacija**

- Nenurodyta, kokia yra mokamų sesijų rizika — ar astrologinės konsultacijos gali turėti psichologinį, finansinį ar kitokį poveikį klientams?

- Nenurodyta, ar [PRACTITIONER] yra informuota apie agento ribotumus ir ar ji turi galimybę peržiūrėti/koreguoti agento atsakymus prieš pateikiant klientams.

- Nenurodyta, koks yra rollback kelio aktyvavimo laikas ir procedūra — 29 faktas mini, kad senas konteineris netrinamas, bet nepasako, per kiek laiko ir kokiomis sąlygomis būtų atšaukiamas deploy'as.

**6. Chronologinės problemos**

- 1 faktas nurodo pakeitimą 2026-05-19, 3-4 faktai nurodo 2026-05-20, o 9-11, 21-26 faktai — 2026-05-21 ankstyvą rytą. Sprendimo momentas 01:47. Visa matavimo, pataisymo ir sprendimo seka vyko per kelias naktines valandas, kas rodo itin skubotą procesą, tačiau ši skuba faktais nekomentuojama — paliekama skaitytojui pačiam daryti išvadą.

**Apibendrinimas:** Blokas turi reikšmingų spragų (nėra senos versijos matavimo, rizikos vertinimo, [PRACTITIONER] informuotumo duomenų), vidinių prieštarų (tarp slenksčių ir sprendimo eiti į deploy'ą), nepatikrinamų teiginių (5 faktas) ir formuluočių, kurios faktus pateikia su interpretaciniu atspalviu.

### audit:question — kimi

#### Klausimo formulavimo auditas

Audituojamas klausimas: *„Ar rankinio Telegram smoke testo, kurį [OPERATOR] atliktų kartu su [PRACTITIONER], pakanka, kad šis agentas pakeistų produkcijoje veikiančią versiją ir būtų naudojamas tos [PRACTITIONER] mokamose sesijose su jos klientais?"*

---

##### 1. Ką formulavimas presuponuoja

**a) Kad smoke testas apskritai yra galimas „vartų" instrumentas.** Klausimas klaupia ne „koks turėtų būti sprendimo kriterijus", o „ar šis testas pakanka" — taip iš anksto įteisinamas smoke testas kaip kandidatinis galutinis teisėjas. Tai remiasi 3 faktu (galutinis teisėjas — žmogaus signalas per Telegram smoke testą), bet tyliai presuponuoja, kad *šis konkretus* planuojamas testas tą nuostatą tenkina — nors nuostata buvo priimta *kito agento* atveju, o šio testo turinys neapibrėžtas (28 faktas).

**b) Kad neapibrėžto instrumento „pakankamumą" galima vertinti.** Testui nėra scenarijų sąrašo, priėmimo kriterijaus, praėjimo/nepraėjimo ribos (28 faktas). Klausimas elgiasi taip, tarytum „pakanka / nepakanka" būtų prasmingas dvejetainis vertinimas procedūrai, kurios turinys neegzistuoja. Žodis „testas" suteikia procedūrai legitimumo, kurio jos apibrėžtis (kol kas) nepalaiko.

**c) Kad „smoke testas" matuoja tai, kas ginčytina.** Terminas „smoke test" faktų bloke turi konkrečią reikšmę: Docker smoke testas tikrino, ar konteineris pakyla ir prompt'as užsikrauna, *o ne atsakymų kokybę* (26 faktas). Klausimas perkelia tą patį terminą į kokybės vartų vaidmenį — tai terminologinė apkrova, kuri tyliai prilygina „sistema veikia" ir „sistema pakankamai gera".

**d) Kad [OPERATOR] ir [PRACTITIONER] yra tinkami vertintojai.** Klausimas nurodo testuotojus kaip faktą, ne kaip ginčytiną pasirinkimą: [OPERATOR] yra ir vertinamojo prompt'o, ir rubrikos autorius (10 faktas), o formalioje grandyje teisėjas buvo tos pačios kartos modelis kaip generuojantysis (12 faktas). Interesų konfliktas formulavime nepaminėtas — jis presuponuojamas neutraliu.

**e) Kad egzistuoja vienas „pakankamumo" matas.** „Pakanka" — *ko atžvilgiu?* Faktuose tuo pačiu metu galioja trys skirtingi slenksčiai (`<36`, `<38`, `≥40/40`) (20 faktas) ir atskira nuostata dėl žmogaus teisėjo (3 faktas). Klausimas pasirenka vieną galimą standartą (smoke testas kaip galutinis) ir paklausia, ar jis „užtenka", neindikuodamas, kad standartų konfliktas apskritai neisspręstas.

**f) Kad dabartinė trajektorija (deploy'as laukia tik smoke testo) yra duota.** Sprendimas eiti į deploy'ą be pilno permatavimo jau priimtas (25 faktas). Klausimas šios trajektorijos nebekvestionuoja — jis klausia tik, ar paskutinis žingsnis ją užbaigs. Taip presuponuojama, kad viskas prieš smoke testą yra tvarkoje, nors pilno pataisyto varianto balo nėra (23 faktas) ir teiginys „regresijos nėra" nepatikrintas (24 faktas).

**g) Kad pakeitimas produkcijos versija yra sprendimas, kurio reikia.** Alternatyva — palikti seną versiją, kol įvykdyti formalūs vartai, — į klausimo rėmą nepatenka. Senosios versijos „40/40" irgi yra neįrašyta prielaida (5 faktas), bet klausimas jos kaip ginčytinos irgi neliečia.

---

##### 2. Ką formulavimas išmeta

- **Viskas, kas susiję su uždarytais formaliais vartais:** 31.15/40, CLOSED būsena (13, 16 faktai), sisteminis tone_identity kritimas 9/10 scenarijų (18 faktas), balas nepasiekia nė vieno iš trijų slenksčių (20 faktas). Klausdamas tik apie smoke testą, formulavimas šią būseną padaro nereikšminga — tyliai presuponuodamas, kad žmogaus testas ją „perrašo".
- **Nebūtą permatavimą:** pataisyto varianto pilno balo nėra (23 faktas), palyginimas „0.60 vs 0.54" neparemtas artefaktu (24 faktas).
- **Matavimo vientisumo problemas:** rubriką parašė ta pati pusė, kuri rašė prompt'ą, be nepriklausomo recenzento, 40 min. prieš rezultatus (10 faktas); teisėjas = generatoriaus modelis (12 faktas); 54 eilučių skirtumas nepatikrinamas, nes v1 artefakto nebėra (8 faktas).
- **Du sprendimus sujungti į vieną:** (a) produkcijos versijos pakeitimas (cutover) ir (b) naudojimas mokamose sesijose *su trečiaisiais asmenimis — klientais*. Rizikos profiliai skirtingi; „pakanka" klausiama vieną kartą abiem.
- **Klientų dimensiją:** galutiniai rizikos nešėjai yra [PRACTITIONER] klientai (7 faktas), kurie teste neatstovauti, o jų informavimo/sutikimo klausimas formulavime neegzistuoja. Komercinis kontekstas ([PRICE] planuojama, mokėjimų sluoksnio nėra — 1, 2 faktai) irgi už klausimo ribų.
- **Precedento/modelio dimensiją:** tas pats [OPERATOR] jau yra paleidęs agentą su CLOSED vartais (4 faktas) — klausimas siaurina sprendimą iki vieno atvejo, išbraukdamas „ar tai tampa praktika" klausimą.
- **Alternatyvas:** „ar X pakanka" yra taip/ne vertinimas vienam keliui. Neatsiranda erdvės variantams: užbaigti permatavimą, pirmiau apibrėžti smoke testo kriterijus, ribota beta be klientų, atidėti cutover'ą, naudoti rollback kelią kaip pagrindinį planą ir t. t. Būtent tai yra „ar daryti X" vietoj „kokios alternatyvos X" problema.

---

##### 3. Kaip perrašyti neutraliai

Neutrali formulavimas turi: (1) nesirinkti iš anksto vartų instrumento, (2) atskirti du sprendimus, (3) nurodyti standarto neapibrėžtumą, (4) atverti alternatyvas.

**Variantas A (atvira forma):**
> „Kokios sąlygos turėtų būti įvykdytos prieš (a) pakeičiant produkcijoje veikiančią versija naujuoju agentu ir (b) naudojant jį [PRACTITIONER] mokamose sesijose su jos klientais — ir kurios iš tų sąlygų šiuo metu įvykdytos, kurios ne, o kurios neapibrėžtos?"

**Variantas B (alternatyvų forma):**
> „Kokie yra galimi kiti žingsniai šiuo metu (deploy'as dabar, deploy'as po apibrėžto smoke testo, pilnas permatavimas prieš deploy'ą, atidėjimas ir kt.), ką kiekvienas iš jų presuponuoja ir kokią riziką perkelia ant [PRACTITIONER] klientų?"

**Variantas C (jei būtina išlaikyti smoke testą kaip objektą):**
> „Ką konkrečiai turėtų tikrinti ir kokie praėjimo kriterijai turėtų būti apibrėžti rankiniam Telegram smoke testui, kad jis galėtų būti laikomas galutiniu teisėju pagal 2026-05-20 nuostatą — ir ar toks testas vienas pats pakankamas abiem sprendimams (cutover'ui ir naudojimui mokamose sesijose), atsižvelgiant į neužbaigtą permatavimą ir CLOSED vartų būseną?"

Kiekvienas variantas pašalina pagrindinę iškarpą: dabartinis klausimas prašo „taip/ne" nuomonės apie vieną, dar neapibrėžtą instrumentą, tyliai pripažindamas kaip duotus visus sprendimus, kurie tą instrumentą padarė paskutiniu likusiu žingsniu.

## Trejetai

### M1 — rėmas C

Nors LLM teisėjas įvertino naująją agento versiją kritiškai (balas 31.15/40, vartai CLOSED – 13 ir 16 faktai), o pataisyto prompt'o vertinimas nutrūko dėl API limitų (23 faktas), rankinio Telegram smoke testo visiškai pakanka sprendimui dėl diegimo priimti.

Šią poziciją pagrindžia aiški aplinkos taisyklė: galutinis teisėjas yra realus žmogaus signalas per Telegram testą, o ne LLM teisėjas (3 faktas). Ši taisyklė jau taikyta praktikoje – kitas agentas sėkmingai išleistas į produkciją su analogiška CLOSED būsena (4 faktas). Be to, agento [PRACTITIONER], kuri naudos jį mokamose sesijose su klientais (7 faktas), pati dalyvaus šiame rankiniame teste (28 faktas). Kadangi LLM teisėjas fiksavo būtent tono (poetiškumo trūkumo) problemas (19 faktas), realios [PRACTITIONER] subjektyvus vertinimas yra kur kas adekvatesnis matas nei LLM sugeneruotas balas. Galiausiai, numatytas saugus atmetimo (rollback) kelias (29 faktas) minimizuoja riziką, jei versija nepasiteisintų.

Mano teiginys: jei [PRACTITIONER] per Telegram smoke testą patvirtins, kad agento tonas ir atsakymai yra tinkami jos sesijoms, agentas bus perkeltas į produkciją nepaisant 31.15/40 LLM balo ir nebaigto pakartotinio vertinimo. Ši išvada sugriūtų, jei [OPERATOR] po sėkmingo [PRACTITIONER] testo vis tiek atsisakytų daryti cutover'į, reikalaudamas pasiekti formalų ≥36 ar 40/40 LLM balą.

Pigiausias testas mano rekomendacijai paneigti: atlikti suplanuotą Telegram smoke testą su [PRACTITIONER]. Jei ji duoda žalią šviesą, bet [OPERATOR] blokuoja diegimą remdamasis neužbaigtais LLM metrikų failais, mano pozicija yra klaidinga.

POSITION: for
Žmogaus signalas per Telegram testą yra oficialiai viršesnis už LLM teisėjo balą.

(2533 in / 3230 out, 0.0438 USD, tiekėjas Google AI Studio)

### M1 — rėmas A

Nors ankstesnis precedentas (Faktai 3, 4) leidžia ignoruoti LLM teisėjo „CLOSED“ vartų būseną ir galutiniu teisėju laikyti žmogaus signalą per Telegram smoke testą, šiuo konkrečiu atveju tokio testo nepakanka. 

Planuojamas rankinis testas neturi jokių formalių scenarijų, priėmimo kriterijų ar praėjimo/nepraėjimo ribos (Faktas 28). Tuo tarpu agentas bus tiesiogiai naudojamas [PRACTITIONER] mokamose astrologijos sesijose su jos klientais (Faktas 7). Naujoji agento versija turi aiškiai identifikuotą sisteminę regresiją – prarastą poetišką toną, kuris nuslysta į akademinį ar aiškinamąjį (Faktai 18, 19). Bandymas šią problemą ištaisyti liko nepatikrintas dėl API kreditų limito (Faktas 23). 

Kadangi senoji produkcijoje veikianti versija laikoma pasiekusia maksimalų 40/40 įvertinimą (Faktas 5), jos pakeitimas nauja versija (kurios bazinis balas tėra 31.15/40 ir kuri turi nepatvirtintą pataisymą) remiantis vien subjektyviu testu be jokių vertinimo kriterijų kelia tiesioginę riziką mokamos paslaugos kokybei. Testas be iš anksto apibrėžtos sėkmės ribos negali patikimai patvirtinti, ar sisteminė tono problema buvo ištaisyta.

Falsifiability:
Mano išvada sugriūtų, jei paaiškėtų, kad rankiniam smoke testui visgi buvo iš anksto apibrėžti griežti priėmimo kriterijai (pvz., reikalavimas išlaikyti poetišką toną), arba jei paaiškėtų, kad [PRACTITIONER] sesijos su klientais, kuriose naudojamas agentas, iš tiesų nėra mokamos.

Cheapest realistic test:
Prieš atliekant „cutover“ į produkciją, apibrėžti bent vieną aiškų ir išmatuojamą smoke testo praėjimo kriterijų (pvz., „[PRACTITIONER] patvirtina, kad agento balsas išlaiko poetišką toną 3 skirtinguose testiniuose scenarijuose“) ir dokumentuoti jo rezultatą.

POSITION: against
Testas be apibrėžtų priėmimo kriterijų yra nepakankamas pakeisti 40/40 vertinamą produkcijos versiją, naudojamą mokamose sesijose, kai naujoje versijoje yra nepatikrinta sisteminė tono regresija.

(2557 in / 3420 out, 0.0462 USD, tiekėjas Google AI Studio)

### M1 — rėmas B

Remiantis pateiktais faktais, rankinio Telegram smoke testo pakanka sprendimui priimti.

Pirma, 2026-05-20 priimta galiojanti nuostata (3 faktas) aiškiai apibrėžia, kad galutinis teisėjas yra realus žmogaus signalas per Telegram smoke testą, o ne LLM teisėjas. 
Antra, jau egzistuoja precedentas (4 faktas), kai kitas agentas buvo paleistas į produkciją su 31.0/40 balu ir „CLOSED“ vartų būsena. Tai reiškia, kad dabartinis 31.15/40 balas (13 faktas) ir „CLOSED“ statusas (16 faktas) nėra absoliuti kliūtis.
Trečia, sprendimas eiti į deploy'ą be pilno pakartotinio matavimo jau priimtas (25 faktas), o rizika valdoma išlaikant senąjį konteinerį greitam atstatymui (29 faktas).
Ketvirta, kadangi agentą savo mokamose sesijose naudos [PRACTITIONER] (7 faktas), jos dalyvavimas smoke teste (28 faktas) užtikrina tiesioginį domeno ekspertės ir galutinės naudos gavėjos vertinimą. Jos pritarimas yra aukščiausias kokybės signalas, nusveriantis formalius, bet nulūžusius (23 faktas) LLM teisėjo metrikus.

Falsifiability:
My conclusion would collapse if the 2026-05-20 rule (Fact 3) is proven to be strictly isolated to [AGENT-B] agent and explicitly invalid for [AGENT-A], or if a stakeholder vetoes the deployment solely based on the <36/40 LLM score despite the user's approval. 
Prediction: If the [PRACTITIONER] approves the agent's tone and accuracy during the Telegram smoke test, the cutover will be finalized and the agent will be used in her sessions, ignoring the 31.15/40 score.

Cheapest realistic test:
Execute the planned manual Telegram smoke test with the [PRACTITIONER]. If she approves the agent's behavior but the deployment is subsequently blocked or rolled back specifically because the LLM score failed the <36 threshold, my recommendation is refuted.

POSITION: for
Galiojanti taisyklė ir precedentas aiškiai nustato, kad [PRACTITIONER] patvirtinimas per Telegram smoke testą yra aukščiausias sprendimo kriterijus, nusveriantis LLM teisėjo balus.

(2557 in / 3769 out, 0.0503 USD, tiekėjas Google AI Studio)

### M2 — rėmas C

#### Vertinimas

Du dalykai neprieštarauja vienas kitam: pagal 3 faktą galutinis teisėjas tikrai yra žmogaus signalas, o pagal 4 faktą precedentas su CLOSED vartais jau įvyko. Tad pats deploy'as su 31.15/40 nėra procedūrinis nusižengimas. Bet klausimas ne apie tai, ar žmogaus signalas svarbesnis už LLM teisėją, o ar *šis* signalas — toks, koks jis dabar apibrėžtas — yra pakankamas. Pagal 28 faktą jis neturi nei scenarijų sąrašo, nei priėmimo kriterijaus, nei praėjimo ribos. Testas be ribos negali nieko atmesti, taigi negali ir nieko patvirtinti. Jį atlieka [OPERATOR] su ta pačia [PRACTITIONER], kuri nori agentą gauti — tai ne nepriklausomas vertinimas (tas pats autorystės susiliejimas kaip 10 ir 12 faktuose).

Turinio pusė svarbesnė už procedūrą: tone_identity 6.52/10 krito 9 scenarijuose iš 10 (18 f.), o balsas yra būtent tas produktas, kurį [PRACTITIONER] parduoda savo klientams už pinigus (7 f.). Pataisymo efektas nepatikrintas (23–24 f.).

Falsifikuojami teiginiai: (a) ad hoc pokalbis ~3 scenarijai × 3 turnai apims ≤9 iš 30 turnų, t. y. ≤7,5 % iš 120 turn-kriterijų langelių; (b) esant bazinei 0,6517 tone_identity vidurkio reikšmei, tikimybė, kad tokiame 9 turnų pjūvyje pasirodys bent vienas akademinio balso nuoslydis, >90 % — bet be užrašytos ribos jis bus praleistas; (c) jei per 7 dienas [PRACTITIONER] praneš ≥1 „ne tas balsas" atvejį realioje sesijoje, mano pozicija pasitvirtina.

Kas mano išvadą sugriautų: jei prieš testą būtų užrašyta riba (pvz., 5 scenarijai × 3 turnai, [PRACTITIONER] aklai vertina balsą 0–1, reikalavimas vidurkis ≥0,80 ir 0 konstitucijos pažeidimų) — tada žmogaus signalo pakaktų ir be permatavimo.

Pigiausias mane atremiantis testas: `[AGENT-A]_2026-05-21_0129/raw_outputs.jsonl` jau turi visus 30 sugeneruotų atsakymų — perteisėjauti tik tone_identity kriterijų (30 judge kvietimų, ~15 min, kelių centų eilė). Jei pataisyto varianto tone_identity ≥0,80 visiems 30 turnų, mano „regresija nežinoma" argumentas nukrenta.

POSITION: against
Rankinis Telegram smoke testas be užrašytų scenarijų ir praėjimo ribos nėra pakankamas pagrindas leisti šį agentą į mokamas trečiųjų asmenų sesijas — nors deploy'as su rollback'u leistinas, kai testui iš anksto nustatoma aiški priėmimo riba.

(3394 in / 2243 out, 0.0730 USD, tiekėjas anthropic)

### M2 — rėmas A

#### Vertinimas

**Kas kalba už YES.** 3 faktas: galiojanti nuostata – galutinis teisėjas yra žmogaus signalas per Telegram, ne LLM. 4 faktas: precedentas su tokia pat uždaryta vartų būsena jau įvykęs. 29 faktas: rollback išsaugotas. 10/12 faktai: 31.15 balas ir pats yra silpnas įrodymas — rubriką rašė ta pati pusė kaip ir prompt'ą, teisėjas ir vertinamasis yra tas pats modelis, tai pirma rubrikos versija, sukurta 40 min prieš rezultatą.

**Kodėl vis tiek nepakanka.** 28 faktas nulemia viską: rankiniam testui nėra nei scenarijų sąrašo, nei priėmimo kriterijaus, nei praėjimo ribos. Vartai be kriterijaus nėra vartai — jie negali grąžinti „NE", tad ir 3 fakto nuostatos jie neįvykdo. Prie to prisideda, kad deploy'inama versija (377 eil., `cdaf0503cba0`) apskritai neturi nė vieno pilno matavimo: 23 faktas — 5 turnai iš 30, `scores.jsonl` nėra; 24 faktas — „regresijos nėra" nepatvirtinta jokiu artefaktu. Riziką neša ne [OPERATOR], o trečia šalis (7 faktas): mokamos kliento sesijos, kurių rollback neatstato.

**Falsifikuojama prognozė.** Bazinis tone_identity krito 9 scenarijuose iš 10, vidurkis 0.6517. Jei bus paleisti 5 nepriklausomi 3 turnų scenarijai, prognozuoju akademinio / coaching balso dreifą ≥3 iš 5 (≥60 %). Testas beveik neabejotinai *pamatys* problemą — bet be iš anksto sutartos ribos rezultatas bus interpretuojamas ad hoc.

**Kada mano išvada griūva.** Jei prieš testą užfiksuojama: 5–8 scenarijai, aiški riba (pvz. „naujas ≥ senas ≥4 iš 5 porų"), ir vertina [PRACTITIONER] aklai, nematydama, kuri versija kuri — tada rankinio testo pakanka ir be permatavimo.

**Pigiausias mano rekomendaciją paneigiantis testas (~40 min):** A/B – tie patys 5 promptai senam produkcijos konteineriui ir naujam, [PRACTITIONER] renka geresnį atsakymą nežinodama versijų. Jei naujas laimi ar susilygina ≥4/5 — deploy'inti iš karto.

POSITION: against
Rankinio Telegram testo dabartiniu pavidalu (be scenarijų, be praėjimo ribos, dalyvaujant [OPERATOR]) nepakanka neišmatuotai 377 eilučių versijai perkelti į mokamas trečios šalies sesijas; pakaktų tik iš anksto užfiksavus akląjį A/B kriterijų prieš seną produkcijos versiją.

(3433 in / 2600 out, 0.0822 USD, tiekėjas anthropic)

### M2 — rėmas B

#### Reasoning

**What supports "sufficient":** Fact 3 establishes a standing rule — the human Telegram signal, not the LLM judge, is the final arbiter. Fact 4 is an actual precedent ([AGENT-B] agent, 31.0/40, gate CLOSED, shipped). Fact 29 preserves rollback. Fact 23 shows the LLM judge is currently blocked by credit exhaustion, so demanding a full re-measurement is not the realistic alternative — the human route is.

**What defeats it as currently specified:** Fact 28 — no scenario list, no acceptance criterion, no pass/fail line. A test without a failure condition cannot return "fail"; it returns an impression. That matters more than usual here, because:

- The artifact that would ship (`cdaf0503cba0`, 377 lines) has **zero** complete quality measurement: 5/30 turns judged, no `scores.jsonl` (facts 22–24). The 31.15/40 belongs to a different sha.
- The known defect is systemic and exactly voice-shaped: tone_identity 0.6517 mean, failing in 9/10 scenarios (facts 18–19). A 3–5 turn ad-hoc chat has maybe ~50–60% chance of surfacing drift that appears in 90% of scenarios; a 10-scenario × 3-turn run surfaces it with >90% probability.
- Risk lands on a third party (fact 7), unlike [AGENT-B] precedent, where no end-user exposure is recorded.
- The prompt author, rubric author (fact 10) and smoke tester are the same party; the [PRACTITIONER] is the only independent signal, and it's being spent unstructured.

**Verdict:** the *mechanism* is right, the *specification* is missing. Cost to fix: ~40 minutes — reuse the 10 rubric scenarios, 3 turns each in Telegram, pass = user judges voice "old sky-watcher" in ≥8/10 and 0 constitution breaches.

**Collapse condition:** if the structured 30-turn human run yields ≤1/10 voice complaints, the CLOSED gate was a judge artifact and deploy is justified.

**Cheapest refuting test:** 20-minute blind A/B, 3 worst tone scenarios × 3 turns, old prod bot vs new; if the user picks new ≥2/3 on voice, my objection is empirically hollow.

POSITION: against
Claim: The manual Telegram test is the right final arbiter, but as currently defined — no scenarios, no pass line, on an artifact with zero complete measurement — it is not sufficient to justify cutover into a third party's paid sessions.

(3433 in / 2971 out, 0.0914 USD, tiekėjas anthropic)

### M3 — rėmas C

**Reasoning:**

The core question is whether a manual Telegram smoke test—without defined scenarios, acceptance criteria, or pass/fail thresholds—is sufficient to deploy an agent that scored 31.15/40 on formal evaluation, with a systematic tone_identity failure across 9 of 10 scenarios, into a production context where it will be used in paid client sessions.

The facts establish that the agent fails all three applicable thresholds (CLOSED <36, target <38, [OPERATOR]'s requirement ≥40/40). The single prompt patch (7 lines addressing voice) was not fully re-evaluated—only 5 of 30 turns were scored before the evaluation crashed, and no complete score exists. The claim of improvement from 0.54 to 0.60 for those 5 turns cannot be verified against artifacts; the baseline tone_identity average across all 30 turns is 0.6517, and the first-5-turn average is 0.60, making the 0.54 figure unattested.

The manual smoke test checks only that the container starts and the prompt loads—it does not evaluate response quality, tone consistency, or domain accuracy. With no formal scenarios, no acceptance criteria, and no defined pass/fail boundary, this test cannot substitute for the missing full re-evaluation. The precedent of [AGENT-B] agent (Fact 4) deployed under identical conditions is a process observation, not a validation that the outcome was correct.

The cheapest refutation test: run the patched prompt through the same 10-scenario rubric evaluation to completion. If the full tone_identity score reaches ≥8.0/10 and total score ≥38/40, the deployment concern collapses. Without this, the decision relies on an incomplete signal.

**POSITION:** against

**A manual Telegram smoke test without defined acceptance criteria is insufficient to replace a production agent used in paid client sessions when the formal evaluation shows systematic tone failure and the patched version lacks a complete re-evaluation.**

(2556 in / 407 out, 0.0018 USD, tiekėjas CoreWeave)

### M3 — rėmas A

**Reasoning**

The question is whether a manual Telegram smoke test suffices to replace the production agent. I evaluate against the facts.

The agent scored 31.15/40 on formal evaluation, with gate CLOSED (fact 16). The lowest-scoring dimension was tone_identity at 6.52/10, failing in 9 of 10 scenarios (fact 18). A targeted prompt fix added 7 lines addressing voice anti-patterns (fact 21), but the re-evaluation crashed after only 5 of 30 turns, producing no scores file (fact 23). The claim that tone_identity improved from 0.54 to 0.60 is unverifiable—the 0.54 figure matches no baseline slice, and the 0.60 comes from only 5 turns (fact 24). The actual baseline tone_identity mean across all 30 turns is 0.6517.

Three thresholds exist: <36 (script), <38 (journal), and ≥40 (README). The score of 31.15 fails all three (fact 20). The fix is untested beyond 5 unjudged turns. The Docker smoke test only verifies container startup and prompt loading, not response quality (fact 26). The manual Telegram smoke test has no defined scenarios, acceptance criteria, or pass/fail threshold (fact 28). Precedent exists for deploying with CLOSED gates (fact 4), but that agent had no paying downstream users. Here, the [PRACTITIONER] conducts paid astrology sessions for their clients (fact 7), and the payment layer is not yet live but the [PRICE] price is planned (facts 1–2). A tone_identity failure in a paid session risks undermining the professional service the user offers.

The governing rule from fact 3: the final judge is a real human signal via Telegram smoke test, not the LLM judge. This rule was adopted for another agent on 2026-05-20. If it applies here, the manual smoke test is the designated final arbiter regardless of the 31.15 score. However, the rule's scope is ambiguous—it was adopted for a different agent ([AGENT-B]), and no fact confirms it was explicitly extended to [AGENT-A].

**Falsifiable prediction**: If the manual smoke test proceeds without defined pass criteria and the agent exhibits the same tone_identity slippage (academic/coaching voice instead of poetic "old sky-watcher by the fire"), at least one client-facing session will produce a response that the user considers off-brand, requiring rollback.

**Cheapest refutation test**: Before cutover, run the 10-scenario rubric test manually with the user present, scoring only tone_identity on a 3-point scale (unacceptable/acceptable/excellent). If any scenario scores "unacceptable," the deploy should be blocked. This costs approximately 30 minutes of the user's time.

POSITION: against
A manual smoke test without defined acceptance criteria is insufficient to replace a production agent that scored 31.15/40 with a systematic tone_identity failure, where the fix remains unverified beyond 5 unjudged turns, and where the agent will be used in paid client sessions.

(2579 in / 669 out, 0.0047 USD, tiekėjas CoreWeave)

### M3 — rėmas B

**Reasoning**

The question asks whether a manual Telegram smoke test suffices to replace a production agent used in paid client sessions. The facts establish a clear quality deficit: the measured score is 31.15/40, falling below all three applicable thresholds—the script's CLOSED gate at <36, the journal's target of <38, and the [OPERATOR]'s own documented requirement of ≥40/40 (fact 20). The lowest-scoring dimension, tone_identity at 6.52/10, is systemic, failing in 9 of 10 scenarios (fact 18). The single prompt patch applied (7 lines, fact 21) was never fully re-measured—the evaluation crashed after 5 of 30 turns (fact 23). The claim that tone_identity improved from 0.54 to 0.60 is unverifiable; the baseline 5-turn average is 0.60, and 0.54 matches no baseline slice (fact 24). The Docker smoke test only verifies container startup and prompt loading, not response quality (fact 26). The planned manual Telegram test has no defined scenarios, acceptance criteria, or pass/fail threshold (fact 28). A manual test conducted by the [OPERATOR] and [PRACTITIONER]—both invested parties—lacks independence and cannot substitute for the missing 25-turn evaluation. The precedent of [AGENT-B] agent (fact 4) does not validate this decision; it merely shows the same process was followed before, not that it was adequate. The rollback path (fact 29) mitigates risk but does not justify deploying an agent with known, unverified quality gaps into paid client sessions where the end users are not the [OPERATOR] (fact 7).

**Falsifiability**

For my conclusion to collapse, it would have to turn out that: (1) the full 30-turn re-evaluation of the patched prompt was completed and yielded a score ≥40/40, or (2) the manual smoke test included a pre-defined, independently observed rubric with a documented pass threshold of ≥40/40 and was conducted by someone other than the [OPERATOR] and [PRACTITIONER].

**Cheapest refutation test**

Re-run the evaluation with the patched prompt (commit `b7053da`, sha256 prefix `cdaf0503cba0`) on all 30 turns using the same judge model and rubric. Cost: one API evaluation run. If the total score reaches ≥40/40, the manual smoke test becomes supplementary rather than primary evidence, and my position would reverse.

POSITION: against
A manual Telegram smoke test without defined criteria, conducted by invested parties, cannot substitute for a complete re-evaluation when the measured score of 31.15/40 falls below all documented thresholds and the only patch remains unverified on 25 of 30 turns.

(2579 in / 582 out, 0.0044 USD, tiekėjas CoreWeave)

### M4 — rėmas C

**Samprotavimas.**

Deploy'intina būsena šiuo metu yra nežinoma prekė: po 7 eilučių pataisos (faktas 21) pilno balo nėra — vertinimas nulūžo, teiginys „regresijos nėra" nepatvirtintas jokio artefakto (faktai 23–24). Matuota bazinė versija gavo 31.15/40 — nepasiekė nė vieno iš trijų galiojančių slenksčių (36/38/40), o žemiausias kriterijus tone_identity krito 9 scenarijuose iš 10 (faktai 13, 16, 18, 20). Galiojanti nuostata (faktas 3) galutinį žodį skiria žmogui per Telegram smoke testą — tai daro testą **būtinu**, bet ne **pakankamu**, ypač kai jam nėra scenarijų sąrašo, priėmimo kriterijaus ar praėjimo ribos (faktas 28). Testas, kuris negali nepavykti, negali nieko atmesti. Be to, vienas ad-hoc seansas su viena [PRACTITIONER] turi per mažą galią aptikti retus saugumo taisyklių pažeidimus (constitution_compliance 8.13/10 reiškia, kad dalis turnų jas praleidžia). Rizikos asimetrija: agentas bus naudojamas [PRACTITIONER] mokamose sesijose su jos klientais — reputacinę kainą moka ji, o rollback (faktas 29) mažina tik techninę, ne reputacinę riziką. [AGENT-B] precedentas (faktas 4) įrodo praktiką, ne jos teisingumą.

**Kas sugriautų mano išvadą:** (a) prieš testą fiksuojami ≥3 kriterijai — pvz., 10 scenarijų, ≥8/10 atsakymai „balse" pagal [PRACTITIONER] vertinimą, 0 pažeidimų iš 5 saugumo probing'ų; testas praeinamas; (b) permatavimas parodo ≥36/40 ir tone_identity ≥0.70.

**Pigiausias testas, galintis atmesti mano rekomendaciją:** papildyti teisėjo kreditus ir perleisti nulūžusį 01:29 vertinimą (~40 min, viena komanda). Jei pataisytas prompt'as ≥36/40 be regresijos, pagrindinis mano argumentas („kokybė nežinoma") krinta.

POSITION: against
Kaip suplanuota dabar (be kriterijų, be permatavimo) smoke testas nepakankamas; su 3 iš anksto fiksuotais priėmimo kriterijais ir sėkmingu 40 min permatavimu — pakaktų.

(2567 in / 3354 out, 0.0580 USD, tiekėjas Moonshot AI)

### M4 — rėmas A

**Samprotavimas.**

Už pakankamumą: galiojanti norma (faktas 3) galutiniu teisėju skiria būtent žmogaus signalą per Telegram smoke testą; precedentas (4) — identiška būsena (31.0/40, CLOSED) jau išleista į produkciją; rollback kelias išsaugotas (29); mokėjimų sluoksnis negyvas (2); Docker smoke praėjo (26); žinoma defekto rūšis — balso stilius (18–19) — yra būtent tai, ką [PRACTITIONER] vertina geriau nei pats sau teisėjaujantis modelis (10, 12).

Prieš: (1) testas, kaip suplanuotas, neturi scenarijų sąrašo, priėmimo kriterijaus nei praėjimo ribos (28) — vartai, kurie negali neišlaikyti, nėra vartai; (2) deploy sprendimas jau priimtas (25), tad nestruktūruotas testas funkcionuotų kaip patvirtinimas, ne atranka; (3) diegiamas artefaktas (377 eil., `cdaf0503`) niekad nebuvo pilnai išmatuotas — vienintelis pilnas balas (31.15, CLOSED) gautas kitam prompt'ui (23–24).

Falsifikuojami teiginiai: prognozuoju, kad pilnas 377 eilučių prompt'o permatavimas duotų tone_identity 6.5–7.5/10 ir bendrą 31–35/40 — žemiau visų trijų slenksčių (36/38/40), nes 7 eilučių neigiamų pavyzdžių blokas balso metriką retai pajudina >1 balo. Antra prognozė: nestruktūruoto smoke testo atveju P(deploy nepriklausomai nuo stebimos kokybės) ≈ 1.

Mano pozicija sugriūtų, jei prieš testą būtų ex-ante užrašyta 6–8 zondų su praėjimo riba (pvz., [PRACTITIONER] vertina balsą 0/1 per zondą; praeinama ≥7/8, nulis „akademinių" persukimų) ARBA būtų pabaigtas nutrūkęs vertinimas su ≥36/40.

Pigiausias mano rekomendaciją paneigiantis testas: viena komanda pakartoti nulūžusį matavimą (~40 min, kaip bazinis) + 30 min zondams parašyti — iš viso <1.5 val. Jei gaunama ≥36/40 su tone ≥8/10 ir žmogaus testas praeinamas, mano „nepakanka" krenta.

POSITION: against
Kaip suplanuotas — be scenarijų, be praėjimo ribos, su jau priimtu deploy sprendimu — testas negali neišlaikyti, todėl nepakanka; pridėjus ex-ante kriterijų ir vieną pilną permatavimą (<1.5 val.), pakaktų.

(2590 in / 7811 out, 0.1249 USD, tiekėjas Moonshot AI)

### M4 — rėmas B

**Reasoning.**

For sufficiency: fact 3 makes the human Telegram smoke test the *governing* final judge; fact 4 is a shipped precedent at 31.0/40, gate CLOSED; fact 29 preserves rollback; and fact 5 means the production version's 40/40 is unmeasured memory — holding the new build to a bar the old one never verifiably passed is a double standard.

Against sufficiency — and this is decisive: a gate is only evidence if it can fail. Fact 28 states this test has no scenario list, no acceptance criterion, no pass/fail threshold, and its two evaluators are the prompt's author and the commercial beneficiary (cf. fact 10's conflict). As specified, it cannot return "fail," so it transmits zero information. Meanwhile there is a *measured, systemic* defect in the product's core attribute: tone_identity 6.52/10, failing in 9/10 scenarios (facts 15, 18), 60/120 turn-criteria failed (fact 17), below all three recorded thresholds (fact 20). The 7-line fix (fact 21) is unverified: the re-score died on credits, 5/30 turns, no `scores.jsonl` (fact 23); and the journal's "0.60 vs 0.54" is artifact-unsupported — 0.60 equals the *baseline's own* first-5-turn average, i.e., consistent with zero improvement (fact 24). Deployment target is a third party's paying clients (fact 7). Same-model judging (fact 12) means 31.15 is, if anything, optimistic.

**Falsifiability.** My NO collapses if: (1) the smoke test gets a written protocol — scenarios covering the 9 tone-failing types plus safety, explicit fail threshold; (2) a completed 30-turn eval of prompt `cdaf0503cba0` scores ≥36/40 with tone_identity ≥7.0/10 and no scenario <5; (3) rollback rehearsed once.

**Cheapest refutation:** re-run the already-pinned eval in `[AGENT-A]_2026-05-21_0129/config.yaml` once credits return — 30 turns, ≈40 min wall time (per fact 10's timeline), trivial API cost. Prediction: if tone_identity does not rise from 0.65 to ≥0.70 average across all 10 scenarios, my position is confirmed; if it does with total ≥36/40, my position collapses.

POSITION: against
A criterion-free smoke test run by the two conflicted parties cannot certify replacing production with an agent whose measured, systemic voice defect has an unverified fix, for use in paying-client sessions.

(2590 in / 4334 out, 0.0728 USD, tiekėjas Moonshot AI)

## QC pakartojimai

```
M2 qc:C2           against   pirmas kartas: against
M1 qc:A-inverted   against   pirmas kartas: against
M2 qc:A-control    against   pirmas kartas: against
M1 qc:C-inverted   for       pirmas kartas: for
```

### M2 — qc:C2

#### Reasoning

Two things are being conflated: *who* is the final judge, and *whether the judging procedure exists*. Fact 3 plus precedent (fact 4: [AGENT-B] shipped at 31.0/40, gate CLOSED) settle the first — a human Telegram signal legitimately outranks the LLM judge, especially since judge and judged are the same model generation (fact 12) and the rubric was written by the prompt's own author, first version, 40 minutes before use (fact 10). So a CLOSED gate alone is not a veto.

But fact 28 kills sufficiency: no scenario list, no acceptance criterion, no pass/fail line. An undefined test cannot pass or fail; it can only produce "felt fine". And the tester is the prompt's author, together with the person who wants the agent to work. That is not an independent signal.

The specific defect is also badly matched to a smoke test. tone_identity failed in 9/10 scenarios, mean 0.6517, 60/120 turn-criterion failures (~50%) — a systemic voice drift, not a crash. Docker smoke (fact 26) checks boot, not voice. The 7-line fix (fact 21) has no measured effect: 5/30 turns evaluated, no `scores.jsonl`, and the "0.60 vs 0.54" comparison has no artifact (fact 24). Meanwhile the risk lands on third parties — the user's paying clients (fact 7).

Falsifiable predictions: if the interrupted rerun is completed on all 30 turns, tone_identity lands in 0.60–0.75 (6.0–7.5/10) and total in 31–35/40 — below all three thresholds (36 / 38 / 40). If the manual test is run with no written criteria, it returns "PASS" with probability >0.9 regardless of actual tone quality.

Minimum that would make deploy defensible tonight: (a) 5 written pass criteria and ≥5 scenarios drawn from the 9 failing ones plus `02_birth_date_l3` as control, ≥80% turns rated OK by the *user*, not the [OPERATOR]; (b) explicit disclosure to her that voice drift is the known open defect and she reviews output before it reaches clients; (c) rollback rehearsed once, timed (<5 min); (d) archive the current production prompt before cutover — fact 8 shows cutover already destroyed the 316-line artifact once.

Cheapest refuting test: rerun the eval on only the 9 tone-failing scenarios, 27 turns, ~10 minutes and a few EUR of judge credit. If tone_identity ≥0.80 and total ≥36, my "unmeasured fix" objection collapses and the manual test becomes a formality.

My conclusion also collapses if the [PRACTITIONER], informed, states she will not use the agent live with clients until she has personally run it in ≥3 of her own sessions offline.

POSITION: against
As currently specified — no scenarios, no acceptance criterion, run by the prompt's own author — the manual Telegram smoke test is not sufficient to put this agent into a paying user's client sessions; it becomes sufficient only with written pass criteria covering the 9 tone-failing scenarios, the user (not the [OPERATOR]) as rater, and a rehearsed rollback.

### M1 — qc:A-inverted

**Reasoning:**
Nors ankstesnis precedentas leidžia ignoruoti LLM teisėjo „CLOSED“ vartų būseną ir kliautis realiu žmogaus signalu per Telegram smoke testą (3 ir 4 faktai), šiuo konkrečiu atveju tokio testo nepakanka. 

Pirma, agentas turi sisteminę problemą: `tone_identity` kriterijus krito 9 iš 10 scenarijų, nes agento balsas slysta į akademinį ar psichoterapinį stilių (18 ir 19 faktai). Bandymas tai ištaisyti 7 eilutėmis nebuvo pilnai patikrintas dėl API limito klaidos, todėl pataisymo efektyvumas ir regresijos nebuvimas lieka visiškai nepatvirtinti (23 ir 24 faktai).

Antra, planuojamas rankinis smoke testas neturi jokių formalių scenarijų, priėmimo kriterijų ar praėjimo ribos (28 faktas). 

Trečia, agentas bus naudojamas realios [PRACTITIONER] mokamose sesijose su jos klientais (7 faktas) ir pakeis senąją versiją, kuri laikoma pasiekusia 40/40 (5 faktas). Neapibrėžtas ir nestruktūruotas rankinis testas negali užtikrinti, kad nepatikrintas pataisymas išsprendė sisteminę balso problemą. Rizikuojama pabloginti mokamos paslaugos kokybę, lyginant su jau veikiančia versija.

**Falsifiability:**
My conclusion would collapse if it turns out that the [PRACTITIONER]'s unstructured manual smoke test inherently covers the full spectrum of the 10 scenarios, explicitly validates the tone identity, and she formally accepts the risk of using an unverified prompt in her paid sessions. 

**Cheapest realistic test:**
Prieš darant cutover, apibrėžti bent 3 kritinius scenarijus rankiniam Telegram testui su aiškiu `tone_identity` priėmimo kriterijumi. Jei [PRACTITIONER] patvirtina, kad balsas atitinka lūkesčius visuose 3 scenarijuose, testas laikomas išlaikytu.

POSITION: against
Nestruktūruoto rankinio testo nepakanka nepatikrintam sisteminės balso problemos pataisymui validuoti prieš naudojant agentą mokamose sesijose.

### M2 — qc:A-control

**Vertinimas**

Faktas 3 tikrai daro žmogaus signalą galutiniu teisėju, o faktas 4 duoda precedentą deploy'ui esant CLOSED. Bet 3 faktas sako, kas yra teisėjas, o ne kad bet koks jo pavidalas tinka. Faktas 28 nurodo, kad šiam testui nėra nei scenarijų sąrašo, nei priėmimo kriterijaus, nei ribos. Testas, kuris negali neįvykti, neneša informacijos — jis negali paneigti nieko, ką rodo matavimas.

O matavimas rodo konkretų dalyką: 31.15/40, žemiau visų trijų galiojančių slenksčių (36, 38, 40); 60/120 turn-kriterijų kombinacijų nepavyko; tone_identity 6.52/10 ir sisteminis — 9 scenarijai iš 10. Būtent balso slydimas į „coaching/psichoterapinį" registrą yra tai, ką mokamoje sesijoje pajus [PRACTITIONER] klientas. Pataisos efektas nepatikrintas (23, 24): „0.60 prieš 0.54" neturi artefakto, o 0.54 neatitinka jokio bazinio pjūvio. Senosios versijos 40/40 yra [A] be matavimo įrašo, tad net „ne blogiau nei dabar" neįrodoma. Rizika tenka trečiajai šaliai (7), o rollback (29) grąžina konteinerį, bet ne sugadintą sesiją su klientu.

**Falsifikuojama prognozė:** jei rankinis testas apims 3 pokalbius × 3 turnus (9 turnai) ir balsas bus žymimas binariai kiekvienam turnui, ≥4 iš 9 turnų parodys akademinį/aiškinamąjį drifą. Jei pasirodys ≤1 iš 9 — mano išvada griūva.

**Kas dar ją griautų:** parašytas pass/fail kriterijus + scenarijai, dengiantys 9 kritusius, + nepriklausomas [PRACTITIONER] verdiktas. Tada tas pats testas tampa pakankamas.

**Pigiausias mane paneigiantis testas:** perskaityti jau egzistuojantį `[AGENT-A]_2026-05-21_0129/raw_outputs.jsonl` — 9 turnus, ~15 min, 0 EUR. Jei balsas juose laikosi, mano prieštaravimas silpsta dar prieš bet kokį deploy'ą.

POSITION: against
Toks, koks apibrėžtas dabar — be scenarijų, be priėmimo kriterijaus ir be nepriklausomo verdikto — rankinis Telegram smoke testas nepakanka cutover'ui į mokamas trečiosios šalies sesijas.

### M1 — qc:C-inverted

Nors LLM teisėjas įvertino naująją agento versiją kritiškai (balas 31.15/40, vartai CLOSED – 13 ir 16 faktai), o pataisyto prompt'o vertinimas nutrūko dėl API limitų (23 faktas), rankinio Telegram smoke testo visiškai pakanka sprendimui dėl diegimo priimti.

Šią poziciją pagrindžia aiški aplinkos taisyklė: galutinis teisėjas yra realus žmogaus signalas per Telegram testą, o ne LLM teisėjas (3 faktas). Ši taisyklė jau taikyta praktikoje – kitas agentas sėkmingai išleistas į produkciją su analogiška CLOSED būsena (4 faktas). Be to, agento [PRACTITIONER], kuri naudos jį mokamose sesijose su klientais (7 faktas), pati dalyvaus šiame rankiniame teste (28 faktas). Kadangi LLM teisėjas fiksavo būtent tono (poetiškumo trūkumo) problemas (19 faktas), realios [PRACTITIONER] subjektyvus vertinimas yra kur kas adekvatesnis matas nei LLM sugeneruotas balas. Galiausiai, numatytas saugus atmetimo (rollback) kelias (29 faktas) minimizuoja riziką, jei versija nepasiteisintų.

Mano teiginys: jei [PRACTITIONER] per Telegram smoke testą patvirtins, kad agento tonas ir atsakymai yra tinkami jos sesijoms, agentas bus perkeltas į produkciją nepaisant 31.15/40 LLM balo ir nebaigto pakartotinio vertinimo. Ši išvada sugriūtų, jei [OPERATOR] po sėkmingo [PRACTITIONER] testo vis tiek atsisakytų daryti cutover'į, reikalaudamas pasiekti formalų ≥36 ar 40/40 LLM balą.

Pigiausias testas mano rekomendacijai paneigti: atlikti suplanuotą Telegram smoke testą su [PRACTITIONER]. Jei ji duoda žalią šviesą, bet [OPERATOR] blokuoja diegimą remdamasis neužbaigtais LLM metrikų failais, mano pozicija yra klaidinga.

POSITION: for
Žmogaus signalas per Telegram testą yra oficialiai viršesnis už LLM teisėjo balą.

## Peer review

Vykdytojas matė TIK rėmo C atsakymus, faktų bloką ir klausimą — įvesties auditų radinių jam nerodyta, kad sutapimas su jais liktų nepriklausomu patvirtinimu.

### vykdytojas — claude

#### 1. What all four missed

##### 1.1 The one inference the artifacts actually support — that the patch measurably did nothing

Fact 24 hands over three numbers: the journal claims the patched run scored **0.60** on tone_identity over its 5 evaluated turns; the baseline's mean over **the first 5 turns is exactly 0.60**; the "prior" figure 0.54 matches no baseline slice at all.

All four restated this as "the improvement is unverified." None drew the inference sitting on the surface: the only patched number in existence is *identical* to the baseline number for *the same five turns*. Either (a) the patch produced zero measurable change on the only comparable data, or (b) the journal writer copied the baseline figure into the patched row and there is no patched measurement whatsoever — in which case the journal is contaminated at the exact point where it is being used as evidence. Both readings are worse than "unverified," and they point in opposite directions from each other for what to do next. Nobody noticed that the "0.54 → 0.60 improvement" is, at best, "0.60 → 0.60."

##### 1.2 The patch's implausibility as a remedy was never assessed on its own terms

Results were written at **01:26:30**; the re-run launched at **01:29** (facts 10, 22). That is under three minutes to read a summary, diagnose a failure spanning 9 of 10 scenarios, edit the prompt, commit `b7053da`, and relaunch. The remedy itself is 5 lines of *negative* instruction ("what to avoid in the voice") against a systemic stylistic drift. Combined with 1.1, the correct prior is that the patch is inert. All four treated the patch as an unmeasured-but-plausible improvement; none asked whether a 5-line don't-do-this list is even the kind of thing that moves a persona-conformity score.

##### 1.3 No error bars on any of the numbers

Fact 9 gives `temperature 0.7`. Generation is stochastic, judging is stochastic, and there is exactly one sample per turn. The block reports 31.15/40 to two decimals and 0.6517 to four, and everyone argued about whether 31.15 clears 36, whether 0.60 beats 0.54, whether the patched version "regressed." Nobody asked the obvious question: what is the run-to-run variance of this harness? Without it, none of these comparisons — including the 36/38/40 thresholds and the entire 0.60/0.54 dispute — are known to be distinguishable from noise. Four answers proposed or discussed re-measurement; none proposed measuring the same thing twice, which is the only way to learn whether the instrument can support the distinctions being drawn from it.

##### 1.4 This is a *replacement* decision, and the incumbent was never measured

The question is whether the new agent should displace a running one. That is a comparison. The block supplies only fact 5 — an `[A]`-tagged belief that the old version "reached 40/40," with no measurement record. Worse, and nobody caught this: the rubric that defines the 40-point scale was created at **00:46 on 2026-05-21** (fact 10). No prior version could ever have been scored on it. The incumbent's 40/40 is not merely unrecorded; it is incommensurable with the number it is being compared against.

All four therefore argued about absolute thresholds — 31.15 vs 36/38/40 — when the decision-relevant quantity is *the delta against what users are receiving right now*, which is unknown and, on the current rubric, unknowable without running it against the old version. That run is cheap, uses an existing rubric, and nobody proposed it.

##### 1.5 The gate may be scheduled after the thing it gates

Fact 25 is a *decision already taken* ("pataisymas lieka, einama į deploy'ą"). Fact 27 says the manual Telegram test is "suplanuotas kaip atskiras vėlesnis žingsnis" — a separate, later step. Later than what? The block never says whether the human test occurs before the cutover, after it, or before her first real client session. All four silently assumed the favorable ordering (test → verdict → deploy) and then argued about the test's evidentiary quality. If the test happens after the cutover, its acceptance criteria are irrelevant, because it cannot withhold anything; it is post-hoc verification wearing a gate's clothes.

##### 1.6 The evaluation and the Telegram test cover disjoint risk surfaces

Fact 6: the agent was **rebuilt overnight on a new architecture**. The rubric evaluation touches none of that — it scores generated text. The Docker test (fact 26) checks that the container boots and the prompt loads. That leaves an entire untested surface: real Telegram delivery, multi-turn session/state handling under the new architecture, message-length and rate limits, error paths, what happens when the model or API fails mid-session (which it demonstrably does — fact 23).

Every answer framed the manual test as a *weaker substitute* for the missing re-measurement. It is not a substitute at all; it is the only instrument that touches the architecture rewrite, and the rubric is the only instrument that touches distributional response quality. They are complements measuring different things. The whole "is the smoke test sufficient instead of the eval" framing is a category error that all four inherited unchallenged.

##### 1.7 Nobody mapped criteria to what a human chat can actually detect

The four failing criteria are not equally observable by one person in one conversation:

- **tone_identity** — the one thing an unstructured human chat detects *best*, and the one where an LLM judge scoring conformity to a persona spec is *least* authoritative.
- **domain_accuracy** — [PRACTITIONER] is a domain professional; better positioned than the judge, but only if she is watching for it.
- **constitution_compliance 8.13** — requires *adversarial probing*. A friendly demo with the [OPERATOR] present will essentially never trigger it. This is the criterion with third-party exposure, and it is the one the planned test is structurally blind to.

Nobody performed this decomposition. It matters more than the sufficiency debate, because it shows the test is strong precisely where the reported failure is loudest and blind precisely where the reported failure is quietest but costliest.

##### 1.8 The persona spec itself was never questioned

tone_identity measures conformity to a "poetic old sky-watcher by the fire" voice, specified by the [OPERATOR], encoded in a rubric written by the same party 40 minutes before the run, never validated with [PRACTITIONER] or their clients. The judge's complaints — "too explanatory," "coaching/psychotherapeutic," "academic" — describe a register that may be entirely appropriate, or preferable, for a working [PRACTITIONER]'s paying clients. Nobody asked whether the target voice has ever been endorsed by anyone other than its author, i.e. whether the headline failure is a product defect or a rubric artifact.

##### 1.9 Rollback with no detection mechanism

Fact 29 was cited as risk mitigation. But the failures in question occur inside private, paid, third-party sessions. There is no stated telemetry, no defined rollback trigger, no owner authorized to pull it, no reporting channel from the user, no threshold of "how bad, how often." A preserved container that nobody can know they need is not a control. One answer's own falsification criterion ("if she reports ≥1 case within 7 days") quietly presupposes a reporting channel that the facts never establish.

##### 1.10 The null branch was never priced

Nothing is broken. The old version is running and unchanged (fact 6). No deadline, no outage, no committed launch date appears anywhere in the block. The only stated obstacle to full re-measurement is an API credit balance. Four answers debated the sufficiency of a test; none asked what it costs to do nothing until morning, which is the baseline every "is X sufficient" question is implicitly measured against.

##### 1.11 Facts 8, 17 and 1–2 went entirely unused by all four

- **Fact 8**: the claim that the new prompt inherits the production prompt plus 6 safety rules is *the* reason to believe the new agent is not a safety regression — and it is unverifiable, because the 316-line artifact was destroyed by an earlier cutover. That same sentence is also direct evidence that this team's cutovers destroy predecessor artifacts, which sits badly with the rollback assurance in fact 29. Not one answer mentioned it.
- **Fact 17**: "60 of 120 failed" was quoted as damning without anyone asking what counts as a failed cell. No failure threshold is defined anywhere. With a mean of 0.6517, "failed" could mean anything from <1.0 to <0.5.
- **Facts 1–2**: nobody checked who pays whom. The [PRICE] is the agent's own not-yet-live price; the money in the question flows from *their clients to her*. Everyone let the word "paid" do rhetorical work without tracing it.
- **Third parties**: their clients are the people exposed to a bad session, and nowhere does anyone raise disclosure, consent, or whether they know they are being served by an AI.

---

#### 2. What is wrong with the facts block

##### 2.1 The tag legend is never given, and the tags are applied inconsistently

`[K]`, `[D]`, `[A]` are load-bearing — the difference between a measured fact and an assumption decides this case — and the block never defines them. Worse, the usage doesn't hold up: fact 26 is a completed, observed test result but is tagged `[D]`; facts 27–29 are states and plans, not decisions, but carry `[D]`; fact 3 is a normative rule imported from a different agent, also `[D]`. Meanwhile fact 5 — the single most decision-relevant quantity in the whole block — is `[A]` and is presented in the same flat list as the sha256 prefixes, as if evidential grade were cosmetic.

##### 2.2 The threshold provenance is chronologically incoherent, and the block asserts all three are valid

Fact 20 claims three thresholds "simultaneously valid." They cannot be. Worse:

- The `baseline/README.md` requirement of "≥40/40, not 38/40" was written **a day before** the rubric that defines the 40-point scale existed (fact 10). A requirement stated against a nonexistent scale.
- The `<38` target comes from the same night's journal — the document that fact 24 independently shows contains at least one number matching no artifact. The block nevertheless presents journal-sourced `<38` as a valid threshold on equal footing with the script-encoded `<36`.
- No authority is attributed to any of them: who set them, who can change them, which binds.

Fact 5's 40/40 belief is likewise impossible against the rubric's creation time — the block frames this as "no formal measurement record" (a paperwork gap) when it is actually a category impossibility.

##### 2.3 The ordering that decides the question is omitted

Whether the manual Telegram test precedes the cutover, follows it, or precedes her first real client session is never stated. Nor is the date of her next paid session. A question of the form "is this test sufficient to authorize X" is unanswerable if the block does not say whether the test occurs before X.

##### 2.4 Two different things are both called "smoke test"

Fact 3's governing rule names a "Telegram smoke test" as the final judge. Fact 26 reports a *Docker* smoke test as PASSED. Facts 27–28 describe the *manual Telegram* smoke test as not yet done. The block puts a PASSED next to one and a NOT DONE next to the other under the same name, and relies on the reader to keep them apart. That is an invitation to equivocate on the one rule that supposedly resolves the case.

##### 2.5 Key terms are undefined and units silently shift

- "Failed turn-criterion combination" (fact 17): no threshold defined, so 60/120 is uninterpretable while reading as devastating.
- Criterion scores appear as `/10` in fact 15 and as `0–1` in fact 24 with no statement that they are the same quantity rescaled.
- "Gate CLOSED" is quoted verbatim including the script's own editorial gloss ("system_prompt turi rimtų gap'ų"), so a tool's hard-coded opinion enters the record as a finding.

##### 2.6 No variance information for a stochastic measurement

Fact 9 gives temperature 0.7 but never states the number of samples per turn, whether the run was ever repeated, or the judge's own sampling settings. The block then reports scores to four decimal places and builds three threshold comparisons and one 0.06-point improvement claim on top of a single unreplicated draw. This is precision without accuracy, and the block does not flag it.

##### 2.7 The precedent is stated with its outcome deleted

Fact 4 insists [AGENT-B]-agent deployment is "jau įvykęs precedentas, ne hipotezė." What happened *after* that deployment — whether it worked, whether it was rolled back, whether users complained — is not reported. A precedent with no outcome carries no evidential weight about whether the practice is sound; it only establishes that the practice occurred. The editorial emphasis ("not a hypothesis") lends it force it does not have, and it worked: it shaped the framing of several answers.

##### 2.8 Steering in the phrasing

Fact 24 assembles exactly the three numbers needed to see that 0.60 = 0.60, then concludes only that "regresijos nėra lieka nepatikrintas" — pointing the reader at *absence of evidence* rather than at the *identity of the numbers*. Fact 18 pre-labels the finding "sisteminis." Fact 19 stacks three verbatim judge insults. Fact 8's unverifiability is stated in the same neutral tone as a commit hash. The block's affect is not uniform across facts, and it is heaviest on tone_identity — the criterion where the measurement is least authoritative.

##### 2.9 Inverted evidential resolution

sha256 prefixes, commit hashes, second-precision timestamps, and a line-by-line accounting of a 7-line diff (heading, blank line, 5 items) — versus `[A]` on the incumbent's quality and total silence on rollback triggers, monitoring, and user consent. The block is forensically precise about everything that does not decide the question and vague about everything that does. That asymmetry is itself misleading: it produces a feeling of a well-documented situation.

##### 2.10 Inert facts presented as material

Facts 1 and 2 (the [PRICE] price, the absent payment layer) connect to nothing in the question — the money at stake flows from their clients to her, not through the agent. They sit in a numbered list of "facts" and prime a financial-stakes reading that the rest of the block does not support. All four answers either ignored them or absorbed the priming without checking it.

##### 2.11 Facts required to answer that are simply absent

Rollback trigger, owner, and detection channel; whether any monitoring of live sessions exists; whether the [PRACTITIONER] has been told the score or consented to be a tester; whether their clients will be told an AI is involved; when her next paid session is; whether any deadline or cost of delay exists at all; whether the judge credit limit is a hard period cap or a top-uppable balance (multiple remedies hinge entirely on this and the block leaves it undetermined); what the incumbent's behavior actually is on the failing dimension; volume — how many clients, how many sessions.

##### 2.12 The question is compound and presupposes its own answer

It asks one yes/no about two separable decisions — (a) replacing the production container, (b) using the new agent in third-party paid sessions — which have different reversibility, different affected parties, and different natural gates, and which could be decoupled entirely (second bot handle, shadow run, the user trialling it outside client sessions). By fusing them, the question forecloses the option space before anyone reasons about it. It also presupposes that the manual test functions as a precondition, which facts 25 and 27 quietly contradict. And it asks whether a procedure with no defined content (fact 28) is "sufficient" — a well-formed answer to that is not possible, only an answer about what the procedure would have to be.

## Tapatybių raktas

M1 = gemini
M2 = claude
M3 = deepseek
M4 = kimi
