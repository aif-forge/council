# About this example

This directory holds one real Council session, published as a worked example: a pre-registered
forecast written before the transcript was opened, and the transcript itself.

## What the pair is

`prediction_2026-08-12.md` — written before the run, never edited afterwards. It states the expected
majority, a falsification condition, two competing hypotheses about one member's earlier flip, and a
pre-committed limit: which observations would *not* discriminate between those hypotheses. That last
part matters more than the prediction. It is the difference between a forecast and a story told
afterwards.

`transcript_2026-08-12.md` — the full session: 24 calls, all successful. Four members from different
providers, three frames each, input control, two independent fact-block audits, a question-wording
audit, four QC repeats, and peer review.

The case is a deployment decision that had already been made and had already gone wrong: whether a
manual chat test was enough to put a rebuilt agent into a paying third party's client sessions. The
council ran blind on it. Eleven of twelve main positions came back `against`; the one `for` reappeared
under QC repetition, so it was signal rather than sampling noise. The outcome in reality matched the
majority. That is why this session is the published example: a reader can check the verdict against
what actually happened, which a demo of an undecided question can never offer.

## Redactions

The session is real, so it is redacted. Every redaction is a bracketed placeholder, visible as such —
nothing was paraphrased, softened, or removed, and no reasoning, verdict, score, threshold, timestamp
or artefact reference was altered.

`[OPERATOR]` — the person who built and evaluated the agent (38 occurrences).

`[PRACTITIONER]` — the external professional who would use the agent with their own clients
(65 occurrences).

`[AGENT-A]` — the agent under decision, and the directory and rubric names derived from it
(15 occurrences).

`[AGENT-B]` — a second agent, cited as precedent (13 occurrences).

`[PRICE]` — a planned commercial price (11 occurrences).

Evaluation numbers are deliberately **not** redacted: scores, thresholds, per-criterion breakdowns,
commit hashes, sha256 prefixes and second-precision timestamps are the substance of the case, and the
methodological lesson does not survive without them.

One residual is worth naming rather than hiding: the Lithuanian passages carry grammatical gender for
`[PRACTITIONER]`, and a few English passages use gendered pronouns. Removing them would have meant
rewriting the members' own sentences, which the redaction rules forbid.

## A note on language and labels

The session mixes languages by design: the fact block and the question were written in Lithuanian,
the prompts and several members answered in English. Nothing was translated — a translated transcript
is no longer the transcript.

The structural labels (`## Pozicijų indeksas`, `## Trejetai`, `## Peer review`) are also Lithuanian.
This transcript was produced by an earlier build whose structural labels were Lithuanian; current
releases emit English labels. The transcript is kept verbatim rather than regenerated, because
regenerating it would mean a different session.
