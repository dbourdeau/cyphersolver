# Ferenc II Rákóczi to Miklós Bercsényi, Taksony, 25 April 1704: three cipher lines (catalogue 10708, Láng C.Rah.02)

Status: read in part (21 Dec 2026, review round 19): deciphered in part with Thaly's printed key T.Rak.100, about 10 of
15 words on the contributor's segmentation (round-18 estimate about 12 of 20); 78 of 84 sign slots unambiguous. Every
open slot waits on an image of the original (HL E. 1704/7). Written up later (page and claims review owed).

Hadtörténelmi Levéltár, Budapest, Kuruckori gyűjtemény, E. 1704/7: autograph letter of Rákóczi to Bercsényi, Taksony,
25 April 1704. Three lines of graphic signs (dots, loops, strokes) between the clear "kire nézve lefelé megyek," and
"töb hírem nincsen hanem maradok". Seen only as the plate in the Military History Archive's picture book A Hadtörténelmi Levéltár képeskönyve (MEK 04995, item 14; image 20; copyright: linked, never
copied). Láng lists it as undeciphered (megfejtetlen); the military-archive edition, item 14, skips the cipher.

This folder is not `targets/rakoczi1704/`, which holds another target (catalogue 44, the French letters to Rákóczi of
1706-07, DECODE R852/R912/R922, Bonac-Groffey key R639). The contributor's five files were sent there by PR #2919
because our round-18 comment named that folder by mistake; they were moved here unchanged in review round 19 (`git mv`),
with the two scripts renamed `replay_rakoczi1704b.py` and `permutation_control_rakoczi1704b.py` and the README's
folder references updated.

The same table fits the sign passages of János Pápai's letter to Rákóczi, Belgrade, 6 March 1710 (Andrew Sabo, issue #4216): [`targets/papai1710/`](../papai1710/), decoded in part, not read.

## Contributed

Vincent Johansson (OrjanLax345, with Gemini/Antigravity): issue #2793 (19 Dec 2026, the decipherment, the segmented
reading and gist, the permutation control) and PR #2919 (20 Dec 2026, the files, MIT licence grant in the PR, the issue
and the README):

- `transcription.tsv`: 84 slots (16 + 37 + 31), one sign label per slot, `certain` false on six.
- `trak100_table.tsv`: Thaly's 25-entry table (a-z without j/w, plus the sign for "franczia"), Archivum Rákóczianum
  I/4 (1875), melléklet, archive.org `szkesigrfber01bercuoft` leaf n0782 (public domain).
- `replay_rakoczi1704b.py`: the replay; `permutation_control_rakoczi1704b.py`: the control (seed 17040425).
- `README.md`: his summary, sources and hashes.

Taken from his issue text here: `reading_hu.md` (his segmented reading, section 3) and `translation_en.md` (his gist).
`decryption.txt` is the replay's output, rerun 21 Dec 2026.

## Key and method

T.Rak.100, Thaly's printed table for the Rákóczi-Bercsényi correspondence; Láng (p. 231) lists it for the exchange of
28 April 1704, and the catalogue vetting (13 Dec 2026) gives it with "applicability not tested". Applied here to a letter
it was not tied to: read after matching with a key from an external source. Simple substitution of graphic signs for
letters, Hungarian, no word division.

## Checked here

