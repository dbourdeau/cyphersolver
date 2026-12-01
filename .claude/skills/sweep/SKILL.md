---
name: sweep
description: Run the lead-hunting harness on one archive or portal - plan the sweep, harvest catalogue hits by script, triage them with Haiku, rank them with Sonnet, then prior art, page images, vetting and an Opus skeptic per lead - and stop at the merge gate with candidates.json, vetting.json, review.md and a README draft. Use when the user says "/sweep <archive>", "/sweep auto", "run the harness on X" or "sweep X for ciphers". Argument is an archive, portal or series, or "auto"; options --limit N (rows taken into stages 4-7, default 10), --tier A|A,B (default A), --budget N (requests per host, default 300).
argument-hint: <archive | portal | auto> [--limit 10] [--tier A] [--budget 300]
---

# /sweep: the lead-hunting harness, end to end

The harness is in `research/harness/`: `README.md` (the steps by hand), `PLAN.md` (design and lessons),
`funnel.py` (state, rules, dedup, batches, export, check), `adapters/` (one harvester per source), `prompts/` (one
prompt per model stage) and, in this skill folder, `workflows/batches.js` and `workflows/stages.js`. The main
session (you) plans, runs the code steps, launches the workflows, reads every result and decides. Agents never write
the shared state file, and nothing in this skill merges, promotes or commits.

Arguments: `$ARGUMENTS`. Throughout, `$R` is the repository root (absolute, forward slashes), `$D` the sweep folder
`$R/research/sweep_<yyyy-mm-dd>_<source>`, `$F` = `python $R/research/harness/funnel.py`, and the date is today's.

## 0. Where to run

- `git status -sb`. The shared checkout switches branches and may be far behind `origin/main`. If it is not a clean
  `main` matching `origin/main`, work in your own worktree:
  `git worktree add ../cypher-sweep-<source> -b sweep-<source> origin/main`, and use that as `$R`.
- `research/harness/funnel.py` must exist in `$R`. If it does not, the harness is not merged into this branch: stop
  and say so.

## 1. Plan (you, the strongest model)

1. **Choose the source.** If the argument names one, take it. If it is `auto`, choose from `research/COVERAGE.md`,
   preferring a source that answers scripts and holds item-level descriptions or scans.
2. **Check that it has not been swept**, under every name it goes by:
   `grep -ril "<portal name>\|<api host>\|<institution>" research/*/README.md research/*/coverage.md`. COVERAGE's
   "Never swept" table is stale (Arkivportalen had been swept on 2 Nov when it still said never). If a sweep
   exists, read it, and either continue it with what it did not reach (terms, volumes, years) or pick another source.
   Search the open issues as well (`research/SWEEP.md` section 2).
3. **Route.** Use a known script-friendly route first: the memory "Access routes" notes, earlier sweep READMEs, an
   API the portal's own front end calls (open the search page in a browser and read its network requests). If the
   host shows a bot check, the Chrome lane applies (CLAUDE.md, "Archive sweeps blocked by a bot check"): one Chrome
   agent at a time, and never a CAPTCHA.
4. **Adapter.** If `research/harness/adapters/<source>.py` does not exist, write it, or have one Sonnet agent write
   it. Contract: `harvest(terms, fetcher, max_per_term)` yields the row fields in `adapters/base.py`'s docstring;
   `counts(terms, fetcher=None)` returns `{term: hits}`; always fetch through `Fetcher`, which caches, keeps the
   polite rate and raises `Blocked`. Add `enrich(row, fetcher)` for anything the metadata settles in code: undated
   units inheriting their parents' dates killed a third of the noise on Arkivportalen. Test with 2-3 terms.
5. **Card.** Write `$D/card.json`: `sweep` (a title), `source` (the adapter name), `planner` (your model), `why`,
   `terms` (archive language, old spellings, wildcards and quoted phrases if the API takes them, plus the words for
   deciphered and undeciphered), `budget_requests`, `max_per_term`, `date`, and `note` (route facts).
   Then `$F init $D $D/card.json` and `$F counts $D`. Drop or narrow any term with tens of thousands of hits that
   are mostly noise. Tell the user the source, the term list and the total hit count in two lines before harvesting.

## 2. Harvest, rules, triage, dedup, rank

1. `$F harvest $D`. On `BLOCKED`, stop that host: record it in the README draft, and offer the Chrome lane if the
   block is a bot check.
