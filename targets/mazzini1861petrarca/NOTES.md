# Nineteen Mazzini cipher letters, 1861-1864, key Petrarca, Triumphus Mortis I 166-172 (not in the catalogue)

Status: read in part (VMDCCXLI and VMDCCXLV: decoded, not read). 83 of 121 cipher words read with nothing changed (69%); 3 more read with one marked letter; 35
holes. None of the letters is in the catalogue. The key is in print (Sinagra, below); the edition prints the verse groups
without a decipherment (except autograph glosses for four groups of VMMDXCIII; PRIOR_ART.md).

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

How the key was found: from print. The catalogue's vetting note (16 Dec 2026) cites Sinagra's seven Petrarch lines; the
Gemini agent applied them to the verse-cipher letters of vols. LXXI-LXXIX (17 Dec 2026). Claude checked every group on
the page images and decoded with its own decoder. An earlier draft of this entry said the key was found by testing
verse passages; that was wrong, and is corrected here.

control.py: 83 of 83 checkable words with the real key; 2000 shuffles of the letters inside each key line give at most 3
(mean 0.07).

## Transcription doubts

Printed type, page images of the Internet Archive copies (leaves listed per document in profile.json). The Gemini agent
transcribed all 121 groups; Claude checked them on line crops of the page images and corrected three (VMCCCCVI g12,
VMDCCCCXXII g05, VMDCCXXIV g07). Each hole below is a group whose print is clean but whose key output is not a word.

- vmccccvi.g03 `II.26.VII.3.20.8.26.` - read: fr[i]uli; checked: image, decode, transcription; key gives fruli; one letter supplied and marked.
- vmccccvi.g04 `IV.26.5.8.4.10, etc.` - read: hole; checked: image, decode, transcription; key gives eidsl. No line of the key gives a word; not changed.
- vmccccvi.g06 `IV.10.12.6.5.` - read: hole; checked: image, decode, transcription; key gives leui. No line of the key gives a word; not changed.
- vmccccvi.g09 `6.2.5.19` - read: hole; checked: image, decode, transcription; key gives boes. No line of the key gives a word; not changed.
- vmccccvi.g10 `II.18.3.IV.7.22.` - read: hole; checked: image, decode, transcription; key gives benu. No line of the key gives a word; not changed.
- vmccccvi.g12 `I.17.3.20.19.II.12.14.15., etc.` - read: hole; checked: image, decode, transcription; key gives elvetin. the page prints Roman II before 12 (the Gemini transcription had 11); under line II the key gives elvetin, no word
- vmccccxxxiii.g02 `3. 21. II. 10. 11.` - read: hole; checked: image, decode, transcription; key gives roen. No line of the key gives a word; not changed.
- vmccccxxxiii.g04 `15. 6.VI. 1. 14` - read: hole; checked: image, decode, transcription; key gives cdei. No line of the key gives a word; not changed.
- vmdcx.g01 `II.16.26.27.29.32.8.20.16` - read: uficial[i]; checked: image, decode, transcription; key gives uficialu; one letter supplied and marked.
- vmdcx.g05 `VI.23.2.3.1.6., etc.` - read: hole; checked: image, decode, transcription; key gives graee. No line of the key gives a word; not changed.
- vmdccxxiv.g05 `VII.II.3.2.16.4.26.` - read: hole; checked: image, decode, transcription; key gives ehusf. No line of the key gives a word; not changed.
- vmdccxxiv.g06 `I.26.27.I.2.15.5` - read: hole; checked: image, decode, transcription; key gives caaci. No line of the key gives a word; not changed.
- vmdccxxiv.g07 `VII.103.16.12.6., etc.` - read: hole; checked: image, decode, transcription; key gives #nab. printed VII. / 103.16.12.6. across a line break (the first number may be 193); either is past the end of line VII
- vmdccxxiv.g08 `II.18.2.7.14.` - read: hole; checked: image, decode, transcription; key gives bhzi. No line of the key gives a word; not changed.
- vmdccxli.g02 `I. 6. 17. 11. 9. 13. 12. 14` - read: hole; checked: image, decode, transcription; key gives deaoipu. No line of the key gives a word; not changed.
- vmdccxli.g03 `IV. 8. 1. 7.` - read: hole; checked: image, decode, transcription; key gives dqn. No line of the key gives a word; not changed.
- vmdccxli.g05 `I. 6. III. 4. 1. 7. 8. 11. 14. 12. 13.` - read: hole; checked: image, decode, transcription; key gives deposceom. No line of the key gives a word; not changed.
- vmdccxli.g06 `1.6. 7.` - read: hole; checked: image, decode, transcription; key gives ppo. No line of the key gives a word; not changed.
- vmdccxli.g07 `III. 4. 5.` - read: hole; checked: image, decode, transcription; key gives ea. No line of the key gives a word; not changed.
- vmdccxlv.g01 `II.26.8.18.III.3.I.15.5.2.VII.3.8.5.` - read: hole; checked: image, decode, transcription; key gives fabrciarle. gives fabrciarle; FABBRICARLE would need two changes; not read
- vmdccxlv.g02 `I. 3. 4. IV. 6. II. 16. 3.` - read: hole; checked: image, decode, transcription; key gives lluue. No line of the key gives a word; not changed.
- vmdcclxxi.g02 `I.1.14.9-4` - read: hole; checked: image, decode, transcription; key gives puol. printed I.1.14.9-4 before I.8 14.3.4.2. (NULLA); gives puol, perhaps "può" + a stray 4; not read
- vmdcclxxi.g05 `VI.5.2.23.I.-I.1.2.III.3.23.4.II.6.7.8.V.15,3.4.II.2.VII.6.22.5` - read: hole; checked: image, decode, transcription; key gives urgpartenzaindhbbe. one long group joined by dashes; it begins URG- and contains PARTENZA, but the rest gives no words; kept as one hole
- vmdcclxxi.g09 `VI.23.I.22.3.14., etc.` - read: hole; checked: image, decode, transcription; key gives gblu. No line of the key gives a word; not changed.
- vmdccccix.g02 `IV.20.5.22.4.23.24.2.9,` - read: hole; checked: image, decode, transcription; key gives eiusoiuo. No line of the key gives a word; not changed.
- vmdccccix.g04 `VII.1.2.6.26.II.14.7., etc.` - read: hole; checked: image, decode, transcription; key gives mobiiz. No line of the key gives a word; not changed.
- vmdccccxcvi.g01 `I.12.13.14., etc.` - read: hole; checked: image, decode, transcription; key gives piu. No line of the key gives a word; not changed.
- vmdccccxcvi.g05 `II.21.` - read: hole; checked: image, decode, transcription; key gives c. No line of the key gives a word; not changed.
- vmdccccxcvi.g06 `I.18.19.8.15.II.12.13.` - read: hole; checked: image, decode, transcription; key gives nencto. No line of the key gives a word; not changed.
- vmmclii.g01 `IV.22.I.5.10.2.12.7.VI.2.14.` - read: hole; checked: image, decode, transcription; key gives uimapari. No line of the key gives a word; not changed.
- vmmclvii.g02 `II. 1. 3. 21. 22. 9., etc.` - read: hole; checked: image, decode, transcription; key gives cecov. No line of the key gives a word; not changed.
- vmmclvii.g03 `IV. 22. 5. 6., etc.` - read: hole; checked: image, decode, transcription; key gives uiu. No line of the key gives a word; not changed.
- vmmclvii.g05 `9. 10. VII. 6. 10. 16., etc.` - read: ve[r]ban.; checked: image, decode, transcription; key gives veban; one letter supplied and marked.
- vmmclvii.g07 `VI. 2. 1. 22. IV. 22. 12. 4.` - read: hole; checked: image, decode, transcription; key gives renues. No line of the key gives a word; not changed.
- vmmclviii.g01 `VII. I. 26. 8., etc.,` - read: hole; checked: image, decode, transcription; key gives cn. printed VII. I. 26. 8.; as a digit 1 the word would be MIL[ano], which the clear text then names (192 [Milano]); not changed
- vmmdlxxiii.g02 `V. 4. 10. I. 12. II. 2. VII. 4., etc.` - read: hole; checked: image, decode, transcription; key gives dipht. gives dipht between UN and AL DI QUA DEL PO; DISTR[etto] would need three changes; not read
- vmmdxciii.g03 `18.12.22.` - read: hole; checked: image, decode, transcription; key gives lab. gives lab after VAL; perhaps Val [Sabbia] with numbers slipped; not read
- vmmdxciii.g04 `I.22.7.15.2.IV.22.23.24.25.2.12.` - read: hole; checked: image, decode, transcription; key gives bacauoibue. No line of the key gives a word; not changed.
- vmdccccxxii.g05 `VII.1.2.25.5.16.I.6.9.10.5.` - read: movendomi; checked: image, decode, transcription; the page prints a Roman I before 6 (the Gemini transcription had a digit 1, giving movenmblae).

