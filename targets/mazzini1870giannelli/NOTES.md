# Giuseppe Mazzini to Andrea Giannelli, December 1869 - June 1870: seven cipher letters, key Manzoni's Il Natale (not in the catalogue)

Status: read in part. 152 of 188 cipher words read with nothing supplied (80.9%); 1 more with one supplied letter
([q]uel); 35 holes. New cipher with its solution: the letters are not in the catalogue. The edition prints most groups with
the meaning in brackets, taken from Giannelli's own edition of 1888, so the clear text of most groups was known; the key
was not. What is new here: the key (Il Natale, lines 1-9), the reading of each group from the numbers themselves, and six
places where the key reads a different word from the printed gloss (glosses.tsv).

By letter (read / cipher words): L4057 9/13, L4081 2/3, L4193 37/51, L4195 19/21 (+1 supplied), L4208 26/30, L4209 37/39,
L4230 22/31.

## What it is

Seven letters from Mazzini to Andrea Giannelli in Florence, printed in Scritti editi ed inediti, Edizione Nazionale
vol. LXXXVIII (VMMMMLVII, [Lugano], 31 Dec [1869], cipher on p. 289; VMMMMLXXXI, [Genoa], 26 Jan 1870, pp. 318-319) and
vol. LXXXIX (VMMMMCXCIII, [Genoa], 25 [May 1870], pp. 196-197; VMMMMCXCV, 30 May, p. 200; VMMMMCCVIII, June, pp. 213-214;
VMMMMCCIX, 5 June, pp. 214-215; VMMMMCCXXX, June, pp. 258-259). The edition's notes give the autographs as in the Museo
del Risorgimento, Florence, and the first printing as Giannelli, Lettere di G. Mazzini (1888).

They concern the republican rising planned for spring 1870 in Tuscany and Liguria. Mazzini asks that Spezia, Lucca, Pisa
and Livorno act and that bands converge on Florence (L4193); accepts proposals from Lucca and Spezia, with urgency from
Pisa, because he is "certain of the two cities" (L4195); learns that three [towns] have dropped out, telegraphs to suspend, and sees "the poor
Lucchesi alone at their duty" (L4208, L4209). The edition's note to L4208 says that on the night of 4-5 June 1870 about
seventy young men of the Lucca committee left the city under Tito Strocchi and were disarmed by troops near Prunetta on
7 June. In L4230 Mazzini tells the whole story and swears "never again to believe the promises of a rising from Italians".

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1869clarina, mazzini1864brusco): Roman numeral = line of a poem,
Arabic numbers = letters of that line (letters only); the line holds until the next Roman numeral. Key: Alessandro
Manzoni, Inni sacri, Il Natale (1813), lines 1-9, "Qual masso che dal vertice" (KEY_TEXTS.md), with "romorosa" (not
"rumorosa") in line IV, which three decoded words need.

Found by the Gemini agent (17 Dec 2026) with the edition's bracketed glosses as cribs; checked by Claude on the page images
with its own decoder. outcome.method is "read from existing decipherment", since the clear text of most groups was
printed before; the credit for it goes to Giannelli (prior solution). control.py: 152 of 152 checkable words with the real key; 2000 shuffles of the letters inside each
key line give at most 7 (mean 0.78). Since the glosses were the cribs, the control measures how well one nine-line key
spells 152 words across seven letters and six months, not an independent prediction.

## Readings that differ from the printed glosses

- L4230 g02: key gives insorg. (insorgere, a rising), the edition "un sergente".
- L4230 g20: key gives promes. (promessa), the edition "protesta".
- L4057 g04: key gives punt. (punti, "other points"), the edition "piccoli". The II in g04 and in g08 (`II.8.5.10.9.`) was checked on the page image (leaf n302, 1400 px) for the PR review's question: it is set as the same serif capitals as the II of g02 (`II.6.8.5.`, Genova), not as the flagged digits of the 11 in g05 (`IV.11.I.3.`), so both groups are Roman II as transcribed (17 Dec 2026, write-up).
- L4057 g08: key gives entr. (entro), the edition "gennaio".
- L4209 g35: key gives tre ("of four, three ... are lacking"), the edition reads the passage "Su quattro punti mancano".
- L4193 g09: key gives segua. (seguano), the edition "seguiranno".

