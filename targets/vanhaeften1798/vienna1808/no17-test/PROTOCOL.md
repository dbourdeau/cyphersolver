# The No 17 test: the merged key on a letter it was not built from

Design only. Written on 26 Dec 2026, before any scan of inv. 250 No 17 was opened for this test, by Claude Code
(Claude Opus 5.5) for Team CIARA. No person has checked it.

## The question

Does the key fixed in this folder (`key-stage2.tsv`: table v4 with our stage-one values merged in) read No 17 of
4 March 1809, a letter that neither key was built from? And, apart from that, do the values that are ours alone fit
where they stand in it?

## What had been seen of No 17 before

- **Our survey of inv. 249-250, 24-25 Dec** (the survey table in `../NOTES.md`). Every scan of inv. 250 was loaded in
  the browser at reduced size and measured by script, to find the coded pages and count their groups. Headings and
  closings were looked at by eye. For No 17 this gave its place (cipher on 62R and 63L, the clerk's decipherment from
  63R on), its heading "Getrokken uit het Cyffer", the language of the decipherment (Dutch) and a machine count of its
  groups. No group of its cipher and no word of its decipherment was typed, lined up or recorded. Our survey notes hold
  nothing more about it, and none of its text is in the session that will do the test.
- **Nothing in the repository holds No 17's cipher or decipherment.** We checked this by file name only, so as not to
  read any of it.
- No 17 was chosen from the survey table alone: it is the shortest of the three letters of inv. 250 not yet typed, and
  its decipherment starts on a page of its own.

## The key

- `key-stage2.tsv`, built by `make_key.py` (the rules are in its docstring) from table v4 (`../../key.tsv`,
  B. Dudout, as it stands on main), our `../key-stage1.tsv` and the verdicts in `../vanhaeften-differences.tsv`.
- Every value carries its source. `v4`: table v4's value, which we did not find. `ours`: not in v4, or preferred to
  v4's value on our letters. `both`: the two keys give it independently, or v4 gives it for the same number under
  another mark. **A hit for a `v4` or `both` value is never counted as ours.**
- **No value is added, removed or changed once any scan of No 17 is opened.** Errors found afterwards go into a later
  key and are reported apart; the test is scored with this key only.
- This file, `make_key.py`, `key-stage2.tsv` and `score.py` are committed together before any scan of No 17 is
  opened. The commit's hash goes to the central session before the first scan is opened. If the central session
  wants an outside timestamp, it pushes that commit to the fork first, and the commit of step 3 before step 4.

## Steps, in this order

1. **The cipher (62R and 63L), typed from crops of the cipher only:** the right half of scan 62 and the left half of
   scan 63, enlarged. No crop, thumbnail or full view of 63R or of any later page. The conventions are those of the
   other letters: line labels; the marks o + # v : ~; doubtful readings noted in the header; a group whose digits or
   mark cannot be read is typed with "?" and gets no value. **If the cipher pages carry any deciphered word, between
   the lines or in the margin, the test stops here and that is reported:** it could not be blind.
2. **The typed cipher is committed and not changed afterwards.** A misreading found later is recorded in a last line,
   as in the other cipher files. The test is scored on the cipher as typed; a run on the corrected cipher may follow,
   labelled as such.
3. **The decoding:** the cipher decoded with `key-stage2.tsv`, committed.
4. **The decipherment (63R on), typed by a fresh subagent.** It is told where the decipherment starts and how to type
   it (heading and closing as `#` lines, spelling as written), and nothing else. It is not given the cipher, the key or
   the decoding, and it is told not to open anything in this folder. The session doing the test does not look at the
   decipherment pages until the subagent's transcription is committed.
5. **`score.py`, run once**, with nothing changed in it or in its inputs; `result.json` and `groups.tsv` committed.
6. **The write-up**, in `../NOTES.md`: the result as `score.py` gives it, split by source, so that v4's values and
   ours are never mixed; then each of our values that occurs, with its verdict; then anything found afterwards
   (misreadings, better values), marked as found after the scoring.

## Measures (`score.py`; every parameter is fixed there)

- **Chain.** The letters of decoded values found in the decipherment in order, against the same count with the values
  shuffled among the groups that have one. For the whole key, for each source alone, and for table v4 as published,
  with none of our values. Values of any length, and of three letters or more.
- **Fits between anchors.** For each source, how many of its groups have a value that occurs in the decipherment
  between anchors taken from the other two sources, against the same count with that source's values shuffled. And,
  at each place where our value replaced v4's, whether ours fits, v4's fits, both or neither.

**What counts.** The key reads No 17 if the whole key's chain is above every shuffle. Our values are borne out on
No 17 if their groups fit between anchors more often than in every shuffle. Where a source has too few groups for the
shuffles to tell anything, it is reported as untested, not as passed or failed. Each of our values that occurs is
listed with its verdict, whichever way it falls.

## What the test cannot show

- **Most of the merged key is v4's**, so a pass for the whole key is chiefly v4's.
- **Our values alone occur at only a few places in one letter**, so on its own the test can say little about them as
  a set.
- The transcriptions are single readings by a model, and nobody checks them. The decipherment's typist is the same
  model, working in a separate context.
- The order of the steps rests on local commits, and on push times if the central session pushes. No person watched.
