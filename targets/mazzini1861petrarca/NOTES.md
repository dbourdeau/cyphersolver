# Nineteen Mazzini cipher letters, 1861-1864, key Petrarca, Triumphus Mortis I 166-172 (not in the catalogue)

Status: in progress (read in part). 89 of 121 cipher words read with nothing changed (74%); 4 more with one marked
letter; 28 holes. Four letters are under 60% and marked "decoded, not read": VMDCCXXIV, VMDCCXLI, VMDCCXLV, VMDCCCCXCVI. None of the letters is in
the catalogue. The key is in print (Sinagra, below); the edition prints the verse groups without a decipherment
(except autograph glosses for four groups of VMMDXCIII, counted here as read from that printed decipherment).

## What it is

Nineteen letters of Mazzini, 1861-1864, printed in Scritti editi ed inediti, Edizione Nazionale vols. LXXI-LXXIX, with
cipher groups in one verse key: twelve to Maurizio Quadrio (Milan, then Lugano), four to Sara Nathan (Florence, Lugano),
one each to Giuseppe Guerzoni (Milan) and Giovanni Grilenzoni (Lugano), one more to Quadrio's circle. The same letters
also use plain numbers for names (e.g. 192 [Milano], 140 [Commissione], 222 [in]) whose meanings the editors print in
brackets; that number code is a separate system and is not part of this entry.

What the cipher says, letter by letter, is in reading.md and translation.md; profile.json outcome.texts has a one-line
summary of each. The thread is Mazzini's plan of 1861-1864 for a rising in Venetia from the Alps: Venetia, Friuli, the
Tyrol and the Alpine passes and valleys (Feb 1861); bombs and "four" of something (Nov-Dec 1862); Varese, Pavia,
Brescia, Bagolino, Vestone, Vobarno, Locarno and the Verbano (1863-64); the European insurrection of Galicia, Serbia and
Hungary, an army of volunteers, the move on Rome and "the cry of Republic" (Nov 1863); a night attack and a rising "this
side of the Po" with fifty young men (Nov 1864). It ended with the arrests of the Friuli band in November 1864.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1864brusco, mazzini1858remorino): a Roman numeral picks a line of
a poem, each Arabic number a letter of that line (letters only, accents dropped); the line holds until the next Roman
numeral inside the same letter. ", etc." after a group is Mazzini's own abbreviation mark.

Key: Petrarca, Triumphus Mortis I 166-172 ("Pallida no, ma più che neve bianca ... Morte bella parea nel suo bel viso"),
seven lines, as printed by Filippo Sinagra, *I cifrari di Giuseppe Mazzini* (Fondazione Bergamo nella Storia), scheme b,
which he gives as Mazzini's scheme for the Nathan and Pilo correspondence (KEY_TEXTS.md). Line V there reads "Sendo lo
spirto dal suo fral diviso", not the printed Petrarch's "già da lei"; the cipher follows Sinagra (VMMCLXXVI g12 FIOR).

