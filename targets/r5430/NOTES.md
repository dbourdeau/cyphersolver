# Prospero da Camogli leaves for Constance and Berne, 22 April, probably 1479 (ASMi, cart. 1597 no. 130; DECODE R5430)

Status: read (1 Jan 2027; page `docs/r5430.html`). 270 of 298 cipher words (90.6%) are exactly what the key gives; 1,277 cipher signs. Key state: recovered from this letter alone for 50 letter signs; ten signs for names and titles are open, and so is one rare sign.

Contributed by [Andrew Aymeloglu](https://github.com/aaymeloglu) with Claude Opus 5.6.

**Earlier partial reading.** Prabal Gupta published a key for R5425 to R5430, recovered from the ciphertext alone, with a partial reading of this letter in short passages ([branicki-1757, `sforza-1597`](https://github.com/prabal-rje/branicki-1757/tree/main/sforza-1597), 13 November 2026; sign rows 19 November). The review of PR #6054 found it and compared the two: of the 1,100 letters that his decode shows for R5430, 916 stand in the same order in the decryption here; his decodes of the other five letters, cut to the same length, give ratios of 0.06 to 0.18 against 0.71. This is the first continuous reading, not the first break.

## The letter

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 130; [DECODE R5430](https://de-crypt.org/decrypt-web/RecordsView/5430) (image with a login). Catalogue 2399, sign family A. Twenty-two lines, all in cipher, without word division. No writer, reader or year.

| Text | Date | Cipher words | As the key gives | Holes | State |
|---|---|---|---|---|---|
| ASMi, cart. 1597 no. 130 (`r5430`) | 22 April, no year; probably 1479 | 298 | 270 | 28 | read |

**What it says.** Prospero da Camogli left a court on the 14th of the month for Constance and Berne. A mile out he left his baggage in an abbey and went off against the emperor's will; the writer expects him to turn up in France. He has spoken bitterly against the person addressed and means to repeat it to a ruler there. The ambassador at that ruler's side should get in first, with two stories against Prospero: that he called the ruler unstable and a breaker of promises, and that he wanted certain people won over before the ruler could buy them. Then the writer warns of a plan to split a league and punish its members one by one, and quotes *virtus unita fortior est ipsa dispersa*.

## The key

`key.tsv`: one to four signs for each letter, one sign for *tt*, no nulls found, and ten signs for names and titles. Word division, accents, capitals and stops are ours.

The ten name signs have no value, and every place where one stands counts as a hole (23 places). From the context:

- `<flag>` (six places) is the title of the person addressed.
- `<Aloop>` (five) is a ruler in France with an ambassador of the addressee at his side, so the king.
- `<rings>` (two) fits the Swiss: both sides want to win them, one of them with money.
- `<bars>` (three) is the person Prospero left and had advised.
- `<zeta>`, `<Ldot>` and `<square>` are members of one league.

These are guesses and are not counted.

## Who and when

- **Prospero** is Prospero Schiaffino, called da Camogli or de Camulis, once the envoy of Francesco Sforza to the Dauphin and later in the service of Frederick III (B. de Mandrot, *Dépêches des ambassadeurs milanais en France*, vol. 1, 1916, note to letter 1). Duke Galeazzo Maria drove him out of Milan.
- **The year.** J. Schlecht, *Andrea Zamometić* (1903), lists the instructions for Prospero, then bishop of Caithness, as papal envoy to the emperor in the dispute over the see of Constance, and dates them to the beginning of 1479. By Mandrot he used that mission to stir up the Swiss against Milan, and on 2 April 1479 the emperor made him consul of the German nation at Genoa. A journey from the emperor to Constance and Berne on 14 April fits that spring. Schlecht also cites a letter of papal envoys from Graz of January 1479, which would suit *Gret[z]* as the place of writing. The letter itself has no year, so 1479 is an inference.
- **The writer** is not known: somebody at the emperor's court who reports to Milan or to an ally of Milan.

## How it was done

1. Two AI agents copied the page separately from the DECODE image, without a key and without seeing each other's copy. 1,271 of 1,278 positions agree.
2. A homophonic solver (simulated annealing, Italian letter model, `cipherkit` in the contributor's repository) ran on the signs without word division. It gave continuous Italian at once. The second copy alone gave the same text.
3. About ten rare signs got their value from the words around them: `R` and `hash3` (b), `Bx` and `8x` (e), `q2` (tt), `T2` and `Mlong` (i), `S` (r), `4` (z).
4. The places where the two copies differ were settled on the enlarged image, with the text already known.

**Controls.** The solver scores 151.5 on the letter and 56.6 to 58.4 on the same signs in five shuffled orders. 98.5% of the letter signs have their final value straight from the solver. A key solved from the first half alone gives 583 of 602 signs (97%) right in the second half; from the second half alone, 597 of 639 (93%) in the first.

## Transcription doubts

- `_` (row L02, in *quatorde[c]e*) - read: a blotted sign; checked: image, decode, transcription; one copy has `5`, which is *a*. Counted as a hole.
- `_` (row L17, in *l'altr[o]*) - read: lost in a hole in the paper; checked: image, decode, transcription; one or two signs are gone.
- `_` (row L18, in *haver[e]*) - read: a blotted or struck sign; checked: image, decode, transcription; the copies have a double hash and `<ohash>`. Counted as a hole.
- `k` (row L05, in *come*) - read: k; checked: image, decode, transcription; one copy had `x`, which is close in shape.
- `q` (row L14 in *remoretur*, row L20 in *areconmandato*) - read: q; checked: image, decode, transcription; one copy marked the sign as a new one.
- `div` (row L15, in *insuper*) - read: div; checked: image, decode, transcription; damaged by the edge of a hole in one copy.
- `q2` (row L22, in *lettere*) - read: q2; checked: image, decode, transcription; one copy marked it as a new sign.
- `Bx` and `8x` - read: two signs, both *e*; checked: image, decode, transcription; they may be one.
- `<ohash>` (row L04) - read: a sign for a place or person; checked: image, decode, transcription; it could also be a rare letter sign.

## Verification

- `python decode.py --check`: 270 of 298 words, no unmarked difference. `docs/_replay.py r5430 --check` reproduces.
- `docs/_validate.py r5430`: **pass**.
- Review before submission: Gemini 4 Neon (an AI model, through `agy`) applied the key by hand to four rows (lines 2, 8, 13 and 19) and got the reading each time. It compared five rows (lines 4, 8, 12, 16 and 18) with the image and found no wrong sign. It corrected the English in eight places, among them *però* ("therefore", not "but"), *dare questi obiecti al dicto* (charges brought against Prospero, not put to Prospero) and *andato dal* (gone to, not away from), and one accent in the Italian. The count did not change. It did not compare the other seventeen rows with the image. It takes the blotted sign in line 18 for a cancelled one, which would leave *haver* whole; it stays a hole here.
- The signs were compared with the image by AI agents only. No person has checked them.

## Remaining gaps

- the ten signs for names and titles (23 places) - blocker: no-key-material; no key sheet with these signs is known
- *quatorde[c]e*, *l'altr[o]*, *haver[e]* - blocker: illegible; a blot, a hole in the paper and a struck sign
- *denar[i]* - blocker: illegible; the writer left out the last letter
- *Gret[z]* - blocker: too-short; the last sign stands only here

## Escalation

- [ ] siblings: R5425 to R5429 (the rest of catalogue 2399) are in the same key by Prabal Gupta's tests, and he has published sign rows of them. The contributor sent readings of them on 1 January 2027 (PR #6054, second commit); they are not reviewed yet. They may fix the open name signs.
- [x] clear-pages: the letter has no clear text, and no decipherment is known.
- [x] known-keys: by the notes of catalogue 2399 no key sheet in cart. 1597 uses these signs. The register in Cremona, Albertoni 97 (DECODE R2853), was not compared.
- [x] print: the text was searched in Mandrot's *Dépêches* (vols. 1 to 3), Gingins-la-Sarra's *Dépêches* (two vols.), Schlecht, Google Books and the Internet Archive, and not found. The *Calendar of State Papers, Milan* was not searched.
- [x] key-rebuild: every sign for a letter has a value but one, `hash2`.
- [x] retry: the doubtful places were looked at again on the enlarged image.

## Files

`transcription_r5430.txt` (the manuscript rows in the comment lines, then one cipher word a line), `key.tsv`, `decode.py`, `decryption_r5430.txt`, `reading_r5430.md`, `translation_r5430.md`, `replay.py`, `validation.tsv`, `profile.json`. The image is not ours to share and is not here.
