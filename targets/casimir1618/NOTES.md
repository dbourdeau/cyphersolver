# Ernst Casimir's cipher keys, KHA A23-311 (1590s-1627)

Status: read (17 Dec 2026, round 12 review: 47 of 47 cipher words measured by `docs/_replay.py` (46 exact, the doubled word sign *soldaten* marked), reading review grade A by the PR review of #2378, statistical validation pass; class set from the measured count). Before: read in part (13 Dec 2026, contributed: key recovered, issue #2213; 44 of 47 cipher words; 14 Dec 2026: the three doubtful words settled on the scan, 47 of 47, class left to the reviewer; 17 Dec 2026: the same key and reading had been reported earlier, independently, in issue #1927 by Prabal Gupta, 11 Dec 2026, credited as solution). Before: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked) (keys inventoried; the 1594 cipher letter attempted, open: its key is not in the folder)

## Source

Koninklijk Huisarchief, The Hague, A23-311, "Stukken met sleutels voor geheimschrift gebruikt in brieven met diverse
correspondenten", 1618-1627 and undated; 97 scans fetched through the Koninklijke Verzamelingen rendition API
(`scan_ids.json`; `img/` git-ignored). Cover: "Verschiede Cyffers door Graaf Ernst Casimir en Syne Hoogh. Officieren
en Ministers gebruickt, onder andere ook die van de Koning van Denemarken en den Prins van Orange". Found by the
Nationaal Archief sweep, KHA lead K2.

## What it holds

`inventory.md` (made by a subagent, 24 Oct 2026; several cursive readings marked "?"): about 26 distinct keys.
Despite the catalogue's 1618-1627, a large group is from the 1590s Frisian war (Eusum, Cnoop, Vernou, Cornput,
Verdugo). Dated keys 1618-27: Utrecht Dec 1618, Casembroot 1623, Justinus van Nassau 1624, Prince of Orange
(Frederik Hendrik) 1626, Obrist Limbach 1626, Graf Solms in Danish service 1627; a cover-name code (Maccabaeus = Ernst
Casimir, Numa = King of Denmark, Tullius = Althusius). Thirteen keys use numbers (ranges in `inventory.md`).

## The ciphertext (scan 027)

Willem Lodewijk of Nassau, stadholder of Friesland, Leeuwarden, 5 April 1594, to an unnamed officer: clear Dutch with
about a dozen cipher runs in Greek-like signs. It uses the word signs of the 028 key (circled sign = *staten*, barred
sign = *soldaat*), but the 028 alphabet applied straight does not give Dutch; the letter itself says the recipient
found "onse laetste cyffer seer duncker" and so they kept the old one. Next: a sign-level transcription and a
substitution solve against Dutch (`lang` nl model), or a search of the other alphabets in the folder (028, 003, 016,
029) for one that fits.

## Matches to open targets

No ciphertext on DECODE or in the catalogue names Ernst Casimir, Willem Lodewijk or Frederik Hendrik. Candidates to
test the numeric keys against: Riksarkivet R4284 (Camerarius 1628), R4306 (1632), R4333-R4337 (Rusdorff 1628).
Done 25 Oct 2026: the eight numeric keys (023, 046, 051, 057, 059, 068, 071, 084) were transcribed to `key_*.tsv` and
tested on R4284 and R4306 (`../riksarkivet1628/test_casimir_keys.log`: -4.6 to -8.6 per char, gibberish); Rusdorff
R4333-37 use numbers above 100, beyond every A23-311 letter key, so they are ruled out without a full transcription
(`../riksarkivet1628/NOTES.md`). None fits. These keys are not the key of the 1594 letter, which is in signs.

## Solve attempts (25 Oct 2026)

- `cipher_027.txt` / `signs_027.md`: the cipher runs transcribed by a subagent with ASCII labels (9 runs, 262 signs,
  33 distinct; S01/S21, S18/S23, S10/S11 and S30, S31, S33 doubtful). Labels instead of the shapes themselves, because
  long runs of Greek-like characters trip the output filter.
