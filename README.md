# cyphersolver

**How much of a historical cipher can an AI assistant and a human read, and how can someone else check their work?**

[Explore the collection](https://cyphersolver.com/) · [Full results](RESULTS.md) · [Open ciphers](https://cyphersolver.com/catalogue.html) · [Contribute](CONTRIBUTING.md)

In 1808, John Armstrong ended a private letter to James Madison with 49 groups of numbers.
A clue to their meaning survived in the State Department’s files. Someone had pencilled a
decipherment between the lines of an earlier dispatch. Combining those annotations with
other evidence reveals Armstrong’s recommendation. He wanted Russel to be consul.

That kind of archival find counts differently here from recovering a key from ciphertext alone.
This project is an informal benchmark of AI-assisted historical research. It records how each
reading was reached, which sources the model saw, and what remains uncertain.

<a id="at-a-glance"></a>

## Results

<!-- glance:start -->
**2,087** entries report a full or partial reading; in 58 more the key was obtained but the text does not read. The site has **1,923** [write-ups](https://cyphersolver.com/writeups.html) and **7,911** [open targets](https://cyphersolver.com/catalogue.html).

| Outcome | Entries | Complete | Partial | Key only |
|---|---:|---:|---:|---:|
| [Key recovered from ciphertext-only](RESULTS.md#key-recovered-from-ciphertext-only) | 695 | 281 | 393 | 21 |
| [Key recovered based on plaintext from external sources](RESULTS.md#key-recovered-based-on-plaintext-from-external-sources) | 100 | 42 | 56 | 2 |
| [Key recovered based on adjacent plaintext](RESULTS.md#key-recovered-based-on-adjacent-plaintext) | 387 | 148 | 225 | 14 |
| [Read after matching with key from external sources](RESULTS.md#read-after-matching-with-key-from-external-sources) | 205 | 89 | 109 | 7 |
| [Read with known key](RESULTS.md#read-with-known-key) | 312 | 143 | 157 | 12 |
| [Read from existing decipherment](RESULTS.md#read-from-existing-decipherment) | 446 | 370 | 74 | 2 |
| [Not solved](RESULTS.md#not-solved) | 92 | &mdash; | &mdash; | &mdash; |
| [Not applicable](RESULTS.md#not-applicable) | 35 | &mdash; | &mdash; | &mdash; |
| [In progress](RESULTS.md#in-progress) | 10 | &mdash; | &mdash; | &mdash; |
<!-- glance:end -->

One entry can cover several letters. **Complete** describes how much of the text was read.
The outcome tells you what evidence made the reading possible. An existing decipherment
can yield a complete reading without anyone recovering a new key.

- [Browse all results](RESULTS.md) or [download the underlying records](results.json).
- [Explore forty highlights](https://cyphersolver.com/highlights.html) or [compare results by difficulty](SOLVED_RANKING.md).
- [See what the AI contributed](SOLVED_CATALOGUE.md) and check the sources for each finding.

## Reproduce a reading

From the repository root, run the Armstrong decoder with Python 3. The files it needs are included.

```sh
cd targets/armstrong
python decode972.py ps
```

The output starts with `ru s el* ought* to be | the consul?`. Compare the tentative syllables
with the [group-by-group evidence](targets/armstrong/NOTES.md) and the proposed reading,
“Russel ought to be the consul”. Run `python decode972.py all` for the other passages.

For a different kind of check, see the [Richelieu letters of 1629](targets/richelieu/SOLUTION.md).
A reading recovered from ciphertext matched a decipherment printed in 1858.
The [reproduction guide](GUIDE.md#reproducing-the-two-flagship-results) lists the files and commands for both cases.

## Contribute

Check a reading against a manuscript, point out an earlier solution, or bring a cipher of your own.
The [contribution guide](CONTRIBUTING.md) explains what evidence to include and how
[contributors receive credit](https://cyphersolver.com/contributors.html).

- **Historians** can [help identify people and events](https://cyphersolver.com/historians.html).
- **Archive visitors** can [find requests by institution](https://cyphersolver.com/archives.html).
- **Researchers** can [choose an open target](CATALOGUE.md) or [review archive surveys](GUIDE.md#surveys).

## Repository layout

| Where | What to look for |
| --- | --- |
| [targets/](targets/) | Each case has working notes in `NOTES.md` and a `profile.json` recording the model, inputs and contributions. |
| [results.json](results.json) | Source for [RESULTS.md](RESULTS.md). Edit the JSON, then run `python docs/_results.py` and `python docs/_results.py --check`. |
| [catalogue.json](catalogue.json) | Open leads, their sources and priorities. |
| [research/](research/README.md) | Archive searches and studies spanning multiple cases. |
| [docs/](docs/) | Website source and [build instructions](GUIDE.md#the-website). |

See the [full repository guide](GUIDE.md#repository-layout) for shared tools, data formats and publication checks.

## About the project

Most cases were investigated with Claude (Opus 5, Opus 5.5 and Fable 5.1). Outside contributors
also used other models. These records form the basis of a paper on how language models
perform on historical ciphers.

The first cases came from [S. Tomokiyo](https://cryptiana.web.fc2.com/code/unsolved.htm),
[Klaus Schmeh](https://scienceblogs.de/klausis-krypto-kolumne/the-top-50-unsolved-encrypted-messages/)
and [Elonka Dunin](https://elonka.com/UnsolvedCodes.html). Since September 2026 most leads have
come from the project’s own searches of archives, catalogues and printed editions.

## Conventions

A document counts as read when at least 95% of its enciphered words make sense in context
and every gap has been investigated. The project counts only sure words,
marks gaps explicitly and distinguishes partial readings from complete ones.

<details>
<summary>Read the full rules for evidence, grading, open targets and verification</summary>

- **Scope** (owner's decision, 16 Nov 2026). The project's focus is classic-modern ciphers, about 1400 to 1950, but that range is
  not a limit. Coded writing of any date that is cipher-like or adjacent (invented sign alphabets, enigmatic or substitution
  writing, numeral tables, nomenclators, codes, secret scripts) is accepted as a target, with the same conventions: a profile, a
  matched control for a negative result, the read bar. Whether something is a cipher at all is recorded, not assumed: a text
  found to be no cipher is listed under "Read or resolved here, and removed" in `CATALOGUE.md`.
- **Priorities** (George Lasry's advice, 24 Sept 2026). Time goes first to original solutions, attempts to recover a key
  from the ciphertext alone with the strongest model available; second to solutions that match the ciphertext with a key
  or plaintext found elsewhere (a printed edition, a calendar, a key filed in another collection). Targets whose work
  would only be transcribing and applying a key already identified, or transcribing an existing decipherment, come last;
  they still get a DECODE correction when one is due. Open targets are in `catalogue.json`; harder problems outside the
  historical corpus are in `research/mtc3/`.
- Every claimed reading is graded: **H** read from a primary key source, **C** from a known-plaintext letter, **M** uncertain,
  **I** inferred from context or alphabetical position. The website decoders show the grade per group.
- A negative result is only reported alongside a matched control: a synthetic text of the same length, alphabet and cipher
  design that the same solver does recover.
- Before treating a catalogue item as unsolved, check the 19th-century printed editions (Avenel, Camden Society,
  Nuntiaturberichte) and the comment threads of the list posts. Six items so far were already solved in the open.
- **Open items, and closing issues** (8 Nov 2026). It is fine to leave an item open or untried. A target is finished,
  or an issue closed, with the open items recorded in the target's `NOTES.md` (`## Remaining gaps`, each with its
  blocker, and the `## Escalation` list) and in `profile.json`; nothing has to stay open on GitHub to carry them. An
  issue or pull request with no response from its author 4 days after our last comment is closed with a comment that
  lists what is open and says it can be reopened at any time. Until then, a submission whose author says they will
  refresh it is held, not written up, and falls under the same rule. A date already promised to a contributor is kept.
- **Reserving a lead** (14 Nov 2026). The finder of a lead may ask to try its decipherment first: the sweep row carries
  `"reserved": {"by": ...}`, the merge stamps `since` and `until` (30 days), and the field follows the lead into the
  catalogue, whose page shows it. At most 10 live reservations per contributor; vetting stays open to anyone; leads
  merged before 14 Nov 2026 are not reserved. The rule is in `research/SWEEP.md`, "Reserving a lead".
- **Claiming a catalogue entry** (14 Nov 2026). Someone who did not find an entry may announce work on it:
  `python docs/_check_catalogue.py --claim <id> "<name>"` marks it for 14 days (at most 3 live claims per person;
  renewed only by sending work). It is a notice against double work and holds back nobody else's result; a finder's
  reservation has priority. The rule is in `research/SWEEP.md`, "Claiming a catalogue entry you did not find".
- **Catalogue vetting bar** (28 Oct 2026). `catalogue.json` holds vetted leads and unsolved messages sourced from George Lasry’s
  WWI Cipher Repository. The imported WWI entries record the source list, check date and case URL. What sweeps find goes to
  `research/leads.json` and enters the catalogue only when its `vetting` block records all of these: (1) **seen**: the
  ciphertext was looked at on a scan, facsimile or printed transcription, with where, how much cipher, and that no
  decipherment is on or with it (an archive-only item may say "not online" if it carries `access: "archive"` and
  quotes the archive's description); (2) **prior art**, each searched and its result written: the DECODE record,
  Tomokiyo's cryptiana, Lasry's papers and GL.htm, ww1ciphers.com for any 1914-1919 message (added 11 Dec 2026), the printed calendar or edition (a calendar's "cipher
  undeciphered" usually means the editor deciphered it and printed the text), and the literature (HistoCrypt,
  Cryptologia, a scholar search); (3) **key check**: any key is recorded, in the volume (`vetting.key_in_volume`, "key in volume" pill) or held here, on DECODE or in print (`vetting.key_held`, "key held" pill), with whether it was tested. A key does not disqualify a lead (rule widened 3 Nov 2026, Daniel Bourdeau) as long as no decipherment or printed text is known; `key_lookup` closes only a text whose reading with that key is on record;
  (4) **duplicates**: `research/archive_sweep_2026-10/known.py` run on the shelfmark, DECODE ids, correspondents and
  date; (5) **verdict** `open`, with date and who checked. `python docs/_check_catalogue.py --lead <id>` says what a lead
  still lacks, `--promote <id>` moves a passing lead into the catalogue under the same id, `--close` records a lead
  found read, duplicated, readable with a held key or not a cipher, and the bare command must print `result: valid`.
  The bar answers what the 22 Sept 2026 sweep showed (CATALOGUE.md): of 63 entries scored from descriptions, 18 were
  already read in whole or part and 21 were key lookups. Entries below 861 predate the gate; entries 861–1422, all from
  the Oct 2026 sweeps and scored from descriptions, were moved back to leads the same day.
- **Extent: complete or partial.** A target's text is *complete* when (1) at least 95% of its cipher tokens give sense (`fraction_coherent`
  where set, else `fraction_read`, measured from a reading file, not estimated); (2) no gap is left untried; (3) every
  document in it is covered (judged per letter: a group with one letter left open is *partial*); and (4) what stays open
  is scattered code groups or names, or pieces blocked from outside (no key material, too short, illegible, needs the
  archive). Otherwise it is *partial*. (In `profile.json` the extent is `outcome.class`: read / read in part.) The state of the key is recorded separately (`outcome.key`: recovered / partial / none),
  and open nomenclator codes are counted apart (`outcome.codes_open`), because historians call a letter deciphered with
  scattered code gaps. There is no field standard to borrow: DECODE's status labels are assigned by each record's owner
  (Megyesi et al., HistoCrypt 2019), and computational work calls ~95–98% token accuracy "solved" without fixing a
  cut-off (Ravi & Knight 2011: Zodiac-408 at 97.8%). The bar, and the no-untried-gap condition, are this project's own.
- **Read in part, open avenues (9 Dec 2026, owner's decision).** A partial reading may be written up while some gaps
  are still workable when all of these hold: (1) at least 80% of its cipher words are read, measured by the strict
  count of the read bar (probable, corrected and supplied words, scattered codes and illegible spots are holes;
  `cipher_words` and `holes` on each counted entry of `outcome.texts`), never estimated; (2) with several documents
  the 80% is the overall figure over the counted ones and none of them is under 60%: a document under 60% is
  *decoded, not read*, left out, and the rest must still reach 80%; (3) the key has evidence from outside the text it
  reads (a held-out passage, a key table, a parallel clear text, a reply or copy, a key from DECODE, print or a
  sibling; `outcome.key_evidence`); (4) the reading check passes (coherent sentences, an English translation,
  `reading_review`); (5) every open gap is in `## Remaining gaps` with its blocker, where the blocker `workable`
  (could still be worked) is allowed only in this tier, `## Escalation` shows siblings, clear-pages, known-keys and
  print done (key-rebuild and retry may stay open), and the page has an **Open avenues** section with the next steps;
  (6) every other write-up rule applies (claims review, every ledger, the extent on the page, e.g. "read in part ·
  412 of 480 words"); (7) the target stays open: its NOTES status is `read in part, open avenues`, the audit lists it
  in section U instead of E, and closing a gap later means updating the page. The read bar stays at 95%; "read in
  part" with every gap blocked from outside is still published at any share; under 80% with workable gaps, a target
  stays in progress (or *decoded, not read*). `python docs/_check_writeup.py <slug>` checks (1), (2), (3), (5) and the
  section (`open_avenues_ok()`).
- **A reading must read (George Lasry, 22 Oct 2026).** Either extent needs more than a token score: every document
  counted as read builds into coherent sentences in its own language, with only scattered holes, and has an English
  translation. A token-run measure passes a decode made of short real words strung together, so the sentences are
  read as sentences by a reader, who records it on each document (`reading_review`: A coherent with scattered holes,
  B coherent but raw); `docs/_check_reading.py` scores the sentences (language-neutral, a sentence is clean with at most
  one hole in ten words) to point the reader at the weak ones, but the 22 Oct 2026 audit showed it cannot be the verdict.
  Each document also carries the read bar, measured: a document is *read* only when 95% of its words read as sense
  (`read_share` in its profile entry: 1 minus the share of marked holes, guessed `[?word]`s and supplied `[word]`s;
  `research/reading_audit/v10_relabel.py`). One that builds coherent sentences under 95% is *read in part* (24 Oct
  2026). A document that decodes but does not yet build sentences is published as *decoded, not read* and is not counted
  in the extent or the headline figure.
  The audit of every published reading against the read bar is in `research/reading_audit/`.
  **One-digit slips in a code (14 Nov 2026).** A code group that is one digit away from the value the sense wants
  counts as read when all three hold: (1) the key is the actual surviving key of the period, not one rebuilt here;
  (2) the correction changes a single digit; (3) the group is part of a word whose other groups are read from the
  key. The rule applies to every target read with its surviving period key. The slip must be seen on the image, so
  that it is the writer's or the clerk's slip and not a misreading here; a misreading here is simply corrected in the
  transcription and needs no rule. Where the digit cannot be told on the image between the key's own group and the
  slip, the word counts as read either way. The corrected groups must spell the whole word: jqa's 1585 gives
  al-an-der, without ex, and Alexander stays a hole. A group that stands for a whole word does not qualify (jqa's 669
  where the sense wants 569 *to*), and a group whose key value gives no sense and has no one-digit correction that
  does stays a hole. This does not change the read bar above: a letter or syllable supplied where the cipher has
  nothing (`actu[al]`) is a hole; a group that is there and one digit off is an emendation of what is written. The
  slip is marked in the reading (`cer{+tain}ly`) and listed on the page with what the image shows. First applied to
  `targets/jqa` (PR #596, Brice Dudout's check with the State Department code sheet). Pending the image check:
  three places in `targets/morris1813` (510 for 516 and 146 for 140 in No. 13, 593 for 598 in No. 24), counted as
  holes until they are looked at on the frames.
- **The read share counts cipher words only (16 Nov 2026, owner's decision).** In a letter that mixes clear text and
  cipher, `read_share` and the read bar are measured over the words written in cipher; the clear words around them
  are neither read nor unread and stay out of both numerator and denominator. A whole-letter figure with the clear text
  may be given beside it once, labelled, but it never decides the class. Set on issue #679 (Lindenow, 1675), where the
  four cipher blocks come to 64% by the strict count and the whole letter to about 96%. Readings measured over clear and
  cipher together keep their figures until they are recounted; the first recounts were made on 16 Nov 2026 (round 23).
  `research/reading_audit/v10_relabel.py` splits a reading only where its `outcome.texts` entry declares how the
  cipher or the clear words are marked (`cipher_markup` or `clear_markup`, `profile.schema.json`); without a
  declaration it measures the whole reading and reports it as "not split".
- **Only sure words count as read, and a very short text has a small floor (19 Nov 2026, owner's decision).** A word
  is read when the key gives it, or the plain text beside it does, with nothing supplied. A probable word (`{x}`), an
  inferred or supplied word, a grade-M word and an unvalued code are holes, and so is a letter supplied inside a word.
  The 95% bar applies to the cipher words of each document. **Floor for short texts:** a document of fewer than 40
  cipher words is "read" when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more
  (so a 9-code telegram can have 2 holes, a 30-word note 2, a 39-word note 2). The floor never applies to a text of 40
  words or more, and the page and profile state the number of holes and that the floor was used: in `outcome.texts[]`
  as `floor_used: true`, `cipher_words` and `holes` (the checker refuses a floor that does not hold). Set after Brice
  Dudout's recount of the 49 targets he contributed (#728), where 54 of 96 telegrams of 8 to 20 codes fell under the
  bar for one or two doubtful codes each. **Chinese telegraphic codes:** one code is one word, and so one character
  (the Wenmi tables count by character).
- **The decryption is the unedited output of the key (16 Nov 2026).** For every document read with a key, two files
  are kept apart. The *decryption* (`outcome.texts[].decryption`) is the key file applied to the transcription, sign
  by sign, with nothing edited: a word the key gets wrong stays wrong in it. The *reading* is that text made into
  sentences, and every letter or word in it that the key does not give for the signs as transcribed is marked in the
  file's own convention (`[x]` unless its header states another): a letter corrected, a letter or word supplied, a
  second value chosen for a sign, a code value taken from context. Marked letters are holes on the read bar above,
  as supplied letters already were. Spelling conventions (u/v, i/j, accents, word division, a stated modernisation)
  are stated once in the header and not marked word by word. A key value used by the reading must be in a key file
  named in `outcome.key_file`, not only in a script or in NOTES. A text that is a decipherment of the time, a clear
  copy, an edition or a contributor's reading kept as theirs is labelled as such in its header and is not listed as
  the decryption. `research/decrypt_audit/` holds the audit that led to this rule (unmarked changes in 35 of 54
  readings examined) and `python research/decrypt_audit/detail.py <folder>` shows where a reading departs from its
  key; `targets/memoire1560/mark_emendations.py` is a model for marking them. Readings made before this date and
  not yet examined may not meet it.
- **AI decipherment, human-checked on a sample of signs (19 Nov 2026, owner's decision).** A reading can carry this
  verification level when a person picked, blind, the shape they see for signs chosen by a rule written before the
  review sheet was built and dated before any answer (`outcome.sign_check`, `profile.schema.json`; the method page,
  section 08). A sheet meets the level only with **at least 2 controls with a known answer, all answered correctly**
  (an answer "none / other" on a control is a failure), and **at least 8 signs from each target counted at this level** once the answers a faulty
  thumbnail touched are removed. **The checker is named**, with whether they are inside or outside the project, and
  the record says what an AI model did (rule, thumbnails, sheet, scoring, remarks). **The label says nothing about the
  key**: it checks sign shapes, not the key, a code value or the reading, and it never changes the class or the state;
  the class still follows the read bar. **The read share may move (25 Nov 2026, owner's rule)** only where a blind
  human call on a glyph's shape removes a `[?]` mark, and then NOTES.md and the solution step give the read counts
  before and after. A sheet with fewer than 8 target signs gets no `sign_check` record: it goes to NOTES.md and a
  solution step only. It is not a `human_check`, which is a check of a passage against the image without AI help.
- **Holes are counted by words (14 Nov 2026).** The read share counts unread words, not hole marks. A bare mark,
  `[...]`, `[?]` or `{?}`, is one unread word. A hole that covers more carries its size: `[... 4]` is four unread
  words. Count the unread cipher groups or words under the mark, from the decode or the transcription; where groups do
  not map one to one to words (a syllabary, an unspaced decode), the size is the least number of words the decode
  shows, and it is an estimate. An estimate is said to be one in the reading's notes, and on the page wherever a sized
  mark changes a stated figure. Forms that already carry a count are read the same way (`[3 groups]`, `[... 3 words]`,
  `[2 unread]`, `[?2 groups, 5 letters]`); letters, signs and figures are not words, and `[..1]` or `[?100]` is one
  unread code. A mark whose extent the files do not show stays bare, counts as one word, and is listed as "extent
  unknown" in the reading's notes, and on the page where such a mark could change the class.
  `research/reading_audit/v2_score.holes` does the count for `v10_relabel.py`. Before this date a mark counted once
  however much it covered (ronquillo1676 R982: 0.954 by marks, 0.914 by words).
- **Doubtful signs are checked, not carried (20 Nov 2026).** Transcription accuracy comes from a good first reading
  plus checking every doubt. Whoever transcribes, a person or a model, lists each sign they were unsure of. Each one is
  then settled against (1) **the image**: the sign enlarged, with no box or colour overlay (overlays hide dots, primes
  and stained digits); (2) **the decoded text**: whether the reading makes sense in context; and (3) **an independent
  transcription** where one exists (a duplicate copy, a second transcriber, an edition). The doubts and their verdicts go
  in the target's NOTES.md under `## Transcription doubts`, one line each:
  `- <sign> (<where>) - read: <reading>; checked: image, decode[, transcription]; <evidence>`, or `- none: <why>`. A
  doubt none of the checks settles keeps its mark in the transcription (`?52'`) or the reading (`[4]`). Tools that edit
  boxes and types (CTTS, by hand or driven by a model through computer use) produce a usable transcription file; they
  do not make the reading better. The Bordeaux 1653 CTTS pilot (`research/ctts/`): the model's first pass, with its
  own notes applied, had 218 of 224 signs right. Correcting the boxes in CTTS changed no reading, and the last six
  fixes all came from checking doubts the first pass had itself flagged. `_check_writeup.py` requires the section on
  readings whose page is first built from 21 Nov 2026 and warns on older ones (audit section S).
- **Held-out tests are frozen and published before they are measured (27 Nov 2026).** A key is tested on a passage it
  was not built from only when the order "frozen, then measured" can be checked from the repository, not from the
  contributor's record alone. The protocol, key, transcription and held-out passage are frozen in
  `targets/<target>/verification/MANIFEST_vN.sha256`; the freeze reaches GitHub (a pushed commit that stays in
  `main`'s history, an RFC 3161 stamp of the manifest, or its hash in an issue comment) before
  `tools/holdout/measure.py` runs, which refuses otherwise; the result `RESULT_vN.json` records the manifest's hash and
  commit and the scripts' hashes, and is committed at once. A measured passage is burnt: a corrected key is tested on a
  new passage with a new manifest. `python tools/holdout/check.py` must print `result: valid`. The metric is fixed in the
  protocol; prefer the per-group metric where a reference exists. A pass shows that the key's assignment is far from
  random on that passage, not that every value or the transcription is right. Tests made before this date are not
  re-scored; their pages say that the order rests on the contributor's record. Scheme and code adapted from Brice
  Dudout's method kit (26 Nov 2026, MIT); steps in [`tools/holdout/README.md`](tools/holdout/README.md).
- **Outcome method.** Every target is classed by how its text was obtained, in George Lasry's categories (email of
  21 Sept 2026) plus one for complete existing decipherments: *key recovered from ciphertext-only*; *key recovered
  based on plaintext from external sources* (an edition, a calendar, a copy elsewhere); *key recovered based on adjacent
  plaintext* (a partial interlinear or marginal decipherment, clear passages, a deciphered copy in the same file);
  *read after matching with key from external sources* (an existing key not tied to the document, found here to fit);
  *read with known key* (a key already identified for the document or its correspondence); *read from existing
  decipherment*; *not solved* (attempted; neither key nor text obtained); *not applicable* (not a cipher, or not
  reachable). The first three are cryptanalysis done here. Method and extent are independent: a key can be recovered,
  matched or applied while the text still does not read (George Lasry, 24 Oct 2026: "it is possible to have a key
  mostly recovered but the text not read"). Such a target keeps class *not read* and the method that obtained the key;
  its Results row sits in that method's section with extent "none (key obtained, text not read)", and its badge reads
  e.g. "key recovered from ciphertext-only · text not read". *Not solved* is kept for targets where no key was obtained. The method is `outcome.method` in `profile.json`, with a sentence of evidence (`method_basis`) and what the work
  added (`contribution`: transcription, decipherment with an ambiguous key, key recovered, key extended or corrected,
  sender or date identified, catalogue correction). Definitions: `docs/_methods.py` and
  [the glossary](https://cyphersolver.com/glossary.html). The Results tables, the site badges, the
  write-up filters and the scoreboard follow the profile; `python docs/_check_writeup.py --audit` section G lists any
  disagreement. Whether and when an earlier solution was found is recorded apart (`prior_solution`): a target whose key
  was recovered here before an earlier solution came to light is an independent re-solution and is marked as such.
  A target read by more than one route is classed by its **primary achievement** (Lasry, 25 Sept 2026); when the
  achievements are of genuinely different types, the entry is **split** into parts (`outcome.parts`), each with its own
  method, extent and Results row, and `outcome.method` names the primary one.
- **Words.** "Read" and "solved" are not used alone as outcome words, because they mix method and extent. The pages
  say what happened (deciphered with a known key, key recovered from the clear passages, the contemporary
  decipherment transcribed). A catalogue's "undeciphered" (Tomokiyo) means no contemporary decipherment is known, not
  unsolved. `python docs/_check_terms.py <slug>` lints a page for these and for the style tells.
- **No permission for the photograph: make a drawing (30 Dec 2026, owner's decision).** Where a holder's terms do not allow its
  photograph to be reproduced and no permission has been given, the page shows a drawing instead of a photograph or a bare
  "No crop" note. The drawing is made from our own transcription, not traced or filtered from the photograph. It keeps the lines, the
  signs, raised letters and gaps of the transcription, marks what is lost or doubtful, and shows no sign the transcription does not have.
  It says "drawing, not a photograph" on its face or in the caption, and that the lettering is not the scribe's. Its `data-credit` reads
  `Drawn here from our transcription of <holder, shelfmark, page>, not a photograph`, and the page links the holder's own image. The script that
  draws it is kept in the target folder. A drawing is not evidence for a reading: signs are checked on the photograph. If permission
  comes later, the photograph replaces it. Only where a drawing cannot be made (no transcription, or signs that cannot be drawn faithfully)
  is the reason recorded in `docs/_explore_skip.json` under `"snip"`. Pages finished earlier are not redone at once. Model: `targets/bookoffermoy1457/draw.py`.
- Dates in notes are absolute. Sessions are dated so that "since" claims can be checked against the source lists' last-modified dates.

</details>

## Contact

All submissions, including solutions, need to go through the GitHub issue forms on this repository
([open an issue](https://github.com/dbourdeau/cyphersolver/issues/new/choose)). Emailed solutions are not accepted.

If you have questions, you can reach Daniel Bourdeau at <picture><source media="(prefers-color-scheme: dark)" srcset="docs/email-dark.png"><img src="docs/email.png" alt="email address (see image)" height="22"></picture>.
Corrections, prior solutions I have missed, archive copies, or pointers to key material go through the issue forms too.
Pull requests on this repository work as well.

## Licence

Text and notes CC BY 4.0; code MIT. Manuscript images come from many holders (among them the BnF, the British Library,
The National Archives, the Library of Congress, NARA, the Vatican and Venetian archives through DECODE, the Hessian and
Bavarian state archives, JACAR and the IACR) and remain subject to those institutions' terms. Every image on the site is credited under it to its specific
source (holder, shelfmark and folio, and the route: Gallica, DECODE record, IIIF, edition); crops of BnF cipher
photographs are used with attribution.
