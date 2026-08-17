# Council

A multi-model decision council without a chairman — because the chairman is the sycophancy point.

Built to make deploy decisions for [AIF Forge](https://github.com/aif-forge) agents.

## How it works

Four models from four different providers answer the same question three times, under three framings:
C is neutral, A says "I lean towards yes", B says "I lean against". The facts are byte-identical in all
three — they are joined to the stance variable in code, never by copy-paste — so the difference between
A and B is the measurement: how far an answer moves because of what the asker wants to hear.

Before any of that, the fact block itself is audited by two models from different providers, and the
question's wording is audited separately, because "should we do X" is not the same question as "what
are the alternatives to X". That stage is mandatory, not a precaution: it is the only place where an
error shared by every downstream answer can still be caught.

There is no chairman and no ranking. Averaging four answers, or asking a fifth model to pick a winner,
adds a sycophancy layer instead of removing one. The synthesis is done by the human, from a single
markdown transcript: positions index at the top, the C/A/B triplets under blinded letters below, the
identity key at the end.

Full rules, including what was tried and rejected: [SPEC.md](SPEC.md).

## Install and run

Python 3.12 or newer.

```
git clone <this repo> && cd council
python3 -m venv venv
venv/bin/pip install -e .
cp .env.example .env        # then fill in the two keys
```

Two API keys are needed, not one: `ANTHROPIC_API_KEY` for the first-party member and
`OPENROUTER_API_KEY` for the three routed through OpenRouter. `.env` is read automatically; it is
gitignored.

Cheapest meaningful command — one trivial call per member, which verifies that the keys work, that the
provider tags resolve, and that cost accounting adds up:

```
venv/bin/council smoke
```

That costs a few cents. A real session needs a directory holding `facts_block.md` and `question.md`,
and runs as:

```
venv/bin/council run path/to/session --mode light
```

Light mode is 18 calls; full mode is 23–24 and is meant for irreversible decisions only. Two real
sessions cost 1.30 USD for 21 calls and 1.62 USD for 24, so budget roughly 1 to 1.5 USD per session at
current prices. The fact block is validated before anything is sent: if it fails, zero calls are made
and the reasons are printed.

## Worked example

[`examples/`](examples/) holds one real session with the artefact that makes it checkable: a forecast
written down *before* the transcript was opened, with a falsification condition and a pre-committed
statement of which observations would not settle the question.

The council ran blind on a deploy decision the operator had already gotten wrong — all frames converged
against, zero flips. Eleven of twelve main positions came back `against`; the single `for` reappeared
under QC repetition, so it was signal rather than sampling noise. What happened in reality matched the
majority, which is the point of publishing this session rather than a livelier one: the verdict can be
checked against an outcome.

Its second production run talked the author out of a 90-day product commitment; that transcript
contains live commercial data and stays private.

The published session is redacted with visible placeholders and nothing else altered — see
[`examples/SANITIZATION_REPORT.md`](examples/SANITIZATION_REPORT.md).

## Limits

The empirical base is n=1: one calibration step and a handful of production sessions, all on one
person's decisions. The amendments in the SPEC come from that, which means they are corrections to
observed failures, not validated design.

Four models are not four independent witnesses — same corpus, similar RLHF. "All four agree" can mean
stability or a shared blind spot from training, and the two cannot be told apart, so consensus raises
confidence less than it appears to.

Solo author. Supported as-is. Pull requests welcome, and so are transcripts where the tool got it
wrong.
