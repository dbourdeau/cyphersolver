# Lead-hunting harness: plan (30 Nov 2026)

Status: the MVP (stages 1–3, plus a stage 2b ranking pass) was built and run once on 30 Nov 2026:
`funnel.py`, `adapters/base.py`, `adapters/arkivportalen.py`, `prompts/triage.md`, `prompts/rank.md`; the run is
`research/sweep_2026-11-30_arkivportalen/`. Internet Culturale (the first choice) showed a firewall CAPTCHA to curl
and an error page in Chrome; PARES returned its IP-wide 429.

Changes from the MVP run, now part of the plan:
- **Code rules before models.** Adapters inherit dates from parent units, so post-1950 material dies in code.
  Each adapter gets an `enrich()` hook for whatever its metadata can settle.
- **Stage 2b, rank (Sonnet, text only).** Haiku triage is kept as a recall filter, with no false drops on this run,
  but it keeps far too much. A Sonnet pass sorts survivors into A (messages named), B (likely), C (about cipher),
  and stages 4–7 take A first.
- **Planner pre-check by portal and API host** (`grep -ril "<host>\|<portal>" research/*/README.md`). `COVERAGE.md`'s
  "Never swept" table is stale: Arkivportalen had been swept on 2 Nov.
- **Dedup matches path variants**, and a later stage still needs name extraction for name-level `known.py`.

Stages 4–7 were built on 30 Nov 2026: `prompts/priorart.md`, `leaf.md`, `vet.md`, `skeptic.md`; `funnel.py
queue/show/ingest/export/check`; the saved workflow `.claude/skills/sweep/workflows/stages.js`. They were run on
7 Arkivportalen rows in two runs (25 agents, about 1.9M subagent tokens). All 7 ended as leads `unvetted`, with
named blockers, because none has scans online. Lessons, applied:
- **Agents cost about 75k tokens each, mostly loading the project context**, so the saving is in running fewer
  agents. `queue` writes the stage 5 result in code for units with no scans and no pointer to an original elsewhere.
- **The vetter must not `open` a telegram file from its title** (`vet.md`). The Opus skeptic refuted both such opens
  with good arguments: telegram printouts held in clear, a mixed subject folder.
- **`show` must not leak earlier runs' outputs** into a re-run.
- Not yet solved: Haiku prior art names the edition but does not open it (Danske Kancelliregistranter for the 1548
  letter). Next: escalate a row whose only blocker is `edition_unopened` to a Sonnet "edition" pass, instead of
  giving all of stage 4 to Sonnet.
- The leaf agent on real scans was tested in the blind gold test (below).

**Blind gold test, 30 Nov 2026** (`gold/run_2026-11-30/RESULTS.md`; tools `blind_known.py`, `gold/score.py`): 18
already-vetted rows, 8 open, 8 read, 2 not cipher, with the verdicts hidden. After one round of fixes the result is:
no wrong kills, 5 of 8 read letters killed before the vetter, no false opens. That meets the bar. The run found two
catalogue errors: **625 is read** (Stile to Henry VIII, 1514, Bergenroth CSP Spain ii no. 165; Tomokiyo marks it
solved), and **568 has a glossed letter** (D 4 113/9 Bl. 2). Cost is about 240k subagent tokens a row with scans
online. The `/sweep` skill (`.claude/skills/sweep/`) was added the same day and dry-run on cached Arkivportalen hits (harvest, triage and rank workflows, apply, dedup, readme). Still open: a cheaper leaf pass, and a Sonnet pass that opens editions.

## What already exists (keep it, wrap it)

| Piece | Role in the harness |
|---|---|
| `research/SWEEP.md`, `archive_sweep_2026-10/BRIEF.md` | Sweep rules and the `candidates.json` row schema. These stay the source of truth, and agent prompts point to their sections instead of copying them. |
| `research/VET.md`, `research/vet.py --check/--apply` | Vetting rules, plus a mechanical gate on `vetting.json` |
| `archive_sweep_2026-10/known.py`, `sweep_2026-11-11_german/decode_search.py` | Duplicate and DECODE checks: code, no model |
| `archive_sweep_2026-10/merge.py --write`, `docs/_check_catalogue.py --promote` | The human/Opus gate into `leads.json` and `catalogue.json` |
| `COVERAGE.md`, `research/README.md`, memory "routes" files | What the planner chooses from, and how each host can be reached |

**The number that drives the design.** Of about 790 vetted leads in `research/leads.json`, 550 turned out to be
read or partly read, 120 were not cipher and 96 were duplicates. Most effort goes into leads that die at vetting.
So the harness has to **kill cheaply and early**: dedup and prior-art checks run before any image is opened, and
cheap text checks run before expensive vision checks.