## Remaining gaps

- The 35 holes listed above - blocker: needs-physical-access (the autographs, mostly in the Museo del Risorgimento, Rome, would show whether the numbers are misprints or Mazzini's slips).

## Escalation

- [x] siblings: the same key reads Mazzini's letters to Rosolino Pilo of Dec 1859 - Mar 1860 (vols. LXV, LXVII), whose meanings T. Palamenghi-Crispi printed in brackets; found after this reading, they confirm the key and are not part of this entry. A letter of 1863 on vol. LXXVI pp. 210-211 uses lines up to X and is another key.
- [x] clear-pages: the clear text around each group fits the decoded words (place names on the Alpine front, Milan contacts, the Lakes).
- [x] print: the key is printed by Sinagra; no decipherment of these nineteen letters was found in print. The Edizione Nazionale's notes give none except the four autograph glosses in VMMDXCIII (PRIOR_ART.md).
- [x] known-keys: Dante (Inferno I, XX; Purgatorio XXIV), Byron, Foscolo, Manzoni, Berchet do not read these groups.
- [x] key-rebuild: not needed; the key is a complete printed text.
- [x] retry: every hole retried under all seven lines and with a digit 1 read as Roman I and back; only the corrections above give words.
- [ ] physical: the autographs not seen.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1861petrarca --check`.
- `python3 control.py`: 83/83 checkable words; 2000 line-wise shuffles max 3.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

Credit for the key: Filippo Sinagra is not yet in contributors.json, so profile.json has no credit entry for him;
he is named as the key's source in conditions.prior_solution, method_basis, KEY_TEXTS.md and PRIOR_ART.md. We leave it to
the maintainers to add him (kind "historical") and a "key or decipherment used" credit.


William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) applied Sinagra's printed key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images, decided each reading and wrote
this folder.