## Transcription doubts

Printed type; leaves n302, n331-n332 (vol. LXXXVIII), n209-n210, n213, n226-n228, n271-n272 (vol. LXXXIX). Claude
transcribed every group from the page images; the Gemini agent's report gives its own transcription of L4057 and L4195,
which agrees with Claude's. Each hole is a group whose key output is not the word; some may be misprints: in L4230 g07 and g15
the printed I read as 1 gives spe. and spes. (Spezia, as glossed); in L4230 g23, 10 for the printed 18 would give tre,
as in L4209 g35. The rest may be Mazzini's slips. Kept as printed, not counted as read.

- L4057 g05 `IV.11.I.3.` - read: hole; checked: image, decode, transcription; key gives fa; edition's gloss [fu].
- L4057 g06 `I.13.12.3.2.7., etc.` - read: hole; checked: image, decode, transcription; key gives deaus; edition's gloss [deciso].
- L4057 g09 `III.1.10.19.8.IV.3.10.14., etc.` - read: hole; checked: image, decode, transcription; key gives attnran; edition's gloss [manterranno].
- L4057 g11 `III.2.4.I.10., etc.` - read: hole; checked: image, decode, transcription; key gives bac; edition's gloss [Battaglia].
- L4081 g02 `III.7.1.10.19.4.V.10.4.12.13.` - read: hole; checked: image, decode, transcription; key gives oattaglia; edition's gloss [Battaglia siciliano].
- L4193 g01 `IV.11.13.19.V.2.` - read: hole; checked: image, decode, transcription; key gives fa#e; edition's gloss [fare].
- L4193 g06 `15.17` - read: hole; checked: image, decode, transcription; key gives oa; edition's gloss [potere io].
- L4193 g07 `21.20.II.10.15., etc.` - read: hole; checked: image, decode, transcription; key gives #ett; edition's gloss [promettere].
- L4193 g08 `I.3.10.21.II.14.17., etc.` - read: hole; checked: image, decode, transcription; key gives accnn; edition's gloss [che le città ... accennate].
- L4193 g15 `V.3.11.12.6.7., etc.` - read: hole; checked: image, decode, transcription; key gives rgisc; edition's gloss [agiscano].
- L4193 g18 `IX.8.7.,` - read: hole; checked: image, decode, transcription; key gives sn; edition's gloss [su].
- L4193 g22 `VII.1.IX.2.8.13.1.7., etc.` - read: hole; checked: image, decode, transcription; key gives bisngn; edition's gloss [bisogno].
- L4193 g25 `I.7.3.IX.10., etc.` - read: hole; checked: image, decode, transcription; key gives saa; edition's gloss [piedi].
- L4193 g26 `I.10.9.18.21.9.11.5., etc.` - read: hole; checked: image, decode, transcription; key gives corcohm; edition's gloss [corrano].
- L4193 g33 `VII.17.18.` - read: hole; checked: image, decode, transcription; key gives a#; edition's gloss [all'].
- L4193 g34 `VIII.2.7.4.VII.15.16.17.IV.3.4., etc.` - read: hole; checked: image, decode, transcription; key gives acostaro; edition's gloss [accostarsi].
- L4193 g35 `I.2.` - read: hole; checked: image, decode, transcription; key gives u; edition's gloss [delle].
- L4193 g42 `III.18.` - read: hole; checked: image, decode, transcription; key gives e; edition's gloss [a].
- L4193 g43 `11.13.12.` - read: hole; checked: image, decode, transcription; key gives ola; edition's gloss [far].
- L4195 g06 `VI.5.1.7., etc.` - read: hole; checked: image, decode, transcription; key gives ipi; edition's gloss [d'iniziativa].
- L4195 g19 `I.2.12.4.` - read: [q]uel; checked: image, decode, transcription; key gives uel; edition's gloss [quel].
- L4208 g13 `8.9.18.II.6.3.9., etc.` - read: hole; checked: image, decode, transcription; key gives sorglr; edition's gloss [sorgere].
- L4208 g14 `V.4.19.6.7.12.13.IV.3.` - read: hole; checked: image, decode, transcription; key gives llsciar; edition's gloss [lasciar].
- L4208 g19 `VIII.16.15.VII.11.12., etc.` - read: hole; checked: image, decode, transcription; key gives bond; edition's gloss [bande].
- L4208 g24 `I.5.14.3., etc.` - read: hole; checked: image, decode, transcription; key gives maa; edition's gloss [potrò].
- L4209 g25 `VI.5.11.IX.9.4.3.8., etc.` - read: hole; checked: image, decode, transcription; key gives iducas; edition's gloss [riduce].
- L4209 g36 `V.1.VII.11., etc.` - read: hole; checked: image, decode, transcription; key gives pn; edition's gloss [mancano].
- L4230 g05 `I.5.7.12.VI.2., etc.` - read: hole; checked: image, decode, transcription; key gives mser; edition's gloss [generale].
- L4230 g07 `V.6.I.2., etc.` - read: hole; checked: image, decode, transcription; key gives su; edition's gloss [Spezia].
- L4230 g13 `IV.5.20.4.12.V.14., etc.` - read: hole; checked: image, decode, transcription; key gives m#ort; edition's gloss [militare].
- L4230 g15 `V.6.I.2.6., etc.` - read: hole; checked: image, decode, transcription; key gives sua; edition's gloss [Spezia].
- L4230 g16 `IX.5.7., etc.` - read: hole; checked: image, decode, transcription; key gives en; edition's gloss [Genova].
- L4230 g18 `I.1.2.3.4.19., etc.` - read: hole; checked: image, decode, transcription; key gives qualt; edition's gloss [quattro].
- L4230 g23 `II.18.9.8., etc.` - read: hole; checked: image, decode, transcription; key gives are; edition's gloss [tre].
- L4230 g24 `II.5.13.` - read: hole; checked: image, decode, transcription; key gives no; edition's gloss [uno].
- L4230 g30 `VIII.14.15.5.6.` - read: hole; checked: image, decode, transcription; key gives move; edition's gloss [movo].