## Roles and models

| Stage | Who | Model | Input → output |
|---|---|---|---|
| 0. Plan | main session or `/sweep` skill | **Opus** | COVERAGE + README + routes memory → 1–5 *sweep cards* (host, route, terms in the right language and old spellings, budget, known dead ends) |
| 1. Harvest | **Python adapter**, not a model | none | sweep card → `hits.jsonl` (record id, title, date, shelfmark, url, image url). Cached, rate-limited, and stops at the first 403 or 429 with `needs_chrome` |
| 1b. Write a missing adapter | agent | Sonnet | API docs and a sample response → `adapters/<host>.py`, written once per host and reused |
| 1c. Chrome lane | one agent, serial | Sonnet | hosts flagged `needs_chrome` → the same `hits.jsonl` rows. Never more than one Chrome agent, and no CAPTCHA |
| 2. Triage | agent, batches of about 50 hits | **Haiku** | catalogue text → keep/drop + reason (date > 1950, shorthand, "deciphered" in the description, key only → `key_leads`) |
| 3. Dedup | `known.py` + `decode_search.py` | none | drops anything already held; attaches R-numbers |
| 4. Prior-art quick kill | agent | Haiku (web search) | Cryptiana `unsolved.htm` and `GL.htm`, plus the edition or calendar on archive.org → `printed` / `not found` / `couldn't open` |
| 5. Look at the leaf | agent, **at most 2 at a time** | **Sonnet** (vision) | image at ≥1500 px → bare / glossed / not cipher / no image + extent. Images go to scratch |
| 6. Write the row + vet | agent | Sonnet | survivors → a `candidates.json` row; leads that reach `open` also get a `vetting` block, checked with `vet.py --check` |
| 7. Skeptic | agent, only on `open` | **Opus** | "find the edition that prints this": tries to refute; a refutation sends the lead to `read` |
| 8. Gate | you + main session | Opus | `merge.py --write`, `--promote`, COVERAGE row update, `_index.py`, commit |

Opus appears only at the two ends (stages 0, 7, 8). Most hits never reach a model at all, and those that do mostly
meet Haiku. Sonnet sees only survivors.

## Files to build

```
research/harness/
  PLAN.md                 this file
  funnel.py               state machine over research/sweep_<date>_<x>/funnel.jsonl:
                            --init <card.json>, --next <stage> --limit N (prints a batch),
                            --apply <stage> <out.json>, --stats (yield per stage), --export (candidates.json)
                          idempotent and resumable; an agent killed mid-batch loses only that batch
  adapters/base.py        search(term, page) -> rows; disk cache in scratch; 1 req / 2-3 s; 403/429 -> needs_chrome
  adapters/<host>.py      one per source (Gallica SRU, Internet Culturale, PARES, BNP, ArchiveGrid, APE, IA full text, ...)
  prompts/                triage.md, priorart.md, leaf.md, vet.md, skeptic.md: short, citing SWEEP.md / VET.md sections
  gold/                   eval set built from leads.json verdicts (see Calibration)
  runs.jsonl              one line per run: hits, survivors per stage, agent count, tokens, leads, promotions
.claude/agents/           cipher-triage.md (haiku), cipher-priorart.md (haiku), cipher-leaf.md (sonnet),
                          cipher-vetter.md (sonnet), cipher-skeptic.md (opus): model + narrow tool list in frontmatter
.claude/skills/sweep/workflows/stages.js
                          saved Workflow: args {sweep_dir, budget}. pipeline() over funnel batches:
                          triage -> dedup (shell) -> priorart -> leaf -> vet -> skeptic, each with
                          agentType = the agent above; log() what each cap dropped
.claude/skills/sweep/SKILL.md
                          /sweep <archive | auto> [budget]: Opus plans the cards, runs adapters, launches the
                          workflow, then does stage 8 and writes the sweep README from funnel --stats
.claude/skills/vet-batch/SKILL.md
                          /vet-batch [n] [--online]: stages 4-7 alone on the 360 unvetted leads (vet.py --list)
```

## Calibration before trusting cheap models

`leads.json` already holds about 790 labelled outcomes (read / partly read / not cipher / duplicate / open). Build
`gold/` from them: catalogue text in, verdict out. Run Haiku and Sonnet triage and the prior-art kill against it,
and measure two numbers:
- **false drops**: real open ciphers that triage threw away. This number must be close to zero, because a drop is
  never looked at again.
- **kill rate**: the share of eventually-read leads that are caught before stage 5.

Pick the cheapest model that keeps false drops near zero. Re-run the eval whenever a prompt changes.

