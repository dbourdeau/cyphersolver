# Salvador Alvarado and Álvaro Obregón, May 1916: three telegrams in the Marte key (catalogue 5652, 5661, 5761)

Status: in progress (split from PR #1893 on 17 Dec 2026; read in part, 86 of 132 cipher words, 65.2%, 25 of the words estimated). Not written up: the escalation of 17 Dec 2026 (round 12) found workable gaps, so the target does not meet "read in part" with every gap blocked, and at 65% it is under the open-avenues tier (see Escalation).

The key, transcriptions, decryptions, readings and translations are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the three telegrams of that
pull request in the Marte key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte
from that head (`SHA256SUMS.txt`); only `replay_config.json` and `controls.json` are cut down to this key.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5652](reading_5652.md) | 5 May 1916 (receipt) | Salvador Alvarado → Álvaro Obregón | 17 | 7 | 58.8% | [English](translation_5652.md) |
| [5661](reading_5661.md) | 5 May 1916 | Salvador Alvarado → Álvaro Obregón | 96 (est.) | 37 | 61.5% | [English](translation_5661.md) |
| [5761](reading_5761.md) | 8 May 1916 | Álvaro Obregón → Salvador Alvarado | 19 | 2 | 89.5% | [English](translation_5761.md) |

## The documents

All three are in FAPECFT, Fondo Álvaro Obregón, and are linked from the University of New Mexico facsimiles.

- **5652**: inv. 75 f. 3, UNM item 501, PDF p. 3 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/501/download#page=3)). Alvarado relays to Obregón at Ciudad Juárez a report from Chiapas; 97 two-digit groups.
- **5661**: inv. 76 ff. 37–39, UNM item 502, PDF pp. 37–39 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/502/download#page=37)). Alvarado's service no. 5 from Mérida; 522 groups.
- **5761**: inv. 79 f. 52, UNM item 505, PDF p. 52 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download#page=52)). Obregón's reply, marked *Clave Marte* (catalogue entry 5761); four cipher passages between clear words, 117 groups.

## What the telegrams say

- **5652**: the commander at Tapachula reports that Félix Díaz arrived the day before at Ayutla, Guatemala, and that the military commander of Tapachula has left for Suchiate. The same report, from Colonel José A. González through General Castro, is 5783 (in `targets/castro1916/`, UTLH table), the parallel that supplied the crib.
- **5661**: from the governor and military commander of Chiapas, Alvarado reports that Estrada Cabrera has sent the so-called Villista general Carlos Pine[...] among the revolutionaries of Guatemala to urge an attack on Tapachula together with Guatemalan government forces, and that forces along the Suchiate have taken a hostile stance and killed several peaceful civilians near the river. The end (f. 39) is fragmentary. These are informants' claims; the reports have not been checked against other sources.
- **5761**: Obregón acknowledges Alvarado's cipher of the fifth on events on the Guatemalan border and asks that watch be redoubled in the whole region until he returns to the capital, where they can settle how Chiapas is to be reinforced.

## The key

Marte is arithmetic modulo 27 over `abcdefghijklmnñopqrstuvwxyz`: the letter index is (group − 10 − offset) mod 27, the
offsets 12, 0, 18, 20, 4 (M, A, R, T, E) repeating ([keys/marte.json](keys/marte.json)). akmathes found that ordinary
homophonic substitution failed, that the figures recur at period five, and that the first five groups of 5652
(`15 14 14 36 29`) give MARTE against *tengo*, the word the clear relay of the same report has at that point
(5783, "Hónrome participar a Vd. tengo conocimiento que ayer", sent in clear before its cipher). 5761 restarts the
keyword at M after each clear passage; 5661 starts at M and loses alignment on ff. 38–39, where `replay.py` applies
akmathes's candidate phase resets (`MARTE_RESETS`; the output without them is
[decryption_5661_continuous.txt](decryption_5661_continuous.txt)).

Method: key recovered based on plaintext from external sources (the crib *tengo* from the clear parallel 5783). The
keyword is the name the clear header of 5761 gives the key.

Tests recorded by akmathes ([controls.json](controls.json)): 5652 figures 6–97, after the five crib figures, 92/92
values, −6.300 log10 per five-gram (best of 1,000 shuffles −7.128); 5661 f. 37 with the same offsets, 183/183, −4.974
(best shuffle −7.082); 5761, all four passages, 117/117, −5.031 (best shuffle −6.973); none of 1,000 shuffles as high in
any of the three; planted passages recovered in full. No external timestamp exists for these runs.

## How to read the texts

`transcription_<id>.txt` keeps the rows and groups of the sheet (`?` a doubtful figure); `decryption_<id>.txt` is the
key's output for every group, unedited. In `reading_<id>.md`, ⟦ ⟧ encloses what was sent in cipher, square brackets mark
every letter or word that is not the key's output, and `[...]` a gap. Word division, case, accents and punctuation are
editorial. `translation_<id>.md` carries the same marks; `witnesses/<id>.md` the other transcriptions.