- `solve027.py`: the 028 alphabet applied through the legend's look-alikes scores -6.0 per char (gibberish), so the
  letter is not in that alphabet as transcribed. Annealing a substitution with at most two signs per letter: with
  `nl-modern` -2.71, with the new period model `nl-1600` -2.28 (`solve_nl1600.log`); restarts land on different keys
  with near-equal scores and no run reads as Dutch. Not solved.
- Likely obstacles: 262 signs is short for 33 signs; some signs may be nomenclator words (the 028 key has word signs);
  the transcription has doubtful pairs. Next: re-check the doubtful signs at full size, merge look-alike pairs, try the
  other alphabets in the folder (003, 016, 029) once their sign rows are labelled, and anchor the anneal on likely
  words from the clear context (e.g. *staten*, *soldaten*, *Verdugo*, *Groningen*, place names of the 1594 campaign).

## Recheck and anchored solve (25 Oct 2026)

- `recheck_027.md`, `cipher_027_v2.txt`: doubtful signs re-checked at full size by a subagent. S30 deleted (stroke
  overlap), S31 -> S32, S33 -> S10, S24 -> S05; S01/S21, S18/S23, S10/S11 kept apart; one doubled pair at a crop edge
  removed; 259 signs, 29 distinct. Word-sign candidates: S28 (double circle) and S32 (barred circle; the 028 key's
  *staten* / *soldaat* shapes), taken out of the letter stream.
- `solve027b.py` (`solve_anchor.log`): 777 placements of likely words (staten, soldaten, Groningen, Verdugo, Coevorden,
  Steenwijck, vyant, leger, geschut ...), each fixed and the rest annealed against nl-1600. Best -3.13 per char, no
  readable stretch around any placement.
- Unanchored, on v2: nl-1600 -2.29, fr-1600-letters -2.31, de-modern -2.77: no language gives readable text.
- Reading: the runs are not a plain letter substitution as transcribed. Candidates: more word signs than the two
  identified (the 028 key has twelve month signs and two word signs), nulls, or a homophonic table with more than two
  signs per letter. A key from the folder that fits would settle it; the other alphabets (003, 016, 029) still need
  labelling and testing.

## Other alphabets in the folder (25 Oct 2026)

A subagent compared sheets 003, 016 and 029 with the letter's signs (`alpha_003.tsv`, `alpha_016.tsv`,
`alpha_029.tsv`; 1600-px images, not full size). None gives a letter-to-sign alphabet for these signs:
- 003: a shifted letter/digit alphabet (a = 5 ... k = a ... z = p) and numbered code signs 1-80; no match.
- 016: a number-writing table (1 to 100000) in crosses, bars and barred circles; barred circles loosely like S32.
- 029: the closest in style. A block of about 64 signs with a rule that a dot marks a word end, but no plain letters
  written above them; several shapes resemble the letter's S01, S05, S07, S08, S20, S21, S22, S26, S27. The rest is
  a PRVDENTIA keyword table and a pigpen alphabet.
Nothing could be decoded, so `test_alpha.py` was not run. Next: the 029 block at full size (look for a plain row or
the paired sheet that gives its values), and any other folder sheet with a dot-word-end rule.

## Sheet 029 at full size and the 1590s alphabets (25 Oct 2026)

- 029 (`img/full029.jpg`): the top block is headed "ad finem dictionis nota cum puncto, ut a c v" and lists about 64
  signs with no plain letters over them; no sheet in the inventory gives its values.
- The 1590s alphabets with plain letters (012 rows 1-5, 017, 030 a-c, 031, 040 Drost of Emden and Verdugo) were mapped
  onto the letter's labels by a subagent (`alpha_*.tsv`, provisional, mostly low confidence). None carries the letter's
  frequent signs (S02, S03, S05, S07, S09, S23) as a set; the few matches clash with sign frequency.