2. **Triage (Haiku).** `$F batches $D triage` prints the `pairs` list. Run the Workflow tool with
   `scriptPath` = `$R/.claude/skills/sweep/workflows/batches.js` and args
   `{root: $R, prompt: "$R/research/harness/prompts/triage.md", model: "haiku", label: "triage", pairs: <list>}`.
   Then `$F apply-batches $D triage --by "Claude Haiku (triage.md)"`. Re-run any batch it reports missing.
3. **Read the triage drops yourself** (`$F review $D`, section "Dropped by triage"). A wrong drop is never looked
   at again. If one is wrong, restore the row (set its stage back to `dedup`) and tighten `prompts/triage.md`.
4. `$F dedup $D`.
5. **Rank (Sonnet).** `$F batches $D rank --size 170`, then the same workflow with `prompt` =
   `.../prompts/rank.md`, `model: "sonnet"`, `label: "rank"`. Then `$F apply-batches $D rank --by "Claude Sonnet (rank.md)"`
   and `$F review $D`.

## 3. Stages 4-7 (prior art, leaf, vet, skeptic)

1. **Cost check.** The gold test measured about 75k subagent tokens per agent and about 240k per row whose scans are
   online. Rows with no scans and no pointer to an original elsewhere skip the leaf agent (`queue` writes that result
   in code), so they cost about half as much. Tell the user how many rows you will queue and the rough cost. Above
   `--limit` (default 10), wait for their go-ahead.
2. `$F queue $D --tier A --limit <limit> --by "<your model>"` prints the items `[{n, leaf}]`. Take tier B only if
   asked, or if tier A is empty.
3. Run the Workflow tool with `scriptPath` = `$R/.claude/skills/sweep/workflows/stages.js` and args
   `{root: $R, dir: $D, ns: <items>, date: "<today>", by: "<user>, with Claude (lead harness)", scratch: "<your scratchpad>/sweep_leaf"}`.
   Page images go to the scratchpad, never into the repository.
4. `$F ingest $D`. If it reports a row with no usable stage file but a later one present, re-run that stage for that
   row with one agent, using the brief that `workflows/stages.js` builds.
5. `$F export $D` and `$F check $D`. Check must print `result: pass`.

## 4. Read the results yourself before reporting

- **Every `open`** (stage `lead_open`): open its `stages/*/<n>.json`, look at one scan crop yourself if there is
  one, and check the skeptic's searches. An `open` you have not checked is not reported as open.
- **Every close at stage 4 or 5**: the citation or the leaf description must show it. A doubtful close goes back to
  `lead` with an `unvetted` reason.
- **Catalogue entries met on the way.** A stage that finds a catalogue entry already read, as the gold test did for
  catalogue 625, is a finding: report it, and fix the entry only with the user's go-ahead.

## 5. Write up and stop at the gate

1. `$F readme $D --by "<user>, with Claude"` writes `README.draft.md`. Turn it into `$D/README.md`
   (`research/SWEEP.md` section 4): the routes that worked and those that blocked, every term with its hits, the
   finds best first in words, what was excluded, and **what is left** (unqueued tier A and B rows, key leads, hosts
   for the Chrome lane, editions to open). Delete the draft.
2. `python $R/research/_index.py`.
3. Report in under 250 words: the source, hits → kept → ranked → queued, the opens (checked), the closes, the best
   unvetted leads with their blockers, any catalogue errors found, what blocked, the cost (agents, tokens), and
   what is left.
4. **Stop.** Ask the user whether to merge the leads: `research/archive_sweep_2026-10/merge.py --write`, then
   `python docs/_check_catalogue.py --promote <id>` for each open lead whose block passes the gate, the COVERAGE.md row,
   and a commit (stage by explicit path). None of these is done without their yes.

## Rules that always hold

- One request every 2-3 s per host; stop a host at the first 403 or 429. Never get round a CAPTCHA or a login wall.
- At most two page-image agents at once (`workflows/stages.js` enforces it); they share the session's rate limit
  with you.
- Agents write only `$D/batches/` and `$D/stages/`; never `catalogue.json`, `research/leads.json`, `docs/` or other
  sweeps.
- A model's verdict is a claim to check, not a fact. Opens and kills are reported only after you have read the
  evidence behind them.
- When you change a prompt because of what a run showed, write the lesson in `research/harness/PLAN.md`.
