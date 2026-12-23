# Catalogue 11058, 11059, 11060, 11061, 11063 and VMMDLXXVII: Giuseppe Mazzini to Vincenzo Brusco Onnis and Maurizio Quadrio, 1864-1868

Status: read in part. 45 of 52 cipher words read with nothing supplied; 224 of 251 numbers give the reading's letter
(docs/_replay.py). By letter: 11058 read (2/2), 11063 read (5/5), VMMDLXXVII read (3/3), 11060 read (15/16, one
misprinted number), 11059 read in part (10/13), 11061 read in part (10/13).

## What it is

Six letters in the Edizione Nazionale with the cipher numbers printed bare: five to Vincenzo Brusco Onnis in Milan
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

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1869clarina): Roman numeral = line of a poem, Arabic numbers =
letters of that line, letters only; the line holds until the next Roman numeral. Key: Dante, Inferno XX, lines 1-11, in
the 19th-century text (KEY_TEXTS.md). The four places where that text differs from the modern edition are each fixed by a
decoded word. targets/mazzini1859_lugano reads a passage of 1859 with Inferno I, so Dante as a key is Mazzini's habit.

Found by the Gemini agent by crib: 11060 (31 Oct 1864) and a letter to Sara Nathan of the next day, in another key,
speak of the same plan; the Nathan words were run against Italian verse texts and only Inferno XX fits. No source names
this key for these letters (the editors' "(chiave Br[usco])" does not say what it is), so the method is "read after
matching with key from external sources", as in mazzini1870. control.py: 45 of 45 checkable words with the real key;
2000 shuffles of the letters inside each key line give at most 2.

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

Two readers: the Gemini agent's transcription and Claude's from the page images agree except at 11061 g02 (decided on the image). No blind sheet: clean print. VMMDLXXVII was transcribed by Claude alone.

## Remaining gaps

- 11059 g03-g05, 11060 g08, 11061 g08, g09, g11 - blocker: needs-physical-access (the autographs in Rome).
- Bare code numbers 56., 116., 122., 150. - blocker: open-codes (the edition glosses 56 Bezzi, 116 viaggio, 150 Garibaldi).

## Escalation

- [x] siblings: every letter with cipher groups in vols. LXXVI-XCI (archive OCR, then the page image) decoded with this key, including the 1864-1868 letters to Brusco and Quadrio outside the catalogue: only VMMDLXXVII (2 Nov 1864) was found to read, and it is added. That was incomplete: warrofua showed in issue #3051 (Dec 2026) that VMMCLXXV (to Brusco, 23 Nov 1863, vol. LXXVI pp. 209-210) and VMMCCLXXVII (to Ergisto Bezzi, 1 Feb 1864, vol. LXXVI pp. 332-333) also read with it, with line 12 added. They are not filed here yet. 11051-11057 (Zugni 1863) and 11065-11067 do not read with it.
- [x] clear-pages: the clear text of p. 229 (letter before 11061) names Ravenna, Ancona, Brindisi and a steamer, as 11061 decodes.
- [x] print: the edition's notes print no decipherment of these groups; Sinagra's pamphlet on Mazzini's ciphers does not print Inferno XX; no other printing found (PRIOR_ART.md).
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [ ] physical: the autographs (Rome, Milan) not seen.
- [x] known-keys: Byron, Foscolo, Manzoni, Berchet (our other Mazzini keys) do not read these letters.
- [x] retry: every hole retried under all eleven lines and with every one-number change of position or line, scored against the Italian lexicon (18 Dec 2026): only 11059 g03 (vol., with VII for VI) and 11061 g09 (vol., with 14 for 11) give a word that fits, and both stay holes, as printed; the rest need the autographs.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1864brusco --check`: reproduces (every difference marked).
- `python3 control.py`: 45/45 checkable words; 2000 line-wise shuffles max 2.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key by crib and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images and wrote this folder.
