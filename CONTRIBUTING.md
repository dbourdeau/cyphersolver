# Contributing

This repository is a shared ledger of historical ciphers: what has been deciphered, by whom, and how. The site is
<https://cyphersolver.com/>; the page for contributors is
[contribute.html](https://cyphersolver.com/contribute.html), and everyone credited so far is on
[contributors.html](https://cyphersolver.com/contributors.html).

## Six kinds of contribution

| Kind | What to send | Issue form |
|---|---|---|
| A solution to a cipher in the ledger | target, documents covered, key, decipherment against the ciphertext, how the key was obtained, prior publication | [Solution](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml) |
| A fuller reading of a partial one | the write-up and the gap (from its NOTES.md `## Remaining gaps` or [contributors.html#further](https://cyphersolver.com/contributors.html#further)), the value or reading you propose, the evidence for it | [Fuller reading](https://github.com/dbourdeau/cyphersolver/issues/new?template=further-reading.yml) |
| A new unsolved cipher | archive, shelfmark, folio, image link, date and correspondents if known, what you know of its status | [New cipher](https://github.com/dbourdeau/cyphersolver/issues/new?template=new-cipher.yml) |
| A new cipher with its solution | both of the above; say whether an unpublished result may be shown in full | [New cipher with solution](https://github.com/dbourdeau/cyphersolver/issues/new?template=new-cipher-solved.yml) |
| New ciphers found and vetted by your AI | the sweep folder your agent wrote from `research/SWEEP.md` (what it searched, each ciphered item found; an empty search counts), or the vetting file it wrote from `research/VET.md` (a verdict with its evidence for each lead) | [Leads from an archive](https://github.com/dbourdeau/cyphersolver/issues/new?template=lead-sweep.yml) |
| A verification of a reading here | the passage and images you worked from, where your reading agrees and where it does not | [Verification](https://github.com/dbourdeau/cyphersolver/issues/new?template=verification.yml) |

**Full texts.** A contribution that claims a document is read, in full or in part, has to include the complete
transcription and the complete decryption of every such document, and the key if you recovered, extended or
corrected it. They are shown on the write-up (inline, or linked when long), so that historians can use the text and
earlier contributors can judge the new reading. Please add a short summary of what each document says and its
historical context. A reading sent without its texts is recorded as a pointer until they arrive. (George Lasry,
October 2026.)

**A reading must read, in any language.** A mechanical decryption is not a reading. Before a contribution with a
reading is accepted, it must show for each document (George Lasry, 22 Oct 2026):

1. **The plaintext as coherent sentences** in the document's own language (French, Italian, Spanish, Latin, German,
   Dutch, Hungarian, English ...): word division, punctuation and resolved code groups, with every hole marked in
   place (`[...]`, `[?word]`, `[47]` for an unidentified code). A few holes are fine; holes in almost every sentence
   are not, and mean the transcription or the key needs another pass against the images.
2. **An English translation** of those sentences, with the same holes. Not needed if the plaintext is English.
3. The decryption itself, line by line against the transcription, so the reading can be checked. It is the unedited output of the key; anything the reading changes or supplies beyond it is marked in the reading (README Conventions, 16 Nov 2026).

A document counts as read when it builds coherent sentences and 75% of its words read as sense (the README read bar);
one that builds coherent sentences with 40% to 75% is marked "read in part", and one under 40% "decoded, not read". Holes are counted by words: `[...]` is one unread word, and a hole that
covers more carries its size, `[... 4]` for four unread words; where groups do not map to words the size is the least number of words the decode shows, said to be an estimate in the reading's notes, and a mark whose extent you cannot tell stays bare and is listed there as "extent unknown" (README Conventions, "Holes are counted by words"). In a code read with its surviving key, a group one digit away from the
value the sense wants counts as read when it sits inside a word whose other groups are read from that key, the corrected groups spell the
whole word, and the slip is seen on the image (a group that is a whole word does not qualify); mark it
in the reading (`cer{+tain}ly`) and list it with what the image shows (README Conventions, 14 Nov 2026). A document that decodes but does not yet build sentences can still be
sent, marked "decoded, not read": it is shown
for others to improve, and is not counted as read. Key sheets, code lists and worksheets are marked "not prose".
`python docs/_check_reading.py <folder>` measures the share of sentences without holes and shows the weak ones; please
run it before opening the pull request. Before merging, a reviewer reads the text as sentences against its translation
and records it on each document (`reading_review` in `profile.json`); the write-up checker refuses a reading without it.

**From a key to a reading: iterate (George Lasry, 24 Oct 2026).** A key can be mostly recovered while the text is not
yet read, which is a legitimate state to submit. Recording it that way is fine: say how the key was obtained, and mark
the documents "decoded, not read". To go further, take the decryption from a good starting key and let a language model
complete the missing nomenclator entries from context and split the decryption into readable text in the document's
language. Then look at where the result stops making sense: those places often reveal an error in the transcription or
in the key. Check them against the images, correct the labels or the key, decrypt again and repeat until the
sentences hold. Mark every value the model proposed from context alone as doubtful (`[?word]`) until it holds at every
occurrence or a contemporary text confirms it. Record each round, failures included, as a solution step.

**Doubtful signs are checked, not carried (20 Nov 2026).** Write down every sign you were unsure of while
transcribing. If a model made the first pass, ask it to list its doubts: in our first CTTS pilot (Bordeaux 1653) every
error left after correction was one the model had flagged and nobody had checked. Settle each doubt against the sign
enlarged with no overlay, against the decoded text, and against an independent transcription where one exists. List
them in the target's NOTES.md under `## Transcription doubts`
(`- <sign> (<where>) - read: <reading>; checked: image, decode[, transcription]; <evidence>`, or `- none: <why>`). A
doubt that stays unresolved keeps its mark (`?52'`, `[4]`). Editing boxes in a tool such as CTTS gives a usable file;
the checks are what make the transcription accurate (README Conventions).

## Held-out tests and the freeze registry

A held-out test means something only if its files were fixed before the measurement (`tools/holdout/README.md`). Issue
[#1023](https://github.com/dbourdeau/cyphersolver/issues/1023) is the project's freeze registry. A comment
carrying a manifest hash, posted and never edited before the result, shows from GitHub's own time that the files were
fixed before the result was public; with rebase merges, which rewrite every commit, it is the one route that survives a
merge for contributors. It cannot exclude a trial run before the freeze, and a local manifest is only a notice until its
files land in a pull request. The rule (decision by Daniel Bourdeau, 28 Nov 2026, written here 1 Dec 2026):

- **One freeze per comment, never edited.** Each result links its freeze by the comment's URL, so two freezes in one
  comment would share one link. `check.py --online` reads edits from GitHub's edit history: a comment edited at or after
  the result leaves the order unverified.
- **Posted before the run**, with the committed manifest path (`targets/<t>/verification/MANIFEST_vN.sha256`) and the
  manifest's full SHA-256. Before a target folder exists, name the path once the folder is in a pull request.
- **Say what will be run**: the exact command, and the hashes of the script and of the input. A manifest that replaces
  an earlier one keeps the superseded manifest and names it inside the new one.
- **Results go in the pull request, not in the registry**: the result, the manifest and every file it names are committed
  with the pull request that reports it, and the registry gets at most one line linking that pull request. That keeps
  the registry easy to scan.
- **Format.** A freeze made with `tools/holdout/freeze.py`, with its `PROTOCOL_vN.json` and the committed manifest
  path, is checked by `python tools/holdout/check.py --online`; pass the comment's URL to the measurement with
  `measure.py PROTOCOL_vN.json --issue-comment=<URL>`. Entries in another format (a manifest listing, `shasum`, a
  contributor's own kit) are welcome as notices: `check.py` can verify them once they come in the `tools/holdout` format.

## Searching an archive with your AI

Every catalogue entry started as a lead: a ciphered document in an archive that nobody seems to have read. The leads
here are found by AI agents that search a portal, open the page images and check each find against what is known. You
can run one. You do not need to know the archive or solve anything; the repository carries the context.

1. **Start a coding agent in a checkout of this repository**, one that can browse the web and read images.
2. **Give it the brief**: `Read research/SWEEP.md and follow it. Sweep: pick one from the coverage list.` (or name an
   archive, a portal or a series). [research/SWEEP.md](research/SWEEP.md) sends it to
   [research/COVERAGE.md](research/COVERAGE.md) (what is not searched yet), to [research/README.md](research/README.md)
   (every earlier sweep and its notes) and to [the sweep brief](research/archive_sweep_2026-10/BRIEF.md) (what counts,
   the row schema), so it continues the earlier searches and does not repeat them.
3. **Reserve the archive** it chose by opening the
   [Leads from an archive](https://github.com/dbourdeau/cyphersolver/issues/new?template=lead-sweep.yml) form with its name.
4. **Send the folder it wrote**, `research/sweep_<yyyy-mm-dd>_<archive>/` (`README.md`: what was searched, found,
   blocked and left; `candidates.json`: one row per lead, `[]` is a valid result), as a pull request with nothing else
   in it. The merge into `research/leads.json`, the coverage update and the promotion to `catalogue.json` are run after
   review; a lead enters the catalogue only when it meets the vetting bar (README Conventions).

What you add that the project's own agents lack: another network (see "Tried and blocked" in the coverage list), your
browser when a site asks whether you are human (the agent must not get round a bot check; you clear it), a reader's
login, and your agent's tokens: it is the agent that pages through a volume leaf by leaf, and a long volume takes many. An empty search is merged and credited like a
full one. To try a lead's decipherment yourself first, have the agent mark the row `"reserved": {"by": "<you>"}`: it is held for you for 30 days from the merge, at most 10 leads at a time ([research/SWEEP.md](research/SWEEP.md), "Reserving a lead"). To work on a catalogue entry you did not find, say so on the issue: it is marked as being worked on by you for 14 days, at most 3 at a time; this is a notice against double work and holds back nobody else's result ("Claiming a catalogue entry you did not find"). A lead keeps its finder's name, and the write-up of a cipher that came from it credits the finder with the
role `new cipher`. A find made by hand goes on the same form.

## Vetting leads into the catalogue

A lead enters `catalogue.json` only when its `vetting` block meets the vetting bar (README Conventions): ciphertext
seen, prior art searched, keys recorded, duplicates searched, verdict `open`. Several hundred leads in
`research/leads.json` have no verdict yet, most with a named blocker (`vetting_note`). Your agent can vet them:

1. **Give it the brief**: `Read research/VET.md and follow it. Leads: pick ten that are online.` (or give ids, or an
   area). [research/VET.md](research/VET.md) has it list the waiting leads with `python research/vet.py --list` and
   prefer those whose blocker you can lift: a subscription, a reader's login, a book, another network.
2. **Reserve the lead ids** on the [Leads from an archive](https://github.com/dbourdeau/cyphersolver/issues/new?template=lead-sweep.yml) form.
3. **Send the folder it wrote**, `research/vetting_<yyyy-mm-dd>_<handle>/` (`vetting.json`: `{"<lead id>": block}`;
   `README.md`), as a pull request, once `python research/vet.py --check <folder>/vetting.json` prints `result: pass`.
   The check holds it to the rules of the project's own passes: at least three searches run for each lead, nothing
   pasted across leads, and a reason on every verdict other than `open`.

**Promotion** is run by the project after review, never in the pull request: the blocks are applied to
`research/leads.json`, and `python docs/_check_catalogue.py --promote <id>` moves each lead vetted `open` into
`catalogue.json` under the same id. Leads vetted `read`, `partly_read`, `duplicate` or `not_cipher` are closed with
the reason. Do not edit `research/leads.json` or `catalogue.json` in a pull request.

All submissions, solutions included, go through the GitHub issue forms; emailed solutions are not accepted. Questions can go to <picture><source media="(prefers-color-scheme: dark)" srcset="docs/email-dark.png"><img src="docs/email.png" alt="email address (see image)" height="22"></picture>.

## Before you open a pull request

Every push to an open pull request sends the maintainers an email; a pull request updated a hundred times is a hundred
emails, and a pull request that keeps changing cannot be reviewed (issue #2495, 15 Dec 2026).

1. **Finish the work before you open the pull request.** Work on a branch in your fork and push to it as often as you
   like: that notifies nobody. Open the pull request only when the work is as far along as you can take it. For a
   reading, that is past the 75% read bar if you can (README, Conventions), with every gap you could not close listed in
   `## Remaining gaps` with its blocker. "Decoded, not read" is a fine state to submit when it is where you stopped,
   not a step on the way.
2. **Run the checks locally first** (`python docs/_check_reading.py <folder>`, `python docs/_check_profile.py
   <folder>`), so CI is not the loop that drives your fixes.
3. **Once it is open, push rarely.** Answer review comments in one batched push, not one push per fix. Do not open a
   follow-up pull request to fix your own open one.
4. **Do not merge `main` into your branch to keep it current.** Conflicts in generated files (`docs/*.html`,
   `_dates.json`) are resolved by the maintainers at merge time. Merge `main` only when a maintainer asks.
5. **Group related work.** Several documents from one target or series go in one pull request, not a series of
   near-identical ones.

A pull request that keeps receiving work-in-progress pushes may be closed with a note asking you to reopen it when it
is finished. Nothing is lost, and the credit stays yours.

## Pull requests

A pull request is welcome for any of the above. The layout is in [README.md](README.md) (Repository layout,
Conventions). In short:

- One folder per target under `targets/<folder>/`, with a `NOTES.md` (what the document is, the system, the key, the
  reading, what is open and why) and the files the work used: transcription, key, decipherment, scripts. List the
  transcription and decryption file of every document, and the key file, in `profile.json` `outcome.texts` /
  `outcome.key_file` (see `docs/_texts.py`); the site shows them in a "Full texts" section.
- Large images stay out of git; link them (Gallica, DECODE, the archive's viewer) or describe where they are.
- **Archives that do not allow bots.** A submission is not refused because the archive's site bars bots or AI agents
  (decided 27 December 2026). Restricted images still stay out of the repository.
- **Conditions of use of the images.** Read the conditions that came with the images before you give them to an AI
  assistant. Reproductions ordered from an archive or its photographer often carry conditions, and an image whose
  reuse terms you have not confirmed is linked, not committed. Say in the pull request what conditions came with the
  images and who agreed to them. Two cases reported to us (issue #754): the Archivio Apostolico Vaticano's reproduction
  office, asked on 17 Nov 2026 whether copies ordered from it could be analysed with an AI assistant, quoted § 6 of its
  order form, which forbids using the reproductions "per processi di elaborazione, analisi o archiviazione tramite
  sistemi di Intelligenza Artificiale", not only for training (this is the wording of its e-mail of 17 Nov 2026; the form
  itself has not been seen, and AAV images reached through DECODE come under DECODE's own terms, which have not been
  checked); and a Casanatense reproduction ordered from the library's photographer, "for private study only" and not to
  be republished, where whether AI reading is within that was not asked.
- Leave the generated files alone (`docs/*.html` built by `docs/_build_site.py`, `docs/search.json`,
  `docs/pages.json`, `docs/writeups.html`). They are rebuilt when the contribution is merged.
- Say in the description how you want to be credited (full name, initials or a handle, and a link if you like).
- **World War I messages (1914-1918).** Give the message's page on George Lasry's
  [WWI Cipher Repository](https://www.ww1ciphers.com/) if it has one. He is told by e-mail when a World
  War I result is sent and again when it is merged, so that he can update his site and credit you
  (`tools/ww1_notify.py`, hourly; the label `ww1ciphers` adds one it missed); please do not mention his GitHub account for it. Not on GitHub? Copy ww1.ciphers@gmail.com on your
  e-mail. His terms ask for written permission before any systematic automated retrieval of his pages: do not send an agent
  through them in bulk.

## Review and merging

Two maintainers review and merge: Daniel Bourdeau (`@dbourdeau`) and Brice Dudout (`@bdudout`). The rules are held by
the repository ([`.github/CODEOWNERS`](.github/CODEOWNERS) and the ruleset on `main`), not by memory.

- **A change to a result needs the other maintainer.** Readings, keys, transcriptions, catalogue entries, leads,
  credits, write-up pages, the checkers, the build scripts and the workflows are owned paths. A pull request that
  touches one merges only with the approval of a maintainer who is not its author: a maintainer's own goes through
  the other, a contributor's through either.
- **A design-only change needs no approval.** The stylesheets and page scripts listed at the end of `CODEOWNERS` have
  no owner, so a maintainer can merge their own change to them. A pull request that mixes design and results counts
  as a change to results.
- **A reading merges only with its sources and a `reading_review` graded A or B**, recorded by the reviewer, not by the
  author of the reading. Anything doubtful stays open with a comment saying what is missing; either maintainer can ask
  the other for a second look before a merge.
- **Check both jobs on the current PR revision before merging.** GitHub Actions reports `gate` from Check write-ups
  and `reading` from Reading check. Both workflows run on every pull request. A change outside the targets can pass
  the reading job with zero affected targets. When a job is missing, resolve the conflict or authorize the fork
  workflow as appropriate, then wait for both results.
- The proposed main-branch ruleset change in issue #719 would require both job names from GitHub Actions. Until
  maintainers approve and enable it, verify the two results during review.
- In a reading review, identify who read the text, any model assistance, and the reviewer's relationship to the
  original reading. Record an AI session acting for a maintainer as a model review. A reviewer's independence
  requires a separate reader and an account of what material that reader saw.
- Promotion of a lead to the catalogue stays a separate step after review, never part of a contributor's pull request.

The site rebuild pushes with its deploy key, outside these rules; it changes generated files only. The owner's
maintainer sessions also push to `main` directly for now, so the owner's own changes to results are bound by this
section as a convention rather than by the ruleset.

## Historical research and publication

[For historians](https://cyphersolver.com/historians.html) lists open questions and an email route.
Send a document reference, the question or correction, supporting sources with page or folio numbers
where possible, and your preferred credit. Independent scholars, students, archivists and groups are welcome.
Contact us privately before sharing unpublished material. Keep restricted images out of public issues.

A maintainer and the researcher agree on the scope, attribution, author order, venue, timeline and any
embargo on new work before drafting. Public evidence stays available. Compare earlier editions, cite the
archive and the decipherment, distinguish AI assistance from human checks and interpretation, and verify
reproduction permissions. Authors review the text and credits before submission. Independent publication
with appropriate citations is welcome.

Record substantive interpretation used on the site as an outcome credit with role
`historical research`, an agreed public name in `contributors.json`, a note and any public source.
Use `identification` for identifying a person or date and `pointer` for a source lead.
Credit does not by itself establish authorship or change the reading grade.

Maintain the invitations in `historian_projects.json`. Use a write-up slug with a full text, an existing
manuscript illustration, an archive URL and separate reading and research statuses. Update the status by
agreement as a study progresses. Add published work to `publications` with `title`, `authors`, `venue`,
`year` (text), `url` (prefer an HTTPS DOI link), `abstract` and `projects` (a list of featured slugs).
Run `python docs/_build_site.py` to refresh links and the publication list.

## How credit is recorded

Each target's `profile.json` carries `outcome.credits`: who contributed and in what role (solution, new cipher, new
cipher with solution, verification, key or decipherment used, prior solution, key corrected, transcription,
identification, pointer). The ids are in [contributors.json](contributors.json). `outcome.provenance` says whose result
it is: `project`, `contributed` or `mixed`. The write-up's credits line, the contributors page and the front page's
top contributors are all built from these fields. `docs/_check_profile.py` checks them. When a folder comes from
someone's lead (its documents are in the lead row, shelfmark and folios, and the lead is older than the folder), the
person writing the folder adds the finder's `new cipher` credit, and the maintainers check it at the merge; there is
no such credit when those documents were already in DECODE, the catalogue, a lead or a target, or deciphered in print
or on Cryptiana, before the lead (issue #969).

### Your page

Everyone credited has a page (`docs/people/<id>.html`, built by `docs/_people_pages.py`). You can choose what it shows, by an issue,
a pull request on `contributors.json` or email. All of it is optional:

- `highlights`: up to three targets to show first, each a folder name or `{"target": "folder", "why": "one sentence on why it
  matters"}` (240 characters at most). Without it the page shows your highest-scoring readings.
- `orcid`, `affiliation`, and `publications` (a list of `{"title", "url"}`).
- `bio`: one sentence of at most 200 characters.

Maintainers enter only what the person sent. `python tests/test_people.py` checks the fields.

Results contributed from outside are marked as such and are kept out of the figures for the study of how language
models perform against historical ciphers (`docs/_export_profiles.py` leaves out `contributed`, flags `mixed`).

## Tools

Use any tools you like, AI included. Say what you used, and check the reading against the images before sending it.