- `test_alpha.py`: as matched -4.6 to -6.5 per char; matches kept fixed and the rest annealed -2.16 to -2.87, no better
  than a free solve, nothing readable.
- Conclusion for now: the letter's own key ("die olde" cipher) is not in A23-311. Status of scan 027: attempted, open;
  blocker: no key material. A clear copy or the key may survive in Willem Lodewijk's papers (KHA A22) or in the
  recipient's archive (Tresoar; archieven.nl hits 7-02 Willem Lodewijk).

## Search of Willem Lodewijk's papers (KHA A22) and Tresoar (25 Oct 2026)

KHA catalogue API searched (cipher words, 1594, places of the 1594 campaign, minuten, registers; `kha_a22_hits.json`).
Scanned A22 items of 1594: only A22-19-79, Willem Lodewijk to Maurits, 8 Dec 1594, on the countermarch (9 scans), not
this letter. Not scanned, and the places a key or clear copy would be:
- A22-278 "1594. Expedities": letter to the States General on taking Twente, and letters to officials in various places
  (outgoing drafts of 1594, the year of the cipher letter);
- A22-51 (with Jan VI of Nassau, 1583-1606), A22-191 and A22-195 (Erasmus Stüver, Everard van Reyd): catalogued under
  "geheimschrift".
Tresoar's "Stadhouderlijk archief 7-02 Willem Lodewijk" on archieven.nl describes the KHA holdings; no separate scanned
originals found. The recipient is unnamed, so his own archive cannot be searched.

Blocker for scan 027: needs-physical-access (KHA A22-278 and the geheimschrift files; KHA research request via
koninklijkeverzamelingen.nl "Onderzoek aanvragen").

## Key recovered (13 Dec 2026, contributed, issue #2213)

William L. L. Williams V, with Google Gemini, recovered the key from the ciphertext alone; replayed here on
`cipher_027_v2.txt` unchanged with Claude (`replay.py`, `key.json`, `decryption.txt`; reading and translation in
`reading.md`).

- System: one-for-one substitution, 20 letter signs (S01 d, S02 e, S03 n, S05 l, S06 s (z until 2 Jan 2027), S07 t, S09 i/j, S10 u/v,
  S12 b, S13 h, S14 p, S15 k, S16 o, S18 c, S19 g, S20 w, S21 a, S22 r, S23 s, S29 m); 7 nulls (S04, S08, S11, S17,
  S25, S26, S27; 37 tokens, 14.3%), mostly at word ends but not a strict word divider; the two word signs of sheet
  028 (S28 staten, S32 soldaat). The earlier anneals failed because they gave the nulls letter values.
