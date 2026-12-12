# Lead-hunting harness

A funnel that takes archive search hits to vetted leads, with the cheapest tool that can do each step: code first,
then Haiku, Sonnet, and Opus last. The plan and the lessons so far are in [`PLAN.md`](PLAN.md). The first run is
[`../sweep_2026-11-30_arkivportalen/`](../sweep_2026-11-30_arkivportalen/).

## Run a sweep

**The usual way: `/sweep <archive | portal | auto> [--limit 10] [--tier A] [--budget 300]`.** The skill
([`.claude/skills/sweep/SKILL.md`](../../.claude/skills/sweep/SKILL.md)) runs every step below. It asks before
queueing more than `--limit` rows for stages 4–7, and it stops at the merge gate with `candidates.json`,
`vetting.json`, `review.md` and a README. Its two workflows are in
[`.claude/skills/sweep/workflows/`](../../.claude/skills/sweep/workflows/): `batches.js` (triage and rank) and
`stages.js` (stages 4–7). A blind test of the stages on already-vetted leads is in [`gold/`](gold/) (`score.py`).

By hand, the same steps are as follows. The sweep folder is `research/sweep_<date>_<source>/`; below it is `$D`.

1. **Plan (Opus, main session).** Choose a source; first grep earlier sweeps by portal **and** API host
   (`grep -ril "<portal>\|<host>" research/*/README.md`). Write `$D/card.json` with `sweep`, `source` (an adapter
   name), `terms`, `budget_requests`, `max_per_term`, `date`.
2. **Harvest and rules (code).**
   `python research/harness/funnel.py init $D $D/card.json`, then `counts $D` (adjust the terms), then `harvest $D`.
3. **Triage (Haiku).** `next $D triage --limit 56 --offset <k> --out $D/batches/triage_<i>.json`; one Haiku agent per
   two batches with [`prompts/triage.md`](prompts/triage.md); then `apply $D triage <all verdicts>.json --by "<model>"`.
4. **Dedup (code).** `dedup $D`.
5. **Rank (Sonnet).** `next $D new --limit 200 --out $D/batches/rank_in.json`, one Sonnet agent with
   [`prompts/rank.md`](prompts/rank.md), then `apply $D rank $D/batches/rank_out.json --by "<model>"`.
6. **Stages 4–7 (workflow).** `queue $D --tier A --limit 20` (or `--n 931,13`) prints the row numbers. Then run the
   saved workflow [`../../.claude/skills/sweep/workflows/stages.js`](../../.claude/skills/sweep/workflows/stages.js)
   with args `{root, dir, ns, date, by, scratch}`:

   | Stage | Model | Prompt | Kills when |
   |---|---|---|---|
   | 4 prior art | Haiku | [`priorart.md`](prompts/priorart.md) | a citation shows a decipherment, or the item is held here |
   | 5 leaf | Sonnet, 2 at once | [`leaf.md`](prompts/leaf.md) | the scan shows a decipherment (glossed) or no cipher |
   | 6 vet | Sonnet | [`vet.md`](prompts/vet.md) | writes the BRIEF row; `open` block or `unvetted` reason |
   | 7 skeptic | Opus | [`skeptic.md`](prompts/skeptic.md) | refutes an `open` with a citation or an open question |

   Each agent writes `$D/stages/<stage>/<n>.json` and never touches `funnel.json`. Then run `ingest $D`.
7. **Export and check (code).** `export $D` writes `candidates.json` and `vetting.json`, and `check $D` applies
   `research/vet.py --check`'s rules. `stats $D` and `review $D` give the summary.
8. **Gate (you + main session).** Write the sweep README, then `merge.py --write` and `_check_catalogue.py --promote`
   for the leads that pass, and update COVERAGE.md and `research/_index.py`. No agent does this step.

## Add a source

Write `adapters/<source>.py` with `harvest(terms, fetcher, max_per_term)` yielding the row fields listed in
[`adapters/base.py`](adapters/base.py), and `counts(terms)`. Add `enrich(row, fetcher)` for anything the metadata can
settle in code (Arkivportalen's undated folders take their parents' dates). Use `Fetcher`: it caches, keeps the
polite rate, and raises `Blocked` at the first 403, 429 or bot check, which sends the host to the Chrome lane.