- Round 18 (issue #2793, AI agent): the MEK plate and Thaly's leaf fetched, both hashes as he gives them; the table
  viewed; line 3 checked sign by sign against the plate and agrees; lines 1-2 not checked.
- Round 19 (PR #2919, AI agent): the replay rerun: L1 `espata[?]nalehezha`, L2
  `[?]eil[o?]alkalmato[s?]sagle[o?]e[?]imunkamatelkez`, L3 `demazonhelisegmeginehetmelifold`; 84 slots, 78
  unambiguous, 17 of 25 signs active, round trip 78/78; transcription.tsv recounted: 84 rows, six with certain=false
  (L1.07, L2.01, L2.05, L2.15, L2.21, L2.23). The permutation control was read (stdlib, fixed seed, checks the corpus
  SHA-256) but not rerun: it needs the 1.8 MB archive.org djvu text of AR I/4, not in the repository. His figures:
  real LL -202.79 against a mean of -332.58 (sd 31.14, max -227.22) over 10,000 permutations, z = +4.17.
- Corroboration: Bercsényi's reply of 28 April (C.Ber.196, AR I/4 pp. 22-25) acknowledges the letter from Taksony,
  says the Prince went downstream ("alábbment"), and mentions the bridge work on the Danube and "mely földet".

## Prior art

Catalogue 10708 vetting (13 Dec 2026): DECODE, HCPortal, Cryptoole, Cryptiana, Lasry's list and the literature give
no reading; Láng lists it undeciphered; the edition skips it. No earlier reading known. No DECODE record exists.

## Remaining gaps

- L1.07, anomalous cursive sign in pata[?]nál - blocker: needs-physical-access; an image of HL E. 1704/7 (the plate in
  Láng's book is too small to settle it)
- L2.01, five-dot cluster at the start of line 2 - blocker: needs-physical-access; same image
- L2.05 and L2.21, three-mark signs read o? (o, v or s) - blocker: needs-physical-access; same image
- L2.15, a dot pair crossed by a line-1 descender, read s? in alkalmato[s?]ság - blocker: needs-physical-access; same
  image
- L2.23, bowl with a flat bar, d, n or c - blocker: needs-physical-access; same image
- "meginehet" (L3.15-L3.23), unambiguous signs whose sense is not understood (megin + ehet) - blocker: too-short; one
  occurrence, the context gives no test

## Escalation

- [x] siblings: Bercsényi's reply of 28 April 1704 (C.Ber.196) read for corroboration; it gives no clear copy of these
  lines.
- [ ] siblings: other Rákóczi letters of April 1704 in AR I/4 as cribs for the open words (not done).
- [x] clear-pages: the clear text around the lines (before and after) checked on the plate for the boundaries.
- [x] known-keys: T.Rak.100 (Thaly 1875) applied; no other key of the pair listed by Láng for April 1704.
- [x] print: the military-archive edition (item 14) skips the cipher; Láng lists it unresolved.
- [n/a] key-rebuild: the printed key covers every unambiguous sign.
- [x] retry: replay rerun on the slot transcription, 78/78 round trip.

## Transcription doubts

- L1.07 ANOM_L107 (in pata[?]nál) - read: hole; checked: image (contributor's plate crop), decode; a cursive sign like k/R, neither the hook k nor the // m of the table, nor the clear k of "megyek"
- L2.01 DOT5_AMB (start of line 2) - read: hole; checked: image (contributor), decode; five dots, three low and two high, no bar: o+s, s+o or v+s
- L2.05 DOT3_O (in [?]eil[o?]) - read: o?; checked: image (contributor), decode; low dash, high dot, low open circle: o, an incomplete v, or s with a speck
- L2.15 DOT2_S (in alkalmato[s?]ság) - read: s?; checked: image (contributor), decode, print (AR I/4 has alkalmatossag 42 times, alkalmatosag 0); a dot pair crossed by a line-1 descender
- L2.21 DOT3_O (in le[o?]e[?]i) - read: o?; checked: image (contributor), decode; three open circles, or the four-circle v if the lower arc belongs to this sign
- L2.23 SQ_D_OR_N (in le[o?]e[?]i) - read: hole; checked: image (contributor), decode; a bowl with a flat bar meeting the π: d, n or c
- L3.15-L3.23 meginehet - read: as written; checked: image (round 18, line 3 sign by sign), decode; every sign unambiguous, sense not understood

## Credits

Vincent Johansson (decipherment, transcription, reading, scripts; issue #2793, PR #2919). Lead: catalogue 10708,
vetted by Daniel Bourdeau with Codex (13 Dec 2026), from Láng 2015 C.Rah.02. Key: Kálmán Thaly (1875). DECODE: none
to send unless Daniel wants a new-record proposal; it would be a contributed transcription, held until Johansson agrees.

## Sources

- Plate: A Hadtörténelmi Levéltár képeskönyve (not Láng 2015, as the contributor's README says; corrected in the claims review of 21 Dec 2026), MEK 04995 item 14, https://mek.oszk.hu/04900/04995/html/images/20.jpg (address panel: images/21.jpg).
- Key: Thaly, Archivum Rákóczianum I/4 (1875), melléklet, https://archive.org/details/szkesigrfber01bercuoft (leaf
  n0782).
- Láng, Titkosírás a kora újkori Magyarországon (2015), C.Rah.02 p. 300, T.Rak.100 p. 231,
  https://real-d.mtak.hu/922/7/dc_758_13_doktori_mu.pdf
- Issue #2793, PR #2919 (github.com/dbourdeau/cyphersolver).