Two line IVs (reviewer's finding, 18 Dec 2026). Sinagra also prints scheme a's line IV, "Un soave dormir ne' suoi
begli occhi". Key A (scheme b with that line IV) reads five letters where scheme b's line IV gives nothing: VMCCCCVI
g04 CADOR[e] and g06 RIVA, VMDCCXLI g03 DUE, VMDCCCCIX g02 BAGOLINO, VMMCLVII g03 GAV[...] and g07 RE[G]GIO, VMMDXCIII
g04 BACAGLIONI. VMDCCXXIV keeps scheme b (MALEDITI, the pharmacist; scheme a gives MARIDATI). VMMCLII, VMDCCXLV and
VMMDLXXIII are undecided (VMMDLXXIII g01 gives UN under b and NE under a) and are given key T. The choice does not
follow the date: VMDCCXXIV (30 Oct 1862, b) and VMDCCXLI (Nov 1862, a) both go to Quadrio. The key column of
transcription.txt names the line IV of each letter.

| letter | key | read / words |
|---|---|---|
| VMCCCCVI | A | 9/13 + 1 marked |
| VMCCCCXXXIII | T | 5/7 |
| VMDCX | T | 3/5 + 1 marked |
| VMDCCXXIV | T | 5/9 |
| VMDCCXLI | A | 4/8 |
| VMDCCXLV | T | 0/2 |
| VMDCCLXXI | T | 6/9 |
| VMDCCLXXXVIII | T | 2/2 |
| VMDCCCXLV | T | 4/4 |
| VMDCCCCIX | A | 4/5 |
| VMDCCCCXXII | T | 5/5 |
| VMDCCCCXCVI | T | 3/6 |
| VMMCXXXIX | T | 3/3 |
| VMMCLII | T | 2/3 |
| VMMCLVII | A | 6/9 + 2 marked |
| VMMCLVIII | T | 3/4 |
| VMMCLXXVI | T | 12/12 |
| VMMDLXXIII | T | 6/7 |
| VMMDXCIII | A | 7/8 |


How the key was found: from print. The catalogue's vetting note (16 Dec 2026) cites Sinagra's seven Petrarch lines; the
Gemini agent applied them to the verse-cipher letters of vols. LXXI-LXXIX (17 Dec 2026). Claude checked every group on
the page images and decoded with its own decoder. An earlier draft of this entry said the key was found by testing
verse passages; that was wrong, and is corrected here.

control.py: 89 of 89 checkable words with the real key; 2000 shuffles of the letters inside each key line give at most 3
(mean 0.07).

## The four glossed groups of VMMDXCIII

VMMDXCIII g05-g08 (vapo., rav., most., nic) carry the editors' bracketed glosses [Vapori], [Ravenna], [Mosto],
[Nicotera], which they say come from the autograph (vol. LXXIX p. 213 n. 1). They are read from that printed
decipherment; the key gives the same letters and confirms it.

## Another letter in this key: VMMMCCXIII, decoded, not read (22 Dec 2026)

To Sara Nathan, Lugano, [London], 1 August [1866], vol. LXXXII p. 280 (Internet Archive scrittieditiedin82mazz, leaf n291);
"Inedita", autograph in the Museo del Risorgimento, Rome (fondo E. Nathan). It has two cipher groups, both on line II:

| group | clear text around it | key output |
|---|---|---|
| `II.18.19.20.14.15.7.` | "invece di M. la vecchia ... sarebbe meglio al caso" | belinz |
| `II.1.2.14.3.7.8.` | "dovrebbe tenersi in riserva, verso la ..." | chieza |

The outputs look like a shortened Bellinzona and a spelling of Chiesa, a guess. Two groups are too few to test: one had been
seen in a probe before the protocol was fixed, and the other is not a lexicon word as spelt. The letter is therefore not in
transcription.txt or in the counts above. Transcribed twice from the page image, the second time blind, with no
difference, by Anthropic Claude Opus 5.6, directed by Brice Dudout (bdudout).

## Transcription doubts

Printed type, page images of the Internet Archive copies (leaves listed per document in profile.json). The Gemini agent
transcribed all 121 groups; Claude checked them on line crops of the page images and corrected three (VMCCCCVI g12,
VMDCCCCXXII g05, VMDCCXXIV g07). Each hole below is a group whose print is clean but whose key output is not a word.

- vmccccvi.g03 `II.26.VII.3.20.8.26.` - read: fr[i]uli; checked: image, decode, transcription; key gives fruli; one letter supplied and marked.
- vmccccvi.g04 `IV.26.5.8.4.10, etc.` - read: cador.; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmccccvi.g06 `IV.10.12.6.5.` - read: riva; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmccccvi.g09 `6.2.5.19` - read: hole; checked: image, decode, transcription; key gives boes; see Remaining gaps.
- vmccccvi.g10 `II.18.3.IV.7.22.` - read: hole; checked: image, decode, transcription; key gives beeg; see Remaining gaps.
- vmccccvi.g12 `I.17.3.20.19.II.12.14.15., etc.` - read: hole; checked: image, decode, transcription; key gives elvetin; see Remaining gaps.
- vmccccxxxiii.g02 `3. 21. II. 10. 11.` - read: hole; checked: image, decode, transcription; key gives roen; see Remaining gaps.
- vmccccxxxiii.g04 `15. 6.VI. 1. 14` - read: hole; checked: image, decode, transcription; key gives cdei; see Remaining gaps.
- vmdcx.g01 `II.16.26.27.29.32.8.20.16` - read: uficial[i]; checked: image, decode, transcription; key gives uficialu; one letter supplied and marked.
- vmdcx.g05 `VI.23.2.3.1.6., etc.` - read: hole; checked: image, decode, transcription; key gives graee; see Remaining gaps.
- vmdccxxiv.g05 `VII.II.3.2.16.4.26.` - read: hole; checked: image, decode, transcription; key gives ehusf; see Remaining gaps.
- vmdccxxiv.g06 `I.26.27.I.2.15.5` - read: hole; checked: image, decode, transcription; key gives caaci; see Remaining gaps.
- vmdccxxiv.g07 `VII.103.16.12.6., etc.` - read: hole; checked: image, decode, transcription; key gives #nab; see Remaining gaps.
- vmdccxxiv.g08 `II.18.2.7.14.` - read: hole; checked: image, decode, transcription; key gives bhzi; see Remaining gaps.
- vmdccxli.g02 `I. 6. 17. 11. 9. 13. 12. 14` - read: hole; checked: image, decode, transcription; key gives deaoipu; see Remaining gaps.
- vmdccxli.g03 `IV. 8. 1. 7.` - read: due; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmdccxli.g05 `I. 6. III. 4. 1. 7. 8. 11. 14. 12. 13.` - read: hole; checked: image, decode, transcription; key gives deposceom; see Remaining gaps.
- vmdccxli.g06 `1.6. 7.` - read: hole; checked: image, decode, transcription; key gives ppo; see Remaining gaps.
- vmdccxli.g07 `III. 4. 5.` - read: hole; checked: image, decode, transcription; key gives ea; see Remaining gaps.
- vmdccxlv.g01 `II.26.8.18.III.3.I.15.5.2.VII.3.8.5.` - read: hole; checked: image, decode, transcription; key gives fabrciarle; see Remaining gaps.
- vmdccxlv.g02 `I. 3. 4. IV. 6. II. 16. 3.` - read: hole; checked: image, decode, transcription; key gives lluue; see Remaining gaps.
- vmdcclxxi.g02 `I.1.14.9-4` - read: hole; checked: image, decode, transcription; key gives puol; see Remaining gaps.
- vmdcclxxi.g05 `VI.5.2.23.I.-I.1.2.III.3.23.4.II.6.7.8.V.15,3.4.II.2.VII.6.22.5` - read: hole; checked: image, decode, transcription; key gives urgpartenzaandhbbe; see Remaining gaps.
- vmdcclxxi.g09 `VI.23.I.22.3.14., etc.` - read: hole; checked: image, decode, transcription; key gives gblu; see Remaining gaps.
- vmdccccix.g02 `IV.20.5.22.4.23.24.2.9,` - read: bagolino; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmdccccix.g04 `VII.1.2.6.26.II.14.7., etc.` - read: hole; checked: image, decode, transcription; key gives mobiiz; see Remaining gaps.
- vmdccccxcvi.g01 `I.12.13.14., etc.` - read: hole; checked: image, decode, transcription; key gives piu; see Remaining gaps.
- vmdccccxcvi.g05 `II.21.` - read: hole; checked: image, decode, transcription; key gives c; see Remaining gaps.
- vmdccccxcvi.g06 `I.18.19.8.15.II.12.13.` - read: hole; checked: image, decode, transcription; key gives nencto; see Remaining gaps.
- vmmclii.g01 `IV.22.I.5.10.2.12.7.VI.2.14.` - read: hole; checked: image, decode, transcription; key gives uimapari; see Remaining gaps.
- vmmclvii.g02 `II. 1. 3. 21. 22. 9., etc.` - read: hole; checked: image, decode, transcription; key gives cecov; see Remaining gaps.
- vmmclvii.g03 `IV. 22. 5. 6., etc.` - read: gav.; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmmclvii.g05 `9. 10. VII. 6. 10. 16., etc.` - read: ve[r]ban.; checked: image, decode, transcription; key gives veban; one letter supplied and marked.
- vmmclvii.g07 `VI. 2. 1. 22. IV. 22. 12. 4.` - read: re[g]gio; checked: image, decode, transcription; key gives rengio; one letter supplied and marked (IV.22 printed; IV.23 would give g: Reggio, where Zugni was).
- vmmclviii.g01 `VII. I. 26. 8., etc.,` - read: hole; checked: image, decode, transcription; key gives cn; see Remaining gaps.
- vmmdlxxiii.g02 `V. 4. 10. I. 12. II. 2. VII. 4., etc.` - read: hole; checked: image, decode, transcription; key gives dipht; see Remaining gaps.
- vmmdxciii.g03 `18.12.22.` - read: hole; checked: image, decode, transcription; key gives lab; see Remaining gaps.
- vmmdxciii.g04 `I.22.7.15.2.IV.22.23.24.25.2.12.` - read: bacaglioni; checked: image, decode, transcription; read with scheme a's line IV (scheme b gives none).
- vmdccccxxii.g05 `VII.1.2.25.5.16.I.6.9.10.5.` - read: movendomi; checked: image, decode, transcription; the page prints a Roman I before 6 (the Gemini transcription had a digit 1, giving movenmblae).

## Remaining gaps

Each hole, with the key's output (under the line IV its letter uses), and its blocker. Every hole was retried under
both line IVs and with every one-number change (position or line) scored against the Italian lexicon; only VMMCLVII
g07 (IV.22 for IV.23: REGGIO, marked in the reading) gave a word that fits the clear text. The print is clean at the
others, so a misprint or a slip by Mazzini can only be tested on the autograph (Museo Centrale del Risorgimento, Rome).

- vmccccvi.g09 `6.2.5.19` (key gives boes) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmccccvi.g10 `II.18.3.IV.7.22.` (key gives beeg) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmccccvi.g12 `I.17.3.20.19.II.12.14.15., etc.` (key gives elvetin) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmccccxxxiii.g02 `3. 21. II. 10. 11.` (key gives roen) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmccccxxxiii.g04 `15. 6.VI. 1. 14` (key gives cdei) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdcx.g05 `VI.23.2.3.1.6., etc.` (key gives graee) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxxiv.g05 `VII.II.3.2.16.4.26.` (key gives ehusf) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxxiv.g06 `I.26.27.I.2.15.5` (key gives caaci) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxxiv.g07 `VII.103.16.12.6., etc.` (key gives #nab) - blocker: illegible: the print splits the group over a line, VII. / 103 (or 193); either number is past the end of line VII
- vmdccxxiv.g08 `II.18.2.7.14.` (key gives bhzi) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxli.g02 `I. 6. 17. 11. 9. 13. 12. 14` (key gives deaoipu) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxli.g05 `I. 6. III. 4. 1. 7. 8. 11. 14. 12. 13.` (key gives deposceom) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxli.g06 `1.6. 7.` (key gives ppo) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxli.g07 `III. 4. 5.` (key gives ea) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxlv.g01 `II.26.8.18.III.3.I.15.5.2.VII.3.8.5.` (key gives fabrciarle) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccxlv.g02 `I. 3. 4. IV. 6. II. 16. 3.` (key gives lluue) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdcclxxi.g02 `I.1.14.9-4` (key gives puol) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdcclxxi.g05 `VI.5.2.23.I.-I.1.2.III.3.23.4.II.6.7.8.V.15,3.4.II.2.VII.6.22.5` (key gives urgpartenzaandhbbe) - blocker: needs-physical-access: one long group joined by dashes; it begins URG and contains PARTENZA, the rest gives no word; the autograph would show where the group really breaks
- vmdcclxxi.g09 `VI.23.I.22.3.14., etc.` (key gives gblu) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccccix.g04 `VII.1.2.6.26.II.14.7., etc.` (key gives mobiiz) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccccxcvi.g01 `I.12.13.14., etc.` (key gives piu) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccccxcvi.g05 `II.21.` (key gives c) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmdccccxcvi.g06 `I.18.19.8.15.II.12.13.` (key gives nencto) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmmclii.g01 `IV.22.I.5.10.2.12.7.VI.2.14.` (key gives uimapari) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmmclvii.g02 `II. 1. 3. 21. 22. 9., etc.` (key gives cecov) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmmclviii.g01 `VII. I. 26. 8., etc.,` (key gives cn) - blocker: needs-physical-access: printed VII. I. 26. 8.; read with a digit 1 for Roman I it would give MIL[ano], which the clear text names (192 [Milano]); not changed
- vmmdlxxiii.g02 `V. 4. 10. I. 12. II. 2. VII. 4., etc.` (key gives dipht) - blocker: needs-physical-access: clean print, no word under either line IV or any one-number change; the autograph would show a misprint or slip
- vmmdxciii.g03 `18.12.22.` (key gives lab) - blocker: needs-physical-access: 18.12.22 carries on line VII (LAB); after VAL a valley name is expected (Val Sabbia?); a slip is likely

## Escalation

- [x] siblings: the same key reads Mazzini's letters to Rosolino Pilo of Dec 1859 - Mar 1860 (vols. LXV, LXVII), whose meanings T. Palamenghi-Crispi printed in brackets; found after this reading, they confirm the key and are not part of this entry. A letter of 1863 on vol. LXXVI pp. 210-211 uses lines up to X and is another key: Inferno XX, the key of mazzini1864brusco (issue #3051).
- [x] clear-pages: the clear text around each group fits the decoded words (place names on the Alpine front, Milan contacts, the Lakes).
- [x] print: the key is printed by Sinagra; no decipherment of these nineteen letters was found in print. The Edizione Nazionale's notes give none except the four autograph glosses in VMMDXCIII (PRIOR_ART.md).
- [x] known-keys: both of Sinagra's Petrarch line IVs are applied (key A, key T); Dante (Inferno I, XX; Purgatorio XXIV), Byron, Foscolo, Manzoni, Berchet do not read these groups.
- [x] key-rebuild: not needed; the key is a complete printed text.
- [x] retry: every hole retried under both line IVs, with every one-number change of position or line scored against the Italian lexicon, and with a digit 1 read as Roman I and back; only VMMCLVII g07 (REGGIO) gave a fitting word, and it is marked, not changed.
- [ ] physical: the autographs not seen.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1861petrarca --check`.
- `python3 control.py`: 89/89 checkable words; 2000 line-wise shuffles max 3.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

Credit for the key: Filippo Sinagra is not yet in contributors.json, so profile.json has no credit entry for him;
he is named as the key's source in conditions.prior_solution, method_basis, KEY_TEXTS.md and PRIOR_ART.md. We leave it to
the maintainers to add him (kind "historical") and a "key or decipherment used" credit.


William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) applied Sinagra's printed key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images, decided each reading and wrote
this folder.