## Rules the harness must keep (from CLAUDE.md, SWEEP.md, memory)

- Agents write only inside their own sweep folder. No agent touches `catalogue.json`, `leads.json`, `COVERAGE.md`
  or `docs/`, and promotion stays at stage 8.
- At most 2 vision agents at once, writing after every item (the 18 Sept rate-limit lesson).
- Polite rates per host. Never solve a CAPTCHA; bot walls go to the Chrome lane, and if that is blocked too, you
  are asked.
- Page images stay in scratch and git-ignored. A "glossed" call is never made below 1500 px.
- Record searches that were run and found nothing as well, so COVERAGE can close rows.

## Build order

1. **Prerequisite:** this checkout is 1,326 commits behind `origin/main`. Do `git stash` then `git pull` (or work
   in a fresh worktree) before building anything.
2. **MVP (one source, text stages only):** `funnel.py`, `adapters/base.py` and one adapter for a big unfinished
   run from COVERAGE: Internet Culturale full text ("cifra", 28,624 hits, only the manuscripts filter read) or the
   PARES bare terms. Add triage + dedup, and look at the drop list by hand.
3. **Calibration:** build the gold set and run the triage and prior-art evals; choose the models.
4. **Full funnel:** the leaf, vet and skeptic agents plus `cipher-sweep.js`; run one card end to end and compare
   with what a hand sweep found.
5. **Skills:** `/sweep` and `/vet-batch`, Chrome lane, `runs.jsonl` metrics (cost per promoted lead).
6. **Unattended runs:** a local scheduled task for overnight script-friendly sweeps. Chrome-lane hosts stay for
   attended runs, because the bot walls need you.

## Decisions for you

- **Budget per run** (tokens, or hits per host). The plan defaults to the SWEEP.md cap of about 300 requests per host.
- **Promotion:** the plan keeps it manual (stage 8). Auto-promote after an Opus skeptic pass is possible, but every
  `open` puts a cipher in front of solvers.
- **Issue claim** (SWEEP.md §2): needed for contributors, maybe not for your own runs.

## Review by Brice Dudout (PR #1128, 1 Dec 2026) and what was changed

- **Deterministic prior art moved into code** (`funnel.py dedup` → `auto_prior` on each row, shown to the agents by
  `show`): a grep of `unsolved.htm` for the row's shelfmark tokens, record numbers and R-numbers, keeping link targets
  (Tomokiyo puts PARES ids in hrefs) and noting a "Solved" label; and the open pull requests whose title, branch or
  files name those tokens (`gh pr list`). On the gold rows it flags n12 (cat. 625, PARES 2208053, "Solved") with no
  false hit elsewhere. `queue` skips rows an open PR names (`--include-pr` to override).
- **`priorart.md`**: quote the DECODE Status field of any R-number; search `pangoleen/cipher-readings`, WAINUT,
  HistoCrypt, Cryptologia and the repo's open PRs; an "archive → standard edition" table (CSP Spain, L&P, CSP
  Foreign/Domestic/Venetian, HMC, Edizione nazionale, Nunziature, Négociations, Austro-Turcica …); `read` needs a
  citation to the same document (date, correspondents, incipit or folio); an extract or summary is `partly_read`
  (closes the row as partly read); an archive's "deciphered" note alone is not a citation.
- **`leaf.md`**: Gallica full size through `openapi.bnf.fr/iiif/image/v3/.../full/max/...`; match a neighbouring
  decipherment to the letter (date, correspondents, first words, length) and say whether it matches; page images
  never go into the repository or the site, not even as crops (DECODE, BL, AGAD above all).
- **Second round** (his reading of `funnel.py`, 1 Dec 2026): a failed `gh` call (non-zero exit) now records the
  open-PR check as unchecked, not as "no open PRs"; a PR with 100 or more files has its full file list paged through
  `gh api .../pulls/<n>/files` (`gh pr list --json files` stops at 100); a "Solved" label is read from the matched
  Tomokiyo entry only (entries split at their `<H2>`-`<H4>` headings), not from the 700 characters before the match;
  `queue` also holds rows with a Solved hit (`--include-solved` to override), since the code already has the likely
  citation; `ingest` enforces the same-document rule: a `read` without `same_document` (date, correspondents,
  incipit or folio) goes on to the leaf stage instead of closing the row; `show` on an unknown row prints a message.
- **Not done yet**: `blind_known.py` should also hide catalogue numbers inside `targets/*/NOTES.md` for gold rows
  (n14 artefact); the open-PR check matches titles, branches and file names, not the contents of `leads.json`
  diffs; reserved leads only matter for vetting existing leads (a sweep row that matches a lead is `known` and never
  queued).