- All 259 signs valued. 47 cipher words, 44 read as they decode (0.936, read in part); three need a transcription
  change, listed below. Every run joins the clear text on both sides (e.g. "[ock der heeren] Staten kriegsvolck
  voor maio nit [verdick is]").
- Contents: hold out until the end of June; wet weather keeps the field unusable; the States' troops not ready
  before May; the reinforcement asked for is put off. Run-up to the siege of Groningen, 1594.
- S14, S25 and S29 occur once each; their values are fixed by context only. S06, also met once, is a tall form of S23 (s).
- Not checked against the scan by a person (until the check of 14 Dec below). Prior solution: no published
  decipherment found (this file's escalation list, DECODE, HistoCrypt proceedings).

## Earlier independent report (issue #1927, 11 Dec 2026)

Prabal Gupta (prabal-rje) posted a key and a reading of all nine runs in issue #1927 on 11 Dec 2026, 21:10 UTC, about
49 hours (48 h 53 min) before issue #2213 (13 Dec, 22:03 UTC), from his own solver (withheld until his preprint; he states that the 19 letter signs and the
word dividers came from the cipher runs alone and only the two word signs from sheet 028). His key gives the same 19
letter values as `key.json` (a S21, b S12, c S18, d S01, e S02, g S19, h S13, i S09, k S15, l S05, m S29, n S03, o S16,
p S14, r S22, s S23, t S07, u/v S10, w S20), the same nulls (his six "word dividers" S04, S08, S11, S17, S26, S27, with
S25 taken as S17) and the same two word signs. He read the one-off S06 as s (*lesten*), which is adopted since 2 Jan 2027 (issue #6014); `key.json` had z (*lezten*);
he left run 6 `abvr` open, which the scan check settled as *deur*. Decided 17 Dec 2026 (maintainer): he is credited as
an independent earlier solution; his method is not verified here, so the method label stays that of the replay of
issue #2213. His four sign proposals:

- run 2 token 13 S21 -> S01 (*weders*): confirmed by the scan check of 14 Dec.
- run 3 group 2, two S16, not three (*voor*): confirmed by the scan check of 14 Dec.
- run 1 token 7 S06 -> S23 (*lesten* for *lezten*): adopted 2 Jan 2027 (issue #6014, Transcription doubts).
- run 2 token 29 S25 -> S17 (one null for another): not checked (Remaining gaps).

## Scan check of the three doubtful words (14 Dec 2026, contributed)

William L. L. Williams V, with Claude. One reader compared each doubtful sign of scan 027 (Koninklijke Verzamelingen
rendition 168640) with two example signs from the same page, A and B, without seeing which reading each would give,
and counted the signs of the run 3 group; three control signs (S21 in *haluen*, S01 in run 1, S02 in run 2) came out as
expected. The key of expected answers was written before the answers (`williams_blindcheck_20261214/`).

- Run 2: the sign matches S01, not S21: *weders*.
- Run 3: two S16, not three: *voor*.
- Run 6: the first sign matches S01, not S21, and the second S02, not S12: *deur* (door). The recheck of 25 Oct had
  changed that S02 to S12; the image does not support it. *aver* (two letters changed) is withdrawn.

`cipher_027_v3.txt` is `cipher_027_v2.txt` with these four corrections (258 signs); `replay.py` now reads it. All 47
cipher words read as the key gives them (47 of 47; was 44 of 47). The class is left to the reviewer: a second reader of
the reading is still wanted.

## Transcription doubts
- S01 / S21 (run 2, side by side) - read: two signs, d and a; checked: image (`crops/rc_*`), decode, transcription; S01 has a straight stem, S21 a stem bent into a flag; kept apart, every word with them reads (*den*, *weders*, *dat*, *deur*).
- S18 / S23 - read: two signs, c and s; checked: image, decode; one open bowl with a hook against two open bowls; kept apart, the words with them read (*vochtigen*, *kriegsvolck*, *versterckung*; *seer*, *deser*, *swaerlick*).
- S10 / S11 - read: two signs, u/v and a null; checked: image, decode; looped curl against a closed small 8; kept apart, the runs read with S11 left out.
- S24 -> S05, S33 -> S10 (moderate confidence), S31 -> S32 - read: S24 as S05 (l), S33 as S10 (u), S31 as S32 (soldaat); checked: image, decode; merged in `cipher_027_v2.txt` (`recheck_027.md`); the merged signs read in their words.
- S30 - read: not a sign (top stroke of the S21 before it), deleted; checked: image, decode; the run reads without it.
- Run 2 `weaers` (S20 S02 S21 S02 S22 S23) - read: S01 (14 Dec 2026, was S21); checked: image (blind human check against S01 and S21 specimens from the same page), decode: *weders*.
- Run 3 `uooor` (S10 S16 S16 S16 S22) - read: two S16 (14 Dec 2026, was three; a crop duplicate); checked: image (blind count), decode: *voor*.
- S06 (run 1, token 7) - read: s (*lesten*), a tall form of S23; z (*lezten*) until 2 Jan 2027; checked: image, decode; image: David Scheers, a person, asked in issue #4443 to look at it, answered in #6014 (s, beside the s of *deser*, run 4; he knew the two candidates); the review of 2 Jan 2027, an AI agent, not blind, on the published crop of runs 1 to 3: the same long curve open to the right with a small 3 at its head as the S23 of *weders*, *so*, *salt* and *kriegsvolck*, only with a straighter tail; decode: the writer has s everywhere else for z (*seer, so, sal, solden*). prabal-rje proposed it first (issue #1927, 11 Dec 2026). The round 12 look of 17 Dec 2026 had left it open. The label S06 is kept in the transcription; only its value changed. Place on scan 027: third line of the letter's text (*gern dat ghij biss ...*), the seventh cipher sign after *biss*.
- S25 (run 2, token 29) - read: S25, a null; checked: image (round 12 review, 17 Dec 2026, AI agent, not blind: the sign after *dat* is a wavy omega with a hooked tail, as `signs_027.md` describes S25, not the looped e of S17), decode; prabal-rje (issue #1927) reads it as S17, also a null. No effect on the reading.
- Run 6 positions 23-24 (`abur`) - read: S01 S02 (14 Dec 2026, was S21 S12; the recheck's S02 -> S12 reverted); checked: image (blind human check against S01/S21 and S02/S12 specimens), decode: *deur* (door, through), replacing the conjecture *aver*.

## Remaining gaps
No cipher word is unread after the scan check of 14 Dec 2026 (47 of 47; the three doubtful words were settled on the image, see Transcription doubts). The reading review of PR #2378 (grade A, an AI agent, not a person) is the second reader; a person has not reviewed it.

- run 2 token 29 S25 (a null; S17 in prabal-rje's report, also a null) - blocker: workable; looked at on scan 027 on 17 Dec 2026 (round 12 review, not blind): it has the S25 shape. No effect on the reading. (S06 was settled as s on 2 Jan 2027.)
- the recipient and a clear copy - blocker: no-key-material; the key or a clear copy may be in KHA A22-278 (1594 outgoing letters) or the A22 geheimschrift files (A22-51, -191, -195), none scanned (needs-physical-access), or in Tresoar 323 inv. 5592.52 (catalogue 2713, not digitised).

## Escalation
- [x] siblings: every sheet of A23-311 inventoried (`inventory.md`); the 028 key shares the word signs; KHA A22 searched through the catalogue API (`kha_a22_hits.json`): the only scanned 1594 item, A22-19-79, is another letter.
- [x] clear-pages: no clear copy or interlinear decipherment on scan 027 or elsewhere in the folder.
- [x] known-keys: 028 applied straight (-6.0 per char); 003, 016, 029 compared; 012, 017, 030, 031, 040 mapped and tested (-4.6 to -6.5 as matched); the eight numeric keys are for other letters.
- [x] print: no reading of this letter is known; not on DECODE, not in the catalogue before this folder.
- [x] key-rebuild: free anneals (nl-1600 -2.29, fr-1600-letters -2.31, de-modern -2.77) and 777 crib placements (best -3.13): nothing readable.
- [x] retry: with the recovered key every run reread; the three doubtful words retried on the scan (14 Dec 2026), S06 and S25 looked at on the scan (17 Dec 2026).

## Validation (2 Jan 2027, with S06 = s)
Run again after the change of S06: reading -2.075 per letter, random keys -5.956 (z 6.3), key annealed onto shuffled ciphertext best -3.319 (z 17.3), annealer power -3.226. Verdict: pass. The run of 17 December 2026 had z there:

`docs/_validate.py` on `validation.tsv` (the key applied to `cipher_027_v3.txt`; clear text and gaps left unread), model nl-1600: 258 tokens, 29 types; reading -2.156 per letter, random keys -6.159 (z 6.3), key annealed onto shuffled ciphertext best -3.291 (z 14.7), annealer power -2.66. Verdict: pass. A 47-word text, so the test is weak in absolute terms; the clear text around every run is the stronger check.
