# Catalogue 11058, 11059, 11060, 11061, 11063 and six uncatalogued letters: Giuseppe Mazzini to Vincenzo Brusco Onnis, Maurizio Quadrio and Ergisto Bezzi, 1863-1868

Status: read in part. 79 of 95 cipher words read with nothing supplied; 419 of 483 numbers give the reading's letter
(docs/_replay.py). By letter: 11058 read (2/2), 11063 read (5/5), VMMDLXXVII read (3/3), 11060 read (15/16, one
misprinted number), 11059 read in part (10/13), 11061 read in part (10/13).

Three letters were added on 22 Dec 2026 with the same key, unchanged: VMMMDCCLXXX read (9/9), VMMDCCXCIX read in part
(7/11), VMMCCCXCV decoded, not read (3/7).

Two more were added on 24 Dec 2026 (warrofua, issue #3051), with line 12 of the canto added to the key: VMMCLXXV read (8/8),
VMMCCLXXVII read by the short-text floor (7/8).

## What it is

The first six letters are in the Edizione Nazionale with the cipher numbers printed bare: five to Vincenzo Brusco Onnis in Milan
(29 Apr 1864, 28 Jun 1864, 31 Oct 1864, 2 Nov 1864, 3 Nov 1868) and one to Maurizio Quadrio (28 Nov 1864), where the editors print
"(chiave Br[usco])" after the first group: Mazzini tells Quadrio he is writing in Brusco's key. The autographs are in the
Museo del Risorgimento, Rome (Milan for 11063 and VMMDLXXVII).

The letters belong to Mazzini's attempts of 1864 to start a rising in the Veneto and Friuli (still Austrian) and to force
the Italian government's hand, and to his plans of 1868. 11060 sets out a plan of night raids on "the three districts this
side of the Po": attack by night, vanish, attack again the next night, to drag "the two governments" (Italy and Austria)
into protests and serious difficulties; armed groups under Calderoni and one "missir." (an unidentified name: the key
spells m-i-s-s-i-r, which is not Missori; Missiroli is a possibility, a guess not checked); Tanara, Mosto, the Genoa Carabinieri
(the Genoese volunteer riflemen). 11061 weighs a surprise by steamer at Brindisi or on the coast near Ravenna and Ancona
(the clear text of the letter before it on p. 229 names the same places: "presso Rav[enna] ... un Vapore ... o in
Anc[ona] o in Brindisi"). 11063, four years later, asks Brusco to get fifty men uniforms of Bersaglieri from the
second-hand dealers of Genoa for the same kind of night raid. VMMDLXXVII (2 Nov 1864, vol. LXXIX pp. 181-182; not in the
catalogue; added at the reviewer's request) tells Brusco to pass two notes, one to **Zugni** and one to **Bonet[...]**, the
first by way of **Manini**: the same men as "Man[ini] — Z[ugni]" in 11060, two days before.

Added 22 Dec 2026, none in the catalogue; all three passages were already listed, unread, in Malcolm McBratney's census
(research/mazzini_epistolario_census_2026-12, rows 78:226, 80:255, 87:163):

- VMMDCCXCIX (10 May 1865, vol. LXXX pp. 235-236), to Brusco: a workman in the arms factory of Val Trompia, the number and
  calibre of the carbines, ammunition, a surprise "at a given moment", and heads of the National Guard along the
  frontier who would give arms or let them be taken. What is to be surprised (two groups) is not read.
- VMMMDCCLXXX (24 Aug 1868, vol. LXXXVII pp. 161-162), to Brusco: if the rising is put off, the season matters little for a
  movement in a city, but bands in the Alps need thought about snow and provisions; Garibaldi's side should not move
  without Friuli.
- VMMCCCXCV (10 June 1864, vol. LXXVIII p. 212), to Ergisto Bezzi, where the edition prints "(chiave Br[usco])". Its first
  group gives Bonnet, spelt with two n; "bonet" in VMMDLXXVII is probably the same person, and both letters
  seem to name Zugni beside them.

Added 24 Dec 2026 from issue #3051 (warrofua), neither in the catalogue; both are the earliest use of this key found so far:

- VMMCLXXV (23 Nov 1863, vol. LXXVI pp. 209-210), to Brusco: carbines should be sent in threes, fours and fives, with
  ammunition, to some house, at every path on the border; Mazzini will come on a word of hope from inside.
- VMMCCLXXVII (1 Feb 1864, vol. LXXVI pp. 332-333), to Ergisto Bezzi, where the edition prints "(cifra Br[usco])" after
  the first group: arms are to be taken by surprises on customs men and militia; daggers, calibre, cartridges; a De Paoli
  and Angiolini. Its bare code numbers: the edition glosses 39 Cadore, 38 Friuli, 6 Trentino, 18 revolvers, 28 Verona. 16 is
  glossed "Bombe" in VMMLXXII (vol. LXXVI p. 46). 41 is probably "banda": warrofua found that Mazzini repeats the sentence in
  clear to Bezzi on 16 Feb 1864 (VMMCCXCII, vol. LXXVIII pp. 11-12: "onde ogni banda esca dalla sorpresa d'un piccolo
  distaccamento, d'un posto di doganieri"). This is the author's paraphrase, not a printed key. 42 is open.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1869clarina): Roman numeral = line of a poem, Arabic numbers =
letters of that line, letters only; the line holds until the next Roman numeral. Key: Dante, Inferno XX, lines 1-12 (line 12 is used once), in
the 19th-century text (KEY_TEXTS.md). The four places where that text differs from the modern edition are each fixed by a
decoded word. targets/mazzini1859_lugano reads a passage of 1859 with Inferno I, so Dante as a key is Mazzini's habit.

Found by the Gemini agent by crib: 11060 (31 Oct 1864) and a letter to Sara Nathan of the next day, in another key,
speak of the same plan; the Nathan words were run against Italian verse texts and only Inferno XX fits. No source names
this key for these letters (the editors' "(chiave Br[usco])" does not say what it is), so the method is "read after
matching with key from external sources", as in mazzini1870. control.py (all eleven letters): 79 of 79 checkable words with
the real key; 2000 shuffles of the letters inside each key line give at most 2.

## Transcription doubts

Printed type; leaves n149 (vol. 78 p. 136), n252-n253 (vol. 78 pp. 239-240), n187 (vol. 79 p. 174), n243 (vol. 79 p. 230),
n198 (vol. 87 p. 201); VMMDLXXVII, n194-n195 (vol. 79 pp. 181-182). The doubts are numbers that do not give a word, and one place where the two readers differed.

- 11059 g03 `VI. 2. 15. 14., etc.` - read: ###.; checked: image, decode, transcription; page image p. 239, zoomed; key gives hna.; VII.2.15.14 would give vol. ("il settimo vol[ume]"). Kept as printed.
- 11059 g04 `V. 5. 3. 6. 12. 4. 13.` - read: hole; checked: image, decode, transcription; page image p. 239; key gives uiaegl.
- 11059 g05 `13. 14. 15., etc.` - read: hole; checked: image, decode, transcription; page image p. 239; key gives llo.
- 11059 g06 `I. 14. 15. 16. 17 9. VI. 8. 9. 17. 13. 5.` - read: convegnodi; checked: image, decode, transcription; page image p. 239; the edition prints no stop after 17.
- 11060 g08 `IV. 9. 10. 16. 15. 4. 3. 15. 17. 1.` - read: di[s]tretti; checked: image, decode, transcription; page image p. 174, zoomed; 16 (= o) printed where 11 (= s) is needed.
- 11061 g02 `I.1.2.27.II.7.4., etc.` - read: distr.; checked: image, decode, transcription; page image p. 230, zoomed; the first reader had 11 for II (giving disaau); the print has II.
- 11061 g08 `XI.5. 5.29.10., etc` - read: ####.; checked: image, decode, transcription; page image p. 230, zoomed; the second 5 (at the start of the line) is damaged; 5 gives bbon., 3 gives bron., 7 (the catalogue's reading) gives blon.
- 11061 g09 `VII.2.15.11., etc.` - read: ###.; checked: image, decode, transcription; page image p. 230; key gives vop.; 14 for 11 would give vol.
- 11061 g11 `VIII.8.4.1.4.23.12.7.` - read: #######; checked: image, decode, transcription; page image p. 230; key gives civiooa.
- 11060 g05 `XI. 1. 2. 21. 22. 6. 3., etc.` - read: missir.; checked: image, decode, transcription; key gives missir: an unidentified name, not Missori (which would need -or-).
- 11061 g13 `XI.1.29.11., etc.` - read: mot.; checked: image, decode, transcription; rechecked on the p. 230 image (leaf n243) at the reviewer's request: the print has 29 (the archive OCR's 20 is an OCR error).
- VMMDLXXVII g02 `VI. 6. 17. 9. 3. 28.` - read: bonet; checked: image, decode, transcription; the group runs over the page break (p. 181 ends VI. 6. 17. 9., p. 182 begins 3. 28.); an unidentified name.
- VMMCCCXCV g02 `III. 14. 6. 25.I` - read: ###; checked: image, decode, transcription; page image p. 212; key gives zpm, and a final Roman I with no number after it. With IV.18 after III.14 it would be zugni, as in VMMDLXXVII g01. Kept as printed.
- VMMCCCXCV g03 `II.15.5.25.III.14.5.13.8.` - read: #######; checked: image, decode, transcription; key gives emnzani, not identified.
- VMMCCCXCV g04 `I.2.3.II.7.14.22.2., etc.` - read: int[r]od.; checked: image, decode, transcription; key gives intvod; II.4 or II.9 would give r.
- VMMCCCXCV g07 `VII.14.V.6.5.14.3.16.` - read: ######; checked: image, decode, transcription; key gives laulis; no place found.
- VMMDCCXCIX g05 `I.14.7.33.11.VI.6.5.9., etc.` - read: ca[r]abin.; checked: image, decode, transcription; line I has 28 letters, so 33 has no value; 23 gives r.
- VMMDCCXCIX g08 `II.3.4.5.6.19.10` - read: ######; checked: image, decode, transcription; key gives armasi; one number changed gives armati or armadi, and nothing decides between them.
- VMMDCCXCIX g09 `I.16.7.4.3.9.8.` - read: ######; checked: image, decode, transcription; key gives naunep; no line of the key gives a word.
- VMMDCCXCIX g10 `V.5.6.7.8.9., etc.` - read: [g]uard[i]a.; checked: image, decode, transcription; key gives uarda; V.4.5.6.7.8 would give guard.

- VMMCCLXXVII g01 `1. 27. 5. 23. 8. 23. 9. II. 19.` - read: [sorpre]s; checked: image, decode, transcription; page image p. 333; an Arabic 1 is printed where the key needs the Roman I. Kept as printed, counted as a hole.

VMMCLXXV and VMMCCLXXVII: warrofua's transcription, compared number by number with the page images in the review of issue
#3051: no difference.

The three letters added on 22 Dec 2026 were transcribed twice from the page images, the second time blind by a separate agent, with no
difference in 27 groups. The four single-number repairs named above were looked for after the test, and none is counted as read.

Two readers: the Gemini agent's transcription and Claude's from the page images agree except at 11061 g02 (decided on the image). No blind sheet: clean print. VMMDLXXVII was transcribed by Claude alone.

## Remaining gaps

- 11059 g03-g05, 11060 g08, 11061 g08, g09, g11, VMMDCCXCIX g05, g08-g10 - blocker: needs-physical-access (the autographs in Rome).
- VMMCCCXCV g02-g04, g07 - blocker: needs-physical-access (the edition printed from a copy held by the R. Commissione; Locatelli-Milesi, *Ergisto Bezzi*, p. 230, not seen).
- VMMCCLXXVII g01 - blocker: needs-physical-access (autograph in Rome).
- Bare code numbers 41., 42., 56., 116., 122., 150. - blocker: open-codes (the edition glosses 56 Bezzi, 116 viaggio, 150 Garibaldi; 41 probably banda; 42 and 122 open).

## Escalation

- [x] siblings: every letter with cipher groups in vols. LXXVI-XCI (archive OCR, then the page image) decoded with this key, including the 1864-1868 letters to Brusco and Quadrio outside the catalogue: only VMMDLXXVII (2 Nov 1864) was found to read, and it was added. That was incomplete. Warrofua showed in issue #3051 (Dec 2026) that VMMCLXXV (to Brusco, 23 Nov 1863, vol. LXXVI pp. 209-210) and VMMCCLXXVII (to Ergisto Bezzi, 1 Feb 1864, vol. LXXVI pp. 332-333) also read with it, with line 12 added; both were added here on 24 Dec 2026. The sweep also missed three letters, added on 22 Dec 2026 (VMMCCCXCV, VMMDCCXCIX, VMMMDCCLXXX), so more may remain. 11051-11057 (Zugni 1863) and 11065-11067 do not read with it.
- [x] clear-pages: the clear text of p. 229 (letter before 11061) names Ravenna, Ancona, Brindisi and a steamer, as 11061 decodes.
- [x] print: the edition's notes print no decipherment of these groups; Sinagra's pamphlet on Mazzini's ciphers does not print Inferno XX; no other printing found (PRIOR_ART.md).
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [ ] physical: the autographs (Rome, Milan) not seen.
- [x] known-keys: Byron, Foscolo, Manzoni, Berchet (our other Mazzini keys) do not read these letters.
- [x] retry: every hole retried under all eleven lines and with every one-number change of position or line, scored against the Italian lexicon (18 Dec 2026): only 11059 g03 (vol., with VII for VI) and 11061 g09 (vol., with 14 for 11) give a word that fits, and both stay holes, as printed; the rest need the autographs.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1864brusco --check`: reproduces (every difference marked).
- `python3 control.py` (24 Dec 2026, all eleven letters): 79 of 79 checkable words come out exactly with the real key; 2000 line-wise
  shuffles give mean 0.04, max 2, none as good. Holes and marked words are left out, so this tests the key, not the reading.
- Added letters, protocol frozen before decoding (22 Dec 2026), run together with VMMMCCXIII (mazzini1861petrarca). Score:
  outputs that are words of the Italian lexicon in targets/medici1460_2353/verification (for "etc." groups, prefixes).
  7 of 29 groups had been seen in an earlier probe and were left out. Held out: 8 of 22; 2000 line-wise shuffles give
  mean 1.28, max 5. By letter: VMMDCCXCIX 3/9 (no shuffle as good), VMMMDCCLXXX 4/6 (2 of 2000 as good), VMMCCCXCV 1/6 (49 of
  2000; the limit set was 20, so not conclusive). Names and inflected forms missing from the lexicon (Val Trompia,
  Bonnet, nevi, viveri) count as misses there.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key by crib and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images and wrote this folder.

VMMCCCXCV, VMMDCCXCIX and VMMMDCCLXXX: transcribed and decoded with this key by Anthropic Claude Opus 5.6, directed by Brice
Dudout (bdudout), 22 Dec 2026. The key is William L. L. Williams V's.

VMMCLXXV and VMMCCLXXVII: found, transcribed, decoded and translated by warrofua with Anthropic Claude (issue #3051, 22 Dec
2026; CC BY 4.0), with William L. L. Williams V's key; warrofua added line 12.
