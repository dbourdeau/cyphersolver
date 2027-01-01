---
name: review-prs
description: Run a full review round over every open pull request and issue in dbourdeau/cyphersolver - triage by who owes the next move, verify each submission in a scratch worktree, decide, post comments, merge, close stale threads, write up what landed and report. Use when the user types /review-prs. Arguments, any order - `auto` (the user pre-approves the routine outward steps listed below), PR or issue numbers to limit the round, `prs` or `issues` to do only one kind, `dry` to stop after the review drafts, `unattended` for a scheduled run that never asks (implies `auto`).
argument-hint: "[auto] [unattended] [dry] [prs|issues] [N ...]"
disable-model-invocation: true
---

# Review round: every open PR and issue

Arguments: `$ARGUMENTS`. The house rules this follows are in `CONTRIBUTING.md` ("Review and merging", "How credit
is recorded"), README Conventions ("Open items, and closing issues", the read bar, the vetting bar) and
`.github/CODEOWNERS`. Read the sections you need; do not work from memory of them.

Two maintainers: Daniel Bourdeau (`dbourdeau`, the owner; this session posts as him) and Brice Dudout (`bdudout`).
Write in plain English in every comment; contributors are often not native speakers.

## What `auto` approves, and what it never does

Without `auto`, every outward step waits for the decision table in step 4. With `auto`, the user's invocation is
their approval, for this round only, of:

- posting the review comments drafted in step 3 (on PRs and issues);
- approving the CI run of a first-time contributor whose diff touches only `targets/`;
- merging a PR whose verdict is **merge** (step 3 bar met, both required checks green on the final head), including
  the fast-forward `git push origin HEAD:main` that waives the code-owner review (step 5);
- closing a contributor's thread that is stale under the four-day rule, with the closing comment;
- pushing a maintainer commit to a PR branch (a `reading_review` block, a merge of main) when that is all the PR lacks;
- the integration branch and PR of step 6;
- the close-outs of step 0b and step 5 (closing what is finished, each with its comment).

Even with `auto`, stop and ask (one AskUserQuestion with all of them together, at the step-4 point) for:

- closing, merging or approving anything authored by `bdudout` (he is a maintainer; Daniel decides each time);
- anything the review marks **doubtful**, or a verdict other than merge / request changes / close stale;
- held material: State Papers Online (Gale) material from a signed-in session, BnF fr. 3029 / fr. 3092 (never
  republish or send to DECODE without asking), contributed transcriptions not yet cleared for DECODE;
- a repository-setting change (rulesets, merge methods, secrets, workflows' permissions), a force-push (never), a
  push refused by the permission classifier (report it with the exact command; do not retry another way);
- closing an issue that carries a contributor's unanswered question.

## `unattended` (scheduled runs)

A scheduled task starts `/review-prs auto unattended` four times a day (set up by Daniel on 10 Dec 2026, full auto
chosen: merges included). In this mode:

- **Never call AskUserQuestion** and never wait for an answer. Everything on the stop-and-ask list above is left
  undone and listed in the report under **"Needs Daniel"**, with the proposed action and the exact command. Do the
  rest of the round.
- **One run at a time.** First thing, before setup: the lock is `$(git rev-parse --git-common-dir)/review-prs.lock`.
  If it exists and its mtime is under 8 hours old, print "previous round still running" and stop. Otherwise write
  the current time and session into it, and delete it at the end of step 8, also when the round stops early or
  fails (an older lock is a crashed run: take it over and say so in the report).
- **Nothing new, nothing done.** Always run the step-0b close-out first. Then, if triage shows no "our move" and no "stale" item, and there is nothing in the
  open integration PR to refresh, write a two-line report, release the lock and stop.
- **One integration PR.** Before step 6, look for an open PR by dbourdeau whose head branch starts with `review-`
  (`gh pr list --author dbourdeau --search "head:review-"`). If there is one, work on that branch (merge
  `origin/main` into it, plain push) instead of opening another.
- **Merge waits are bounded.** Wait at most 30 minutes for a PR's checks; if they are still pending, leave it for
  the next run and say so.
- Send the report with SendUserFile, `status: "proactive"`, so it reaches Daniel's phone.

The user may also say "make these decisions for me" mid-round: then decide conservatively, write the reason into
each comment, and still ask for the list above.

## 0. Setup

1. `git status -sb` in the shared checkout and leave it alone: other sessions use it. All work happens in scratch
   worktrees under the scratchpad (`<sp>` below).
2. `git fetch origin --prune` then
   `git -c core.longpaths=true worktree add <sp>/rv-main --no-track -b review-<YYYYMMDD> origin/main`.
3. Snapshot and triage:
   `python .claude/skills/review-prs/triage.py <sp>/review [numbers...] [--prs-only|--issues-only]`.
   It writes `snapshot.json` (every thread, comments, reviews, commits, files, checks) and `triage.json` and prints
   the buckets: **our move**, **stale** (author silent 4+ days after our last comment), **dbourdeau's own, waiting
   on bdudout**, **waiting on author**, **standing** (Daniel's own issues). Commits count as an author's reply.
4. Read the last round's lessons before starting: the `pr-review-round-recipe` memory and the `## Lessons` list at
   the end of this file.

Do nothing with "waiting on author" threads under four days (unless the author pushed and the bucket is wrong:
spot-check the newest few). "Waiting on bdudout": list them in the report only.

## 0b. Close out what finished

Every round, before reviewing anything new, close the threads whose work has landed. Nothing stays open on GitHub
to carry open items: they go in the target's NOTES.md (`## Remaining gaps`, `## Escalation`) and profile.json
(README Conventions, "Open items, and closing issues").

1. **Landed integration PRs.** List the integration PRs merged in the last 30 days:
   `gh pr list --state merged --author dbourdeau --search "head:review-" --json number,body,mergedAt,mergeCommit`.
   Each body carries a `## Carries` section (step 6) with one line per thread: `Closes #N`, `Supersedes #N` or
   `Records #N`. For every one of those threads still open, close it with a comment: "Landed on main in #<int>
   (<merge commit short sha>): <what of theirs went in, and the page link if written up>. Still open: <list, or
   'nothing'>; recorded in `targets/<folder>/NOTES.md`. Thank you, <name>. Reopen at any time." Use `gh pr close`
   for a superseded PR, `gh issue close --reason completed` for an issue.
2. **Merged PRs and their issues.** For PRs merged in the last 7 days
   (`gh pr list --state merged --search "merged:>=<date>" --json number,body,closingIssuesReferences`): any issue
   in `closingIssuesReferences`, or named as the PR's subject in its body ("solution for #N", "for issue N") and
   fully answered by it, that is still open: close it with a comment linking the PR. Partly answered: comment what
   is left, and leave it open.
3. **Integration PR closed unmerged**: its threads are not done. Reopen nothing; note them for this round's review.
4. Brice's threads (author `bdudout`) are never closed here: list them under "Needs Daniel" (or ask, without
   `unattended`).
5. Then run triage again (step 0.3) so the buckets reflect the closes.

## 1. Read every "our move" and "stale" thread in full

`gh pr view N --comments` / `gh issue view N --comments`. For each, write one line in `<sp>/review/plan.md`:
what is asked, what we promised last, and what kind it is:

- **PR, new or updated result** (a reading, a key, a transcription, a new target): full review, step 2.
- **PR, tooling / site / docs**: code review (`/code-review` level medium on the PR is fine), step 2 light.
- **Issue, solution or new cipher submitted in the issue**: treat as a PR we build ourselves (intake): verify like a
  PR, and if it passes, the integration branch of step 6 adds the target. Credit the submitter.
- **Issue, lead or vetting**: check against the vetting bar; a passing lead is promoted only by
  `python docs/_check_catalogue.py --promote <id>` in the integration branch, never by hand.
- **Issue, correction or question**: check the claim against the sources and the repo, answer, fix in step 6.
  A question fully answered in our comment, with nothing left for the author or for us, is closed with that
  comment (step 5). A correction we decline is closed with the reason. A correction we make goes in the
  integration PR's `## Carries` as `Closes #N`.
- **Stale** (four-day rule): no review; draft the closing comment (step 3, last bullet).
- "Working on: catalogue N" notices: check `python docs/_check_catalogue.py --claim` rules (3 live claims each,
  14 days) and record the claim in the integration branch; reply in one line, and list it as `Records #N` in the
  integration PR (it closes when that lands; the claim itself lives in the catalogue).
- Whatever a thread leads to, write its closing route in `plan.md`: merged directly, carried by the integration PR
  (`Closes` / `Supersedes` / `Records`), answered and closed now, stale close, or left open with who owes the move.

## 2. Verify (parallel reviewers)

Fetch every PR head once: `git fetch origin "+refs/pull/*/head:refs/remotes/pr/*"`.

Spawn reviewer agents (Agent tool, general-purpose), at most **4 at a time**, each with **its own worktree**
(`git -c core.longpaths=true worktree add --detach <sp>/rv-N pr/N`) and one or a few PRs. Each writes
`<sp>/review/out/<N>.md` as it goes (append, so a rate limit loses nothing). Brief each agent with this checklist
and the paths, not your opinion of the PR:

1. **Scope.** Files touched; whether it stays inside `targets/<folder>/` (contributors) or touches owned shared
   files; whether a branch is stacked on another PR. One key, one entry (writeup skill section 0).
2. **Checkers, on the PR head in its worktree:** `python docs/_check_profile.py <folder>`,
   `python docs/_check_terms.py <folder>`, `python docs/_check_writeup.py --gate`, and for a finished target
   `python docs/_check_writeup.py <slug>`. Record failures verbatim. CI's `gate` and `reading` results are in
   `triage.json`; read the failing job log with `gh run view --log-failed`.
3. **Reproduce the numbers.** Recount every count the PR states (tokens read, figures, words, controls, held-out
   scores) from the committed files; rerun any replay or solver script it ships, if it runs in under ~10 minutes.
   A claim that cannot be reproduced from the repo is a request-changes point.
4. **Read the reading.** Does the decipherment build sentences in the stated language (`lm.best_language`)? Does
   it meet the read bar (75% of words read as sense, in coherent sentences; 40% for "read in part") if it says so? Is "decoded, not read" / "read in part"
   used honestly, with `## Remaining gaps` and `## Escalation` in NOTES.md?
5. **Prior art and contamination.** Search DECODE, Tomokiyo, Lasry (GL.htm), the printed calendar or edition, and
   a web search, for an existing decipherment. If one exists: credit it, `outcome.method` must say so, and record
   when it was found.
6. **Credits.** `outcome.credits` and `outcome.provenance` in profile.json, ids from `contributors.json`; the lead's
   finder gets the `new cipher` credit; never credit from git authorship alone.
7. **`reading_review`.** A reading merges only with a review graded A or B by someone other than its author. The
   reviewer agent grades it and writes the block with `"by": "PR review of #N (AI agent, for the maintainers); not
   a person"`: never Daniel's name. The contributor's self-grade does not count.
8. **Images.** Where the PR transcribes from a scan, open the scan (routes in the access memories) and check a
   sample of figures, more where the PR flags doubt. If the source refuses every route, say so.
9. **Held material and privacy.** Flag anything in the held list above, personal data, local paths, or secrets.
10. **Verdict**, one of: **merge** · **merge after maintainer fix** (say the exact fix, e.g. add reading_review,
    merge main) · **request changes** (numbered, each with what would satisfy it) · **doubtful** (needs Daniel) ·
    **close** (duplicate, superseded, out of scope; say why) · **hold** (author promised a refresh; keep their date).
11. **Draft comment**: plain English, what we checked and reproduced, the verdict, numbered asks. No praise
    padding. Thank the contributor once.

Tooling PRs: run the code review and any tests; the same verdict list applies.

For issues: one agent can take several. Same out-file format.

## 3. Decide and draft

Read every `out/<N>.md` yourself and check the verdict against the evidence in it (an agent's confident merge with
an unreproduced count is not a merge). Then draft in `<sp>/review/comments/<N>.md`:

- merge: a short comment of what was verified; the reading_review commit if needed.
- request changes: numbered list.
- stale (four-day rule): "Closing under our four-day rule (README Conventions, 'Open items, and closing issues'):
  no reply since <date>. Still open: <list>. Reopen at any time, or open a new PR, and we will pick it up."
  Record the open items in the target's NOTES.md (`## Remaining gaps`) in step 6 if the thread carried any.
- intake from an issue: say what we will add and how they are credited; the issue closes when the integration PR
  lands.

If `dry` was given: write the report (step 8) with the drafts and stop.

## 4. Decision table

Show one table: number, author, kind, verdict, the outward action proposed, and anything needing Daniel. Then:

- without `auto`: one AskUserQuestion — "Approve all recommended" (Recommended) / "Approve all but the
  bdudout and doubtful items" / "Let me pick" / "Post nothing". On "Let me pick", ask per group, not per item.
- with `auto`: ask only about the stop-and-ask list, in one AskUserQuestion; carry on with the rest meanwhile.
- with `unattended`: ask nothing; the stop-and-ask items go to the report's "Needs Daniel" section.

## 5. Act

In this order, each from the scratch worktrees, never the shared checkout:

1. **Approve CI** for first-time contributors whose diff is only `targets/`
   (`gh api -X POST repos/dbourdeau/cyphersolver/actions/runs/<id>/approve`); come back to their review when CI
   reports.
2. **Maintainer fixes on PR branches**: push the `reading_review` commit or a merge of `origin/main` to the PR
   branch (plain push; never rebase or force). Fork branches accept it only when "allow edits by maintainers" is
   on; otherwise do the fix in the integration branch after merge.
3. **Post comments** (`gh pr comment N --body-file`, `gh issue comment`). Request-changes and hold verdicts end here.
4. **Merge**, one PR at a time, oldest first:
   - Try `gh pr merge N --rebase`. Merges are rebase-only on this repo; squash is off and stays off.
   - If the ruleset refuses (code-owner review, merge commits on the branch): in a worktree on the PR head, merge
     `origin/main` (conflicts in generated files: take main's — `docs/*.html`, `_dates.json`, README counts; on a
     README Results conflict fix `results.json` and run `python docs/_results.py`), push to the PR branch, wait
     for `gate` and `reading` to pass on that head (`gh pr checks N --watch` in the background), then
     `git push origin HEAD:main` as a fast-forward. GitHub marks the PR merged. Main moves often: expect to repeat.
   - If the push is refused by the permission classifier, stop merging, and give Daniel the exact commands.
   - A branch carrying a commit that must stay out of main: open a fresh PR from a new branch with the good commits.
   - After each merge, close the issues it answers (as in step 0b.2), with a comment linking the PR.
5. **Close** stale threads with their comment (`gh pr close N --comment` / `gh issue close N --comment`), and
   superseded or duplicate ones, and questions fully answered this round (closing comment = the answer, plus
   "reopen if this doesn't settle it").

## 6. Integrate what landed

In `<sp>/rv-main` on `review-<date>`, after `git merge --ff-only origin/main`:

- **Write-ups.** For each merged or intake target that now reads as finished (NOTES says read / read in part /
  explained / closed), run the `/writeup <folder>` skill, starting with its section 0a escalation (a third of
  "finished" targets turned out workable in past rounds). Several targets: write-up agents, one per one or two
  targets, each editing only its own target's files and page, and returning the shared-ledger edits
  (`SOLVED_CATALOGUE.md`, `SOLVED_RANKING.md`, `docs/_manifest.py`, `results.json`, `docs/findings.html`,
  `decode_updates/queue.json`, `catalogue.json` outcome) as exact old/new text in `<sp>/review/wu/<slug>.json`.
  Apply the shared edits yourself, once; renumber SOLVED_* once by score (competition ranking) and fix the
  "N rows" header. Every new page gets its claims review (`.claude/skills/writeup/claims-review.md`, a separate
  read-only agent), then `python docs/_check_writeup.py --reviewed <slug> --claims-reviewed`.
- **Pages changed under a merged PR**: re-read the page against the new NOTES/profile and run
  `--reviewed <slug>`.
- **DECODE queue**: every merged target adds its `decode_updates/queue.json` entry, even unread (contributed
  transcriptions carry a hold note until the contributor agrees).
- **Leads and claims** from issues: `--promote` / `--claim` through `_check_catalogue.py`; `python
  docs/_check_catalogue.py` must print `result: valid`.
- **Corrections** from issues, and the open items of closed stale threads into NOTES.md.
- Build from `docs/` with `PYTHONUTF8=1` in this worktree; commit only the new pages' generated files,
  `_dates.json`, `_page_sources.json`, `contributors.html` and touched notices; `git checkout -- docs` the rest of
  the build output **in this worktree only**, then `python docs/_check_writeup.py --gate`.
- Edit `profile.json` and `docs/keys.json` by text insertion, never a JSON re-dump. Files are CRLF
  (`core.autocrlf=true`): scripts read with `newline=''`.
- Stage by explicit path; commit with `git commit -m ... -- <paths>`.
- Open the integration PR (`gh pr create`, ending with the attribution line) and request `bdudout`. Its body has a
  `## Carries` section, one line per thread it settles, so a later round can close them (step 0b):
  `Closes #N` for an issue it resolves (solution added, lead promoted, correction made); `Supersedes #N` for an
  original PR whose content it applies instead of merging it; `Records #N` for a claim notice or a stale thread
  whose open items it writes into NOTES. GitHub closes `Closes #N` issues by itself on a normal merge, but not
  always on the fast-forward push, and never closes superseded PRs: step 0b does both. When stacking onto an open
  integration PR, add lines to its `## Carries` (`gh pr edit --body-file`), never drop one. Daniel's own result changes need Brice's review. If an earlier
  integration PR is still open, stack onto it rather than opening a competing one, and say so.

## 7. Checks before reporting

- `python docs/_check_writeup.py <slug>` prints `result: complete` for every written-up target.
- `python docs/_check_writeup.py --gate`, `python docs/_check_catalogue.py` and `_check_profile.py` on each touched
  folder pass in the integration worktree.
- Re-run `triage.py` and confirm every "our move" item moved to another bucket or is listed as left, with why.
- Every thread in `plan.md` has its closing route carried out: closed, in `## Carries`, or listed as left.

## 8. Report and clean up

Write `<sp>/review/REPORT.md`: counts per bucket; a table of every item handled (number linked, author, verdict,
what was done); merged PRs; written-up targets with their pages; closed threads (step 0b close-outs listed
separately); the integration PR link; what is
left and who owes it; anything refused or blocked, with the command for Daniel; and, at the top, a **Needs Daniel**
section (empty if nothing). Send it with SendUserFile and give the short version in the reply. Release the run lock.

Then `git worktree remove` every `<sp>/rv-*` worktree you created (keep the integration worktree until its PR is
pushed), and delete the `refs/remotes/pr/*` refs (`git for-each-ref --format='%(refname)' refs/remotes/pr |
xargs -n1 git update-ref -d`). Add any new lesson to the list below and to the `pr-review-round-recipe` memory.

## Lessons from past rounds

- One giant `gh pr list --json comments,reviews,commits` exceeds GitHub's GraphQL node limit; triage.py views PRs
  one at a time.
- `gh pr merge --admin` and `git push origin HEAD:main` were each refused by the classifier in one round and
  allowed in another: if refused, report, don't work around.
- Force-push to a PR branch is refused: bring a branch up to date by merging main.
- An integration PR with merge commits is not rebase-mergeable; it lands by the fast-forward push.
- While an integration PR waits for Brice, every merge to main can conflict with it (`contributors.json`,
  `queue.json`, a page): keep both sides.
- Agents on a model that hits its limit can't be resumed: start fresh ones on the `out/` files.
- digital.tcl.sc.edu (USC) has answered no route; say so instead of promising an image check.
- Windows worktrees deep under Temp need `git -c core.longpaths=true`.
- Parallel write-up agents can share one worktree only with disjoint files and no commits; the coordinator commits.
- The `reading` check hard-fails a text with no `reading_review`, even on a "read in part" target: add the block
  before the integration PR, not after.
- Frozen hash manifests (castillo1527, tupper SHA256SUMS) fail `gate`/`holdout` when a maintainer later edits a
  covered file: add an entry to `tools/hash_exceptions.json` (kind, matches_commit, reason).
- `contributors.json` and `.gitattributes` conflict when landing several PRs: use `bin/mergecontrib.py`-style
  handlers; generated pages and `_dates.json` take ours (`res.py`), then `python docs/_results.py`.
- A fix branch goes stale when the contributor pushes after you built it: re-check the PR head before landing.
- `gate` in a sparse or partial worktree is meaningless: run it in the full integration worktree.
- Before a build, `git clean -fdq -- docs` only in the scratch worktree; leftover untracked build output blocks the
  next merge of main. Commit, and check the commit succeeded, before `git checkout -- docs`.
- A fast-forward push of an integration PR closes its `Closes #N` issues with no comment: post the landing comments.
- Claims reviews found real errors in 4 of 17 new pages (a cross-reference, a "same key" claim, unsourced scores):
  always run them, and write corrected wording into the ledger lines too.
- 13 Dec round (lander): run exactly one lander (`land6.sh`) per worktree, never two (index-lock failures skip PRs); a STOP file only takes effect when the queue is empty. A fix branch built for a PR goes stale when the author pushes: the lander stops with rc 2, so re-review the new commits and rebuild `fix/Nd` (alias `fix/Nb` is what the lander prefers). Use `refs/remotes/pr/N` or a `prhead/N` ref: `pr/N` is ambiguous with local heads. Sparse worktrees for fix branches (full checkouts stall); conflicts in decode_updates/queue.json need a handler (keep main's entries).
- `tools/hash_exceptions.json` is keyed on the hash RECORDED in the manifest, not the current file hash; a maintainer edit to a hashed profile.json needs an entry before `gate` passes.
- Closing issues: a "Closes #N" merge closes them without our landing comment, so post the comment after the merge as a plain comment. Hide a comment with personal data with the GraphQL `minimizeComment` (classifier OFF_TOPIC), then say so in the reply.
- Decisions delegated by Daniel ("make these for me"): a grade C review cannot be recorded (schema), so such a PR is not mergeable as read; "read in part" is classified by the measured share, per README Conventions; a verification of a reading already published elsewhere is "read from existing decipherment", `Status: no write-up`.
- 13 Dec round (second pass, 109 PRs): the lander stops on conflicts it has no handler for. Handlers now needed: `tools/hash_exceptions.json` (merge the two `exceptions` lists by manifest+file+sha256, never take one side), `research/README.md` (take main's, re-run `research/_index.py`), `.gitignore` and `research/_index.py` (union), `research/leads.json` and `CATALOGUE.md` (by hand). A fix agent that rebases drops the PR head from its ancestry: lander rc 2, never rebase, cherry-pick onto the new head. A PR whose base is not main (stacked review PR) must not go through the lander: it fast-forwards the PR branch and reports MERGED while the PR stays open. Never work in the lander's worktree while it runs (even an idle lander): use a second lander with its own queue file. Fork PRs with maintainer edits off cannot take our commit: fix them in the integration branch. Reading gate on new targets: a class of "read in part" needs a reading_review on every text; "decoded, not read" for the rest; all entries "decoded, not read" means class "not read".
- 14 Dec round: build and land the integration PR LAST (or keep it out of the lander queue until it drains): every merged PR moves main, and the integration PR (contributors.json, `.gitattributes`) re-conflicts each time. The lander itself pushed it when its turn came; chasing it earlier cost four merges.
- `python tools/frozen_attributes.py --write` only in a FULL checkout: in a sparse tree it writes a short block (31 of 600+ folders) and breaks `gate`. A hash manifest left stale on main (jaff1883 profile) fails `gate` for every PR until fixed.
- The lander's own pushes put a PR head past its fix branch (rc 2): if the PR head already contains the fix tip, delete the fix branch and re-queue so it uses `pr/N`. rc 3 on `research/leads.json`: merge by lead id (`mergeleads.py`: ours-changed ids replace or append to main's).
- A fork PR with "Allow edits by maintainers" off (rc 5): do not wait; build `land-N` from the PR head plus our commits plus main, open a new PR with `Supersedes #N`, credit the author, close the old one after it merges.
- A `reading` failure on a merged intake is fixed by marking the document "decoded, not read" unless a reader really graded A or B; for a real 90% reading, spawn a reviewer to read 30+ sentences and write the block.
- Do not run `git sparse-checkout` without `MSYS_NO_PATHCONV=1` (it writes `C:/Program Files/Git/...` entries) and never in the shared checkout.
- 15 Dec round, **the lander must wait for the checks it needs**: a fork PR's runs need approval after each push; `gh pr checks --required` printed "no checks" and the lander merged ~30 PRs with no pre-merge CI (main's own push run was green). Now the lander approves `action_required` runs for the pushed sha itself and polls `commits/<sha>/check-runs` until both `gate` and `reading` are `completed:success` (rc 6 after 30 min). The approver cannot match fork runs by `pull_requests[]` (it is empty); never rely on it. A missing `gate` run on a sha (rc 6, only `reading` reported) is a GitHub glitch: re-queue once.
- 15 Dec round: `pr/N` can resolve to a stale local branch, not `refs/remotes/pr/N`: a lander that uses `pr/N` pushes a non-fast-forward (a false rc 5). Create `fix/N` at the live PR head, or use `refs/remotes/prchk/N`. rc 2 after our own earlier push: rename `fix/N` aside and re-queue.
- A new `reading_review` on a fork PR that the contributor wrote himself ("AI-assisted reading check", grade A) does not count: replace it with the reviewer's block (the schema takes one review per text) or mark the text "decoded, not read".
- rc 3 handlers now in `land12.sh`: `docs/contributors.html` (take main's page, re-insert our `<tr id=...>` rows), `research/leads.json` (3-way by id), generated `docs/solve/*.html` (ours). A page link to `contributors.html#<id>` fails `gate` until the page carries the anchor.
- Integration issues (step 6) split well across four agents by kind (verifications with edits / confirm-only + catalogue batches / promised fixes + claims / intakes), each on its own branch off main; they return the shared-ledger lines in `int/<K>_shared.json` and the lead applies them; merge the branches with no conflicts. `Closes #N` in the integration PR closes the issues on the fast-forward after all, with no comment: post the replies on closed issues too. The write-up backlog (80 finished targets with no page on 15 Dec) is a separate job, not part of the round.
- 16-17 Dec round: `git stash` is shared by every worktree of a repo; agents in parallel worktrees must never stash (two collided). A lander that loses `refs/pull/N/head` (GitHub stops serving it briefly) can pin it: `git update-ref refs/remotes/pr/N <sha>` once the head sha is confirmed unchanged, then requeue.
- Intake agents working in parallel each invent contributor ids: after merging their branches, grep contributors.json for one person under two ids and fold them into one before the build. `git add targets/*/profile.json` overflows the argument list on Windows: stage `$(git diff --name-only -- targets)`.
- Write-up agents return their SOLVED_CATALOGUE rows with a placeholder number (`NNN`, `{N}` or a guessed one) anchored after the same row: renumber them all in one pass. The ranking-row target text must start with the same name as the SOLVED_CATALOGUE row, or `_check_writeup.py` reports a MISS. A claims-review fixer may return a bare list of edits: wrap it as `{"edits": [...]}` for apply_wu.py.
- The integration PR's `reading` check fails on any reading changed by an intake that has no `reading_review`: check every `state: read` document an intake added, not only its first one, before opening the PR.
- The README no longer holds the Results tables (they are in RESULTS.md since #2597): on a README.md conflict take main's copy, then run `python docs/_results.py`. Taking "ours" puts back the old 1,600-line README.
- MSYS (Git Bash) rewrites a "/" inside a `gh ... -q` jq expression into a Windows path: fetch owner and repo name in two calls rather than joining them in jq.
- Land only through a guarded lander that polls `gate` and `reading` on the exact head sha and approves held fork runs after every push of a merge of main; a run left `action_required` on a superseded head shows as a 0-job failure and is harmless.
- New folders holding hashed files (`*.sha256`) need `python tools/frozen_attributes.py --write` before the integration PR, or `gate` fails on the .gitattributes block.
- Intake drafts for issues (`comments/I<N>.md`) are posted at landing, not earlier: when GitHub auto-closes the `Closes #N` issues, post the draft plus the landing line on each.
- `decode_updates/queue.json` is written with indent=1; SOLVED_RANKING edits from agents must match on the row text after the rank, which moves when other rows go in.
- `docs/_page_sources.json` holds the page review records (`--reviewed`), not just build output: never `git checkout` it after a build or before a commit. Reverting it silently drops every review recorded in the round, and the pages then report "no review record".
- Brice's (bdudout) threads, when Daniel says "review and apply passing ones": reviewers write exact old/new edit files per issue (`wu/B<N>.json`), and his PRs get maintainer fixes pushed to his branches, then land through the guarded lander like any other.
- A write-up agent's ledger anchors go stale when several agents anchor on the same last SOLVED_CATALOGUE row: have them use number NEXT and let one applier append rows in order.
- Frozen folders (a hashed NOTES.md): put a contributor's new notes in a separate file (`NOTES_<issue>.md`), never in the hashed file.
- Before calling a contributor thread stale, check that its last comment before ours does not already answer our question (round 12: #1650 had answered at 02:22, ours was at 16:08).
- `_check_catalogue.py --claim` (and any `save()`) rewrites catalogue.json's mixed line endings into a 70,000-line diff: insert the `reserved` block as text, keeping each line's own ending, and check `git diff --stat` is a few lines.
- A lander started with `( ... &)` inside a Bash call dies with the call; start it with `run_in_background` instead.
- Write-up agents sometimes emit ledger ops the applier does not know (`set_part_field`): convert them to plain old/new text edits on the JSON-escaped string, rather than editing the applier mid-round.
- One contributor filing many issues at once (round 14: 15 from orjanlax345): before reproducing, check ww1ciphers.com and DECODE for the contributor's own published decipherments. Most were "read from existing decipherment" with `counted` false, a catalogue status edit, not a target.
- The read bar is per document. A target at 80% overall with one document under 75% stays "read in part"; the checker refuses "read", so do not decide "read" from the overall share.
- Write-up agents invent ledger ops (`catalogue_row`, `set_part_field`); the applier takes a SOLVED_CATALOGUE NEXT row as a plain edit with `old: ""`.
- The site build writes CRLF into generated files that main keeps as LF (`_dates.json`, `contributors.html`, `findings.html`, `keys.html`, people pages): a 17,000-line `_dates.json` diff is that. Before committing, compare each file's line endings with HEAD and restore them.
- SOLVED_RANKING rows must carry the SOLVED_CATALOGUE row's sender text exactly, place names included ("Giuseppe Mazzini (London) → ..."); write-up agents drop them every time.
- A short letter (under 40 words, at most 2 holes) falls under the README short-text floor: check it before accepting an agent's "read in part".
- Landers started in parallel race each other: each merge to main moves it under the others, and after four retries they give up (round 16: 4 of 16 gave up). Run landers in one serial chain, integration PR last.
- A profile edit inside a folder with a SHA256SUMS manifest needs the manifest line refreshed (`tools/frozen_attributes.py --verify`), and a new manifest needs `--write` for the `.gitattributes` block; CI's gate fails on either.
- A SOLVED_RANKING conflict after renumbering: take main's copy, re-insert only the rows this branch changed (matched by bold name), renumber once.
- 18 Dec round 17: before a maintainer edit on a contributor's fix branch, check the folder's `SHA256SUMS` (`python tools/frozen_attributes.py --verify`). A hashed NOTES.md, WRITEUP.md or profile.json is left exactly as frozen, or gets a `tools/hash_exceptions.json` entry. Never rebuild local fix branches with `checkout -B fix/N <live PR head>`: that overwrites the fixes; keep the fix shas in a file and reset to them. `_check_catalogue.py --claim` rewrites all of catalogue.json to CRLF, so splice the claim lines back into the pre-claim copy. A `Closes #N` line on an integration PR also closes Brice's issues on the fast-forward, so carry his only as `Records` unless Daniel agreed.
- 20 Dec round 18 (54 PRs in one integration branch): merge every passing PR head into one branch, put all maintainer fixes in one commit on top, land once; GitHub marks each PR merged. Fix agents on disjoint folders in the same tree are fine, but each must queue shared-file edits (catalogue, contributors, leads, COVERAGE) as exact old/new text and one lead applies them; a second applier then finds them already in and reports "old occurs 0 times".
- On a conflict in a folder's key.tsv or outcome.texts, never take one side whole: #2673's merge dropped 17 codes and two texts. Rerun the folder's verify script after every hand merge.
- `--claim`, `--close`, `vet.py --apply` and `merge.py --write` rewrite their whole file (CRLF or LF flips on Windows): splice the changed lines back into the HEAD copy with difflib before committing, and check `git diff --numstat` against `--ignore-cr-at-eol` on every shared file.
- After a build, keep only the files of this round's pages and ledgers and restore the rest in batches (a 10,000-path argument list silently does nothing); fix line endings on kept generated pages the same way.
- Claims reviews caught a real error on 7 of 10 new pages (counts, a crop contradicting NOTES, an uncredited result). Never skip them, and send the findings back to the page's writer, who still has its context.
- A lead id taken in the integration branch can be taken on main meanwhile (two sessions both used 11389-11390): check `research/leads.json` ids after merging main and renumber ours.
- Never put a bdudout issue in `Closes #N`: the landing closes it. Use `Records #N (left open for Daniel)`.
- Round 19 (21 Dec 2026): before telling an author which folder to use, check that `targets/<name>/` is free: our round-18 ask sent #2919 into `rakoczi1704`, which is another published target (moved to `rakoczi1704b`). Take a contributor's name from `contributors.json`, never from the GitHub handle (OrjanLax345 is Vincent Johansson).
- Write-up and fix agents' catalogue `set_field` edits arrive without `old`: fill `old` from catalogue.json before the dry run. Several edits files that append to one contributor's `note` clash: apply them one at a time and re-anchor each on the note's current end.
- Claims reviews again found factual errors written by agents from the notes (a term of office read as 1866 for 1869, a plate put in the wrong book, a control misdescribed). The same error is usually in NOTES.md: fix the source too, and refresh a `SHA256SUMS.txt` the file is listed in (`frozen_attributes.py --verify` does not read those manifests).
- Merging `origin/main` into the write-up branch after the bot rebuilt #1's pages conflicts on those pages: take ours (they carry the content edits); the post-push rebuild regenerates the built parts. Before opening the PR, compare `git diff --numstat` with `--ignore-cr-at-eol` per file: built pages are LF in the repo and come back CRLF.
- A reading solved first by someone else (Pavuk, Raimund Mair) gets `Status: no write-up` on the perwich1670 precedent, not a page; say so in the round's report.
- 21 Dec round 20: commit the reading_review blocks for targets being written up with the merge-fix commit, or CI's `reading` fails on the integration PR. A write-up agent's `landed` date is the day the folder reached main, not its PR date. When the write-up claims reviews finish before the build, apply their fixes after the build (the build rewrites the pages). Re-anchor contributor-note appends per contributor id (`reanchor.py` with the id substituted). Fold a same-codebook submission into the existing folder as a subfolder, but leave the parent's hash-frozen NOTES/profile to its author.
- 21 Dec, after round 20: name the destination on every push of a review branch, `git push origin HEAD:refs/heads/<branch>`. A branch made from `origin/main` tracks main, and with `push.default=upstream` a plain `git push origin <branch>` landed on main with no PR and no `reading` check. Run the reading check (`.github/workflows/reading-check.yml`) locally before any push. A target whose every text is "decoded, not read" keeps the class "not read", also when a decipherment of the time exists (aubeterre1584).
- Round 22 (22 Dec): for prior art on any postcard or HCPortal item, search the AI register as JSON (https://ai.hcportal.eu/register/?format=json). A card's own page on HCPortal can still say "Not solved" after a reading is in the register: memmingen1918_walter was called a first break until its write-up.
- Start a write-up agent as soon as its target's maintainer fixes are in; do not wait for the integration PR to land. Commit the write-ups, then give the claims reviewers that commit in a second worktree while the build runs.
- `_check_catalogue.py --claim` rewrites every line ending of catalogue.json. Before staging, compare `git diff --numstat` with and without `--ignore-cr-at-eol`; if they differ, rebuild the file from HEAD's bytes plus the real hunks.
- After an integration PR lands, the bot's site rebuild conflicts with the write-up PR in README, contributors.html, `_dates.json` and `_subpage_dates.json`. Merge the two date files by key at both levels (indent 1 and 0); take ours for the rest, then run `python docs/_results.py`.
- Recount words from the files before posting a count in a review comment. In round 22, three posted counts were too high: open or bracketed words counted as read, and words split over a line counted twice.
- 30 Dec round (152 PRs in one branch): merge every approved head into one integration branch and land it by one fast-forward; GitHub marks them all merged and closes the `Closes #N` issues. Before that push, compare every PR head on GitHub with the branch (`git merge-base --is-ancestor`): two authors pushed during the last hour.
- Main moved five times while the branch was being checked. Keep a script that merges main, takes our side for `docs/` and the README counts, reruns gate and tests, pushes, waits for `gate` and `reading` on the exact commit, and stops when a person (not github-actions) has pushed. `docs/progress.json` and the `docs/*-audit.csv` files belong together: take all of them from one side, or `tests/test_progress.py` fails.
- Long one-line files (`_manifest.py`, `findings.html`, `profile.json`) conflict on every parallel edit; a word-level three-way merge (`git merge-file` on one token per line) solved all but a few.
- After a merge, do not renew checksum lists outside the folders you changed: `tools/frozen_attributes.py --verify` accepts main's lists as they are, and some are frozen on purpose.
- A manifest entry needs `title` and `blurb`; `keys.json` links need one of the five `how` words. Check both before the site build, which takes 10 to 15 minutes.
- When the state of a contributor's text is changed or a file is hashed inside its own `replay.py`, run that replay again: some assert that no review is present, or check LF-only hashes.