Counting: each word inside ⟦ ⟧ is one cipher word; a word touched by a bracket is a hole; clear words are not counted.
In 5661 the five `[...]` gaps stand for cipher stretches that do not decode to sense (ff. 38–39); akmathes estimated
them at 25 words from the divided text around them, all counted as holes (71 printed words + 25 = 96). That is an
estimate, so `fraction_read_method` is "estimated". `python3 targets/alvarado1916/counts.py` recounts.

## Transcription doubts

- 5652 penultimate `15` (f. 3, last row) - read: 15 provisionally; checked: image, decode, second transcription (akmathes); the second figure is uncertain; the parallel supports *Suchiate*.
- 5661 `??` (f. 38, last cipher row) - read: unread figure; checked: image, decode, second transcription (akmathes).
- 5661 `68` on f. 39 (outside the normal 10–36 range) - read: as written, wrapped by the modulo replay with no claim that the value is genuine; checked: image, decode (akmathes).
- 5661 phase changes on ff. 38–39 - read: provisional resets in `replay.py`; checked: decode; the later pass agrees with the transcription on 510 of 524 positions after alignment (akmathes).
- 5761 displaced `1-8` (f. 52, third passage) - read: one group 18; checked: image, decode, separate transcription (akmathes).

No person has compared the transcriptions with the scans; they were made with AI tools under akmathes's direction. The
scans were not reopened in this integration.

## Remaining gaps

- 5652: seven repaired words (*conocimi[e]nto*, *[Guatemala]*, *Com[a]n[d]ante*, *mi[l]itar*, *Tapac[h]ula*, *p[a]ra*, *Suchi[a]te*) - blocker: needs-physical-access; slip with no parallel in this copy: the received sheet gives another figure; the clear relay 5783 confirms the words but not the figures, and no second copy of 5652 is among the scans.
- 5652: the penultimate group `15` - blocker: illegible; uncertain second figure on the only copy.
- 5661: the surname *Pine[...]* (decoded `pineibo`) - blocker: needs-physical-access; slip or damaged figures with no parallel; the related 5651 names a Pinero in a different report and does not settle it. George Lasry reads *Pinei(r)o* with one corrected letter.
- 5661: 19 words of the merged reading (reading_5661_lasry.md, 30 Dec 2026) rest on repaired letters: George Lasry's corrections and restorations (*C[a]rlos*, *q[u]e*, *dí[a]s*, *act[it]ud*, *ho[s]til*, *don[d]e*, *asesi[na]ndo*, *[s]ido*, *[r]ecogidos*, *refer[i]das*, *a[l]arm[a]*, *gru[p]o*, *f[e]licista*), *desde hace* (his groups 14 and 34 where ours have 11 and 31), the doubled e of *guatemalte[e]co* and the place *Czaqerepeque* - blocker: workable; the phase changes are adopted (they were the open item until 30 Dec 2026); comparing the figures with the scan, and the El Colegio de México copy, would settle the slips.
- 5661: the unread `??` on f. 38 - blocker: illegible.
- 5761: *[a]contecimientos* (the first figure falls before the visible start) and *fo[r]ma* - blocker: needs-physical-access; slip with no parallel; no duplicate among the scans.

## Escalation