## Remaining gaps

- The 35 holes listed above - blocker: needs-physical-access (the autographs in the Museo del Risorgimento, Florence, would show whether the numbers are Mazzini's slips or misprints).

## Escalation

- [x] siblings: the Gemini agent's search of vols. LXXXVIII-LXXXIX found these seven letters in this key; all seven are here.
- [x] clear-pages: the edition's bracketed glosses (from Giannelli 1888) agree with the key reading in 146 groups (glosses.tsv).
- [x] print: the edition and Giannelli's 1888 edition (cited in the edition's notes) are the printings found. Giannelli 1888 was looked for again at the write-up (Internet Archive search by creator and title, Google Books API): no digitised copy found, so its printing of the numbers could not be compared with the Edizione Nazionale's for the holes (17 Dec 2026).
- [x] known-keys: Dante (Inferno XX), Petrarca, Byron, Foscolo, Manzoni (Ermengarda, Adelchi III), Berchet do not read these letters.
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [x] retry: every hole retried under each of the nine lines of the key; none gives the whole gloss word; reading the printed I as 1 gives spe./spes. in L4230 g07 and g15 (noted, not adopted).
- [ ] physical: the autographs (Florence) not seen.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870giannelli --check`.
- `python3 control.py`: 152/152; 2000 line-wise shuffles max 7.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images and wrote this folder.
