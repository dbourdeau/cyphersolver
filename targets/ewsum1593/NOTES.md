# Willem Lodewijk of Nassau to Caspar van Ewsum, 1593–94

Status: in progress (18 Dec 2026, write-up held): the seven letters are read in part (411 of 484 cipher words, 84.9%), but key 26 is the same grid as the lower grid of `targets/nassaugrol1606`, so by the one-key-one-entry rule the two folders are to be joined into one entry before either gets a page (see below; the folder name is the maintainer's choice).

The two letters of 3 August give different instructions. In scan 3 the writer plans to reach Zwolle on the ninth. He asks for news, particularly if the enemy crossed the marsh with some cavalry. In scan 19 he wants a report at Zwolle by the ninth and people at Coevorden by the eleventh. These are plans and conditions. Neither the crossing nor the execution of a clear instruction concerning a prisoner follows from the text.

[The seven letters](https://hdl.handle.net/21.12105/0507A0422F03461683DF4FC1DDF144D1) belong to Groninger Archieven, 696 Familie van Ewsum, inv. 201, formerly 224. The correspondence concerns the defence and supply of Coevorden. Daniel Bourdeau located the cipher leaves and pointed to the name Eusum in [the KHA inventory](../casimir1618/inventory.md). [Prior work](PRIOR_ART.md) includes Arnout Zeller's discussion of this correspondence and his decipherment of Johan's earlier register in inv. 595. No claim of priority is made for the key or the reading.

## Reading the letters

The method is **read with known key**. The period key was applied unchanged. The Koninklijk Huisarchief holds A23-311, key 26, with [Eusum on 074](https://cms.koninklijkeverzamelingen.nl/api/images/rendition/168687/original/), [Ewsum on 086](https://cms.koninklijkeverzamelingen.nl/api/images/rendition/168699/original/) and the same alphabet on [012, first row](https://cms.koninklijkeverzamelingen.nl/api/images/rendition/168625/original/). Compare [075](https://cms.koninklijkeverzamelingen.nl/api/images/rendition/168688/original/) and 087–092 for whole signs. These are external evidence for the values of the letters. No word was used to fit a substitution. The lists of nulls on the two copies differ. Both are used. A square with a projecting stem or a diagonal is distinct from the plain square.

In [key.tsv](key.tsv), T, B, L and R denote the top, bottom, left and right walls. The suffix counts interior points. Zero points give a–i in the order TL, TLB, LB, TLR, TBLR, LBR, TR, TRB, BR. One gives k–s, two give t, u, w, x, y, z. The alphabet shares i/j and u/v. The file includes the alphabet, nulls and the whole signs encountered in these letters. Unsettled identifications are labels only. A question mark on a token records doubt about its form.

Key 26 is the same grid as the lower grid of `targets/nassaugrol1606` (C 667 frame 55, [lower-grid.tsv](../nassaugrol1606/lower-grid.tsv)), cell for cell (PR #2229 review, 18 Dec 2026). By the one-key-one-entry rule the two folders are to be joined into one entry before either gets a page; the folder name is the maintainer's choice, and nassaugrol1606's credits move with its letters.

For each catalogue number, the .txt file transcribes the entire cipher, including postscripts, nulls and lines containing only nulls. The .dec.txt file applies the table by line, without word division. The Dutch and English files (.nl.md and .en.md) retain the surrounding clear writing. Cipher runs appear between ⟦ and ⟧ in order A, B and so on. English word order sometimes moves a verb across a boundary. The clear passages are editorial transcriptions, including the French quotation and German addition in 8927 and the opening on scan 11 of 8929. The replay checks only the cipher. See [sources.tsv](sources.tsv) for facsimile links and SHA-256 of the original viewer JPEGs. IIIF renditions can differ in encoding.

| Catalogue | Scan | Written date | Firm by run | Firm | Holes | Cipher words | Share | Reading |
|---|---|---|---|---:|---:|---:|---:|---|
| 8924 | 18 | 26 June 1593 | 41, 24, 27 | 92 | 12 | 104 | 88.5% | read in part |
| 8925 | 1 | 12 July 1593 | 57, 4, 8, 7 | 76 | 5 | 81 | 93.8% | read in part |
| 8926 | 3 | 3 August 1593 | 41, 4, 15, 6, 18 | 84 | 10 | 94 | 89.4% | read in part |
| 8927 | 19 | 3 August 1593 | 11, 9, 2, 6 | 28 | 1 | 29 | 96.6% | read |
| 8928 | 7 | 28 August 1593 | 8, 12 | 20 | 4 | 24 | 83.3% | read in part |
| 8929 | 11–12 | 20 September 1593 | 9, 6, 19, 12, 9, 2 | 57 | 23 | 80 | 71.3% | read in part |
| 8930 | 16 | 3 May 1594 | 20, 20, 12, 2 | 54 | 18 | 72 | 75.0% | read in part |
| **All** | | | | **411** | **73** | **484** | **84.9%** | read in part |

[Every counted word](words.tsv) has a run and first and last sign, counted from one within each line. The strict count includes only intact alphabetic words in context. Clear words are outside both counts. All bracketed forms, including whole signs, are holes even where the identification is strong. Spaces and punctuation are editorial. A sized gap gives the estimated minimum in words, using the divisions recorded in the ledger. In 8926 the stretches dieiden and houttwean count as two and three. In 8929 the broken opening of C counts as two and the clause before dat het as three. A bare […] stands for one whole sign or one unsized loss. The two blots in 8924, torn and faint stretches in 8929 and postscript edges in 8930 have extent unknown. The denominator could grow if more text became visible. Mechanical agreement includes strings too doubtful to count.

The [Vernou alphabet on 079](https://cms.koninklijkeverzamelingen.nl/api/images/rendition/168692/original/) assigns zy hse lig pkr nq (without spaces) to the shapes read as abdegikmnpqrs in Eusum. Only those thirteen attested shared letter signs enter [the paired control](control.tsv). Remove certain Eusum nulls in both streams. Break at every other sign, doubt, loss and clear passage. Score identical consecutive windows of four letters with the repository's nl-1600 model, without spaces. The scores are mean natural log probabilities of the fourth letter given the first three. Higher is better. Eusum leads for each letter. This checks the alphabet subject to the chosen nulls. It is neither a full Vernou decipherment nor a test of the English. The separate validation.tsv uses all runs of all seven documents, retaining nulls and marking unknowns and run boundaries. No prospective held-out test is claimed.

Gemini found and edited the readings from the catalogue leads. OpenAI Codex reviewed the scans and reconciled the transcriptions. On 2 January 2027 two Google Gemini models re-read scan 12 of 8929 blind at 4x magnification ([one of the two copies](8929.second_copy.md)) and compared the result with Andrew Aymeloglu's second blind transcription in [aaymeloglu/](aaymeloglu/NOTES.md) (23 December 2026), which agrees on all 11 newly confirmed words while keeping [h?]ebben and [erholden?] open. All model reviews were internal. In 8927 and 8928 a second internal transcription made with the period key before comparison agrees on the alphabetic strings of every counted word, including the short runs. Neither word boundaries nor English phrasing are supplied by the key. The Gramsbergen letter is only partial. The possibility of razing the place is discussed, with no evidence here that it happened.

Dates in the table are as written. At Wedde, 28 August could be New Style or correspond to 7 September New Style. At Ommen, Anthony Duyck's [account of the relief](https://www.dbnl.org/tekst/duyc001jour03_01/duyc001jour03_01_0005.php) favours 3 May Old Style, corresponding to 13 May New Style, after the relief. He describes the remaining supplies being loaded and Philip leaving very early the following day. This is evidence for the proposed date, not a parallel copy.

## Transcription doubts

- Cap and corner (8924 L09) - read: uiant. Checked: image, decode, transcription. The dotted cap goes straight to the two-point corner. There is no d before that t. Scan 18, x1198 y981, 710 by 116.
- Dots and strokes (8924 L04–10) - read: meppel, compaignien, uyftyn, gnogsame noetdruft, nemen, te doen rumen. Checked: image, decode, transcription. Compare both cups in Meppel and the dotted L in nemen. The bracket after r has two points. Keep gnogsame, twe halue corteuwen and uan runen ende ter klenke tentative. A descending box at the end of L09 may be a null.
- Repeated boxes (8924 L12–21) - read: gemaeckt, ons enich, belet soude, met, moders, huis. Checked: image, decode, transcription. The letters of moders do not settle the house name.
- Points in the road clause (8925 L04–07) - read: getrouste, kondich syn so op die twente als die drente, opt?. Checked: image, decode, transcription. Ordinary orientations suffice. The points at the end of opt are crowded.
- Adjacent squares (8925 PS02) - read: poerte. Checked: image, decode, transcription. Only the first square has a point inside. A speck below the second is outside it. Scan 1, x712 y1588, 432 by 103.
- Caps, points and cup (8926 L02–06) - read: hier op, waer, dieiden wt die graefschaf bentom, op lingen. Checked: image, decode, transcription. Two double-point corners give wt. Who is to be summoned remains obscure.
- Corner after dotted square (8926 L08B–10) - read: oick. Checked: image, decode, transcription. The second vowel has only bottom and right strokes. Scan 3, x1240 y992, 904 by 125. A dotted cap before a and an E-shaped null after u favour na and an u. Both joins remain tentative.
- Three signs (8926 L13) - read: met. Checked: image, decode, transcription. After the comb and ascender box come a dotted L, empty square and two-point top left corner. Compare m in moer. Scan 3, x1050 y1363, 880 by 125.
- Dotted cup (8926 L14) - read: moer passeerde. Checked: image, decode, transcription. The p before a is visible, followed by two dotted lower right corners, two plain squares, r, d and e. Scan 3, x613 y1370, 1930 by 245. The next join is open.
- Square between two t signs (8927 L08) - read: t[e/o]t. Checked: image, decode, transcription. No reliable centre point. One transcript gives tet and the other tot. The deletion before A is in clear writing.
- Vowel and two points (8928 L04, L06) - read: h[e?]t and de[s?] uian[t?]s. Checked: image, decode, transcription. The square wall and dot counts are weak. The dotted ring after na fits Groningen on 075 and 090 better than the concentric rye sign.
- Tears and name (8929 L02, L05–06, L08) - read: o?k?n, Jan van d[…] Stappen?, met te, gecomen, in?. Checked: image, decode, transcription. Compare 075 with 088. The barred omega lacks a secure name expansion. A null intervenes between t and e. Damage affects both clauses.
- Places, open loop and clerk slips (8929 L07–09, L16B) - read: Gramsbergen and Coevorden probable, loop unknown; L07 holde and [wy?], L08 altois, L09 [bregt], L16B [ganilyck]. Checked: image, decode, transcription. Compare 075, 090 and 091. The loop lacks Drente's paired top loops and is incomplete for the proposed geschut. On 4x zoom of scan 12, L07.22 has one dot (holde), L07.32 is obscured at the right wall ([wy?]), L08.29–30 puts the dot on the second J (altois, an attested 16th-century Low Countries variant of altoos), and L09.28 ([bregt]) and L16B.6 ([ganilyck]) lack the dot that brogt and ganslyck would need. Both stay bracketed. Ganilyck looks like a slip of the clerk; bregt could also be a spelling of brengt (brings).
- Rounded arch and pale strokes (8929 L10–11, 8930 PS02) - read: soldaten?, gesin, h?ebben, m?el. Checked: image, decode, transcription. Both arches resemble the entry on 075 and 088 more than a flat comb. A slashed cap and ascender interrupt gesin. Neither the faint h nor a second point for w is secure.
- Re-read stretches and three-word gap (8929 L01–06, L12B–13) - read: uersochte, […g] noch geen, als oeck, is [a?…], wy solden, sullen, doch, then a three-word gap ([seasswyn?] [erholden?] [kende?]) ending before dat het. Checked: image, decode, transcription. On 4x zoom of scan 12 (matching aaymeloglu/8929.words.txt), L12B.16 is TLB_1 (sullen) and L13.1 lacks any interior dot (doch). The end gives d a t h, F null, e t and a trident. No change of kende into konde.
- Dots and word signs (8930 L02, L07, L10) - read: morgen tytlick het leste conuoi, Emlicamp?, viandt?. Checked: image, decode, transcription. The y has two points and the l has one. Compare the crossed A and paired curls with 075, 089 and 091. No numeral is assumed.
- Right edge and postscripts (8930 L14, PS01–02) - read: synde[n?], so ueel. Checked: image, decode, transcription. The final cap runs into damage. Both left edges and the clear conclusion remain incomplete.

## A check of the disputed signs (issue #5207, 30 December 2026)

Vincent Johansson looked again at the signs of 8924, 8925, 8926 and 8928 on the scans, with both earlier transcriptions at hand. By this audit the four letters have 98 of 102, 78 of 81, 92 of 95 and 23 of 24 firm words, all over 95%.
Most of the gain was already in the second transcription in [aaymeloglu/](aaymeloglu/NOTES.md). Files, count and the 20 places that decide it: [johansson/](johansson/NOTES.md).
The review ran the key and the counts, not the scans (the image server refused). The counts above are therefore unchanged; if the 20 places hold on the scans, these four letters pass the bar.

## Remaining gaps

- 8924 L07–10 blots and adjacent expressions - blocker: illegible. The blotted joins and possible final null obscure the sequence of places. The spelling and division of the surrounding words lack a clear parallel.
- 8924 L20 moders - blocker: too-short. Neither this isolated reference nor the place list identifies whose house is meant.
- 8925 L03–09 and PS01 - blocker: too-short. No parallel settles derwers, den, opt, an besten or the clear name near the well instruction. The opt points remain doubtful.
- 8926 L02–05, L09–10, L14 - blocker: too-short. No copy settles hier op, the short expressions around Bentheim or Coevorden, or the transition after passeerde.
- 8927 L08 and cancelled clear text - blocker: illegible. The central point and the erased words cannot be established from scan 19.
- 8928 L04 and L06 - blocker: illegible. Faint strokes prevent a firm vowel and two dot counts. The destination is counted separately as a whole sign.
- 8929 L01–06, L08 and L11 - blocker: illegible. Torn paper, smears and faint strokes interrupt the supply, convoy and quarter clauses.
- 8929 L11–13 - blocker: too-short. The isolated gesin and the fragment [seasswyn?] [erholden?] [kende?] lack a parallel to settle the division or intended wording.
- 8929 L05, L09–10 and 8930 L07, L10 and PS02 - blocker: open-codes. The personal name, loop, arch, crossed A and curls lack decisive counterparts. Even recognisable place signs are outside the strict alphabetic count.
- 8930 L05–11 and L14 - blocker: too-short. The isolated tet, ouercom, comparison to the last occasion, condition, wording of the warning and article before conuoy lack a parallel.
- 8930 L14 and postscript - blocker: illegible. The edge of synde[n?], both postscript openings and the clear ending are too damaged for a continuous reconstruction.

## Escalation

- [x] siblings. Compared the seven letters and repeated signs across the file. Scans 3 and 19 are different texts. The second part of scan 11 is on 12. The catalogue survey found no parallel decipher among the other leaves.
- [x] clear-pages. Checked joins, the quoted billet, the postscripts and the clear continuation. The survey found no decipher on the address panels. The archive transcriptions omit the enciphered words.
- [x] known-keys. Compared 012 row 1, 074–075 and 086–092 with the same-volume inventory and tested Vernou 079 on shared signs. No second catalogue key for these letters was found.
- [x] print. Checked the Orange-Nassau edition, Dutch indexes, campaign journal and cipher lists. The Feith supplements were unavailable. No matching text surfaced in another volume of the correspondence.
- [n/a] key-rebuild. The period alphabet survives twice in full. Fitting new letters to repair broken words would remove that constraint.
- [x] retry. Compared earlier transcripts with enlarged originals. Discarded a rotated grid, a firm name, Drente for the broken loop, a numeral for the curls and the translation that made the enemy send cavalry. No alternate table was fitted.

## Reproduction

Run from the repository root with Python 3.10 or newer. The first two checks use the committed files. The model checks also need NumPy and the DBNL prose assembled by the repository from Marnix, Coornhert, Van Mander, Bredero and Hooft.

```
python targets/ewsum1593/replay.py
python docs/_replay.py ewsum1593 --check
python -m lang.build_nl1600
python targets/ewsum1593/replay.py --model
python docs/_validate.py ewsum1593
```