- [x] siblings - 5783 (Castro's relay of the same report, clear frame and UTLH cipher) supplied the crib and was compared word for word with 5652; 5651 (Castro to Obregón, 4 May) was compared for 5661's names; 5761 answers an Alvarado cipher "of the fifth" (5652 or 5661; the reply does not say which).
- [x] clear-pages - the clear frames of all three forms were read; no decipherment of the time is written on them.
- [x] known-keys - the key's name is on 5761 (*Clave Marte*) and the keyword reads all three telegrams; an ordinary homophonic fit had failed on them first (akmathes). The four-row tables of PRs #1857, #1861 and #1883 were not tried on these figures: the period-five recurrence does not fit a one-table substitution.
- [x] print - FRUS 1916 and the Cyphersolver submissions were searched by akmathes; the full Fabela and Narváez (2019) editions have not been seen.
- [x] key-rebuild - the whole key (keyword and alphabet) is known; only 5661's phase on ff. 38–39 is open, and it cannot be fixed without selecting on the target words (see gaps). Superseded on 17 Dec 2026: a group-by-group phase search gives sense in most of it (below).
- [x] retry - every group was replayed under the key, with and without the resets of 5661 (decryption_5661_continuous.txt).

Escalation re-run on 17 Dec 2026 (round 12 of the review), before a write-up. It turned up three workable avenues, so
the target stays in progress:

- [ ] key-rebuild (phase) - `phase_search.py` searches the keyword phase group by group (beam of 3,000, Spanish
  five-gram model `es-modern` without spaces, a penalty for each phase change; output in `phase_search_5661.txt`,
  the same at penalties 10 and 25 on the lines below). The resets of `replay.py` change phase only at the start of a
  row; the search finds the changes inside rows, where a group was dropped or doubled. With them, rows that the
  reading leaves as `[...]` give sense (proposed, not yet in the reading, which is akmathes's):
  - f. 38, rows 9–11: *y los cuales han [s]ido [r]ecogidos y trasladados por fuerzas refer[i]das al otro lado*
    (phase changes after *han* and after *traslada*; `s` missing, `lecogi` for *recogi*);
  - f. 39, rows 1–4: *por reciente organización gru[p]o villista o f[e]licista en …* and *… [que] situación difícil en
    la frontera* (phase changes at `68`, the second group of f. 39, and inside rows 3–4).
  Still without sense: f. 38 rows 2–3 after *guatemalte[c]o* (about 20 groups before *[Han] asumido*), f. 38 row 12
  (`34 22 35 10 ?? 14 13`) and f. 39 row 3, groups 8–11. The search scores the text it chooses, so each proposed phase
  change has to be checked against the figures on the scan before the reading is changed. Next step: adopt the phase
  changes in `replay.py` (`MARTE_RESETS` cannot express a change inside a row), redo `reading_5661.md`, the counts and
  the profile, with akmathes's agreement since the reading is his.
- [ ] siblings (second copy) - catalogue entry 5661 links an El Colegio de México copy of the same telegrams
  (<https://repositorio.colmex.mx/downloads/tq57nt46m?locale=es#page=37>, pp. 37–39). Not opened in this session (a
  16 MB PDF; the download was not authorised here). If it is a separate transmission, it settles whether the phase
  slips and the repaired letters are on the received sheet or in the transcription.
- [ ] siblings (Obregón's other draft) - the vetting of catalogue entry 5761 records a second signed draft of 8 May
  to Alvarado in Clave Marte about his cipher of the 5th, on f. 4 (opening `37 14 12 11 11 25`). It is in none of the
  readings here and has not been transcribed or tried under the key.

## Prior work

No reading of these telegrams was found in the GitHub submissions #1845, #1854, #1857, #1861, #1883 and #1902 (review of
#1893, 11 Dec 2026). Fabela and Narváez (2019) have not been checked, so `prior_solution.exists` is "unknown".

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital
surrogates under CC BY-NC-ND 4.0 ([UNM rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504)).
The scans are linked, not copied.

## Reproduce

```sh
python3 targets/alvarado1916/replay.py --check   # literals (with and without the 5661 resets) and validation.tsv
python3 docs/_replay.py alvarado1916 --check     # every difference between key output and reading is marked
python3 targets/alvarado1916/counts.py           # words and holes against profile.json
sha256sum -c targets/alvarado1916/SHA256SUMS.txt
```

## Credit and AI disclosure

Key recovery, transcriptions, decryptions, readings and translations: akmathes (Allen Matheson), PR #1893 and issue
#1885, 10–12 December 2026, made with Anthropic Claude and OpenAI ChatGPT/Codex under his direction. The split into this
folder and the reading review: an AI agent (Claude) for the maintainers, 17 December 2026. No person has checked the
readings against the images. Facsimiles: FAPECFT via the University of New Mexico.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- https://www.ww1ciphers.com/m/15279 (5 May 1916): https://www.ww1ciphers.com/m/15279 (Counts: ww1ciphers reads about 95 of 96 words; Cyphersolver 59 of 96)

## Verification of George Lasry's readings (30 December 2026)

5661 (ww1ciphers.com/m/15279; his reading completes the decryption of Allen Matheson). His 521 groups were aligned with transcription_5661.txt: 506 are the same, 15 differ or are open, and 2 of ours are not in his. The phase path that best fits his letters on our groups has five keyword-phase changes, each of one step, at the same places as our phase_search.py at penalty 25 (17 Dec 2026, phase_search_5661.txt, before his reading). With that path the key gives, on our groups, 19 words he reads that we had not (*tres*, *han*, *río*, *y los cuales han*, *y trasladados por fuerzas*, *al otro lado*, *Reina*, *villista o*, *en*, *situación*, and others), and *organización* from our own groups where his differ. 15 of his words rest on letters in ( ) or [ ] that the key does not give, and 5 on groups where his transcription differs from ours (*desde*, *hace*, *guatemalteco* with a doubled e on our groups, *Czaqerepeque*, and his *[su]pe* for our *sé*). Rows in lasry_verification.tsv; summary in lasry_verification.md.

Merged reading reading_5661_lasry.md (decryption_5661_phase.txt, translation_5661_lasry.md); the profile's 5661 text now points to it. 5661: 59 of 96 (with 25 estimated gap words) -> 79 of 98, measured, read in part. fraction_read 0.6515 (estimated) -> 0.791 (106 of 134, measured). Class unchanged (read in part). counts.py no longer adds estimated gap words. The method is unchanged: the phase changes are our own phase search's; his reading confirms them.
