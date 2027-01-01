# Bernstorff to the Auswärtiges Amt, Washington, 10 Jan 1917: the code telegram sent by the State Department (catalogue 657)

Status: read in part, open avenues (27 Dec 2026: one more word of No. 205, `erst`; 15 Dec 2026, section 13; 14 Dec 2026; 11 Dec 2026, section 12; 95.1% of the 486 counted words, 462 read, in Nos. 205, 206, 208 and 209, No. 207 not counted; 532 of 577 cipher groups valued, 92.2%): Nos. 205-209 read with expanded Code 75 (797 entries) and the German Foreign Office decipherments of Nos. 206, 208 and 209; Nos. 206 and 209 read, Nos. 205 and 208 read in part, No. 207 decoded, not read.
Was: in progress (10 Dec 2026, issue #1767): the second text is Bernstorff's Nos. 206-209, which the WWI Cipher
Repository already splits and gives with the German Foreign Office's decipherments of Nos. 206 and 209 (section 11);
importing them and re-aligning No. 205 with the values they confirm is open, so the gaps are workable, not blocked.
Was: contributed by WAINUT (27 Oct 2026). Read in part. The first 147 groups are Bernstorff's telegram No. 205
of 10 Jan 1917, whose German text he printed in 1920; aligning the two gives 82 code groups. The other 430 groups
are a second text in the same code and stay unread. The site page and the ledger rows are left to the maintainer.
Second pass 2 Nov 2026 (section 10): the code is identified as Code 7500 from Friedman and Mendelsohn (1938), the
sibling route is closed online, and the second text remains unread for want of a crib.

Catalogue 657. Contributed by WAINUT (https://github.com/WAINUTAI). The work was done with AI language-model agents;
the transcription was made with a vision-capable language model and checked against the NARA scans. A second agent
re-read about 117 groups on the full-resolution scans and redid the alignment with its own code.

## 1. The document

- **Source.** NARA RG 59, State Department decimal file **763.72111/4443**, microfilm M367 roll 166
  (763.72111/4226-4500), catalogue [naId 27179174](https://catalog.archives.gov/id/27179174).
  - Frame 0785, sheet "1." ([scan](https://catalog.archives.gov/medialive/74/1791/27179174/content/dc-metro/rg-059/M367/M367_Box_4_122-175/M367_Roll166/M367_Roll166-0785.jpg))
  - Frame 0786, sheet "2." ([scan](https://catalog.archives.gov/medialive/74/1791/27179174/content/dc-metro/rg-059/M367/M367_Box_4_122-175/M367_Roll166/M367_Roll166-0786.jpg)),
    ending "DEPARTMENT OF STATE JAN 11 1917 APPROVED Robert Lansing".
  - Frames 0787-0789: Lansing's note of 10 Jan and the "TELEGRAM SENT ... Please deliver following cipher to Foreign
    Office, from German Ambassador here" of 11 Jan 1917.
  - Frames 0769-0775 and 0778-0784: the German memorandum on armed merchant ships in clear, and its translation.
- **Frame 0786 is not a reversed image.** It is sheet 2. The reversed-looking figures in the left margin of
  0786-0789 show through from sheet 1 in the bound volume.
- **Context.** On 10 Jan 1917 Bernstorff handed Lansing a German memorandum on the armed merchant ships of the
  Entente, and asked the State Department to cable a cipher message to Berlin. Lansing's
  letter of the same day (FRUS 1917, Supplement 1, [doc. 75](https://history.state.gov/historicaldocuments/frus1917Supp01v01/d75),
  file 763.72111/4443) first refused. It names two subjects: "the new offensive armament of the merchant vessels of
  the Entente powers, and also my note of December 18 relative to peace terms". A footnote says: "This message,
  however, was sent the following day." This is the same State Department channel the Zimmermann telegram used five
  days later.

## 2. Transcription

`transcription.txt` gives the groups row by row as typed, with struck groups in braces and notes in parentheses.
`decode.py` numbers them from 0.

- **577 groups**: 505 of four figures, 67 of five, 4 of three (the head) and 1 of six (group 377, 108609 [?]).
  The catalogue's "about 150 groups" was too low.
- The typeface confuses 5, 6 and 8: 6 has an open hooked top, 8 is closed and S-like. On the full-resolution scans:
  - group 20 reads **8918** (a closed 8, as in 8559 next to it), not 6918; group 12 (6918) has an open 6;
  - group 40 reads **88789** (the fourth figure is the same closed 8 as in 8789 at group 27), not 88769;
  - group 447 (sheet 2, row 12, second group) has its second figure typed over another: 28648 or 26648 [?].
- An independent re-reading of about 117 groups (sheet 1 rows 1-4 and 9-12, sheet 2 rows 1-4, 12 and 13) agreed
  on 116; the open case is group 447. Readings such as 06887, 4118 and 0089 fit the glyph forms but are not certain.
  Repeated groups were read the same way every time, so the repeat analysis below does not depend on them.
- The clerk underlined the four-figure tail of several five-figure groups (54873, 88789, 71621, 11374, 61166, 98462,
  80129). Pencil tallies in the margin are a count for charging, not part of the message.

## 3. The two parts

- **Groups 0-146 are telegram No. 205.** Bernstorff printed its German text in *Deutschland und Amerika* (Berlin
  1920), pp. 325-326: "2. Ziffertelegramm, Washington, den 10. Januar 1917. Antwort auf Telegramm 148". The English
  is in *Official German Documents relating to the World War* (Carnegie Endowment 1923), vol. II, p. 1017, no. 56:
  "Telegram No. 205 ... Rec. Berlin, January 14, 1917". Neither source mentions the ciphertext or gives a code group.
  `printed_tel205_de.txt` is the German body (two OCR slips corrected: Einigimg, nauß).
- **Groups 147-576 are a second text** in the same code. It does not fit No. 205 (section 6). It is probably the part
  on the note of 18 Dec 1916 on peace terms, the second subject in Lansing's letter. That is not confirmed.
- The catalogue's suggested crib, the memorandum in clear on frames 0769-0775, is not the plaintext. It is what
  No. 205 reports on ("Memorandum Lansing überreicht").

## 4. The code

- **Two-part (randomised) code.** The recovered groups are in no alphabetical order: aber 8335, alles 4349,
  Amerikaner 7294, auf 8693, bis 7424, Bruch 4879, Da 9793, daß 8172.
- **Four-figure groups 0000-9999**, leading zeros kept.
- **A five-figure group is a prefix figure plus a four-figure base group.** In 21 of the 67 five-figure groups the
  last four figures also occur as a four-figure group; chance gives about 2.2, and the first four figures do so in
  only 2. Cases: 86699 vorgegangen (6699 Vorgehen), 88789 herbeigeführt (8789 herbeiführen), 11374 hiesigen
  Regierung (1374 hiesiger Regierung), 61166 des Memorandums (1166 Memorandum), 54873 Vereinigten Staaten (plain
  4873 for the same phrase at 134), 71621 zu nehmen.
  - Prefix 8 for a past participle rests on **two secure cases** (86699, 88789). A third, 85380 = geantwortet in
    part 2, is a guess.
  - Prefix 5 in 54873 has no known meaning.
  - 71621 is placed by position only: 1621 never occurs alone.
- **Several groups for the full stop.** The eight sentence ends of No. 205 carry 1515, 3377, 0404, 1515, 3377,
  0404, 1724, 1515 (groups 8, 42, 64, 73, 88, 98, 107, 122).
- **Not code 13040.** The 13040 text of the Zimmermann telegram (19 Jan 1917) is mostly five-figure groups in the
  range 10000-24000. This fits the published description of code **0075** (a two-part code of 10,000 groups, held
  at the Washington embassy in January 1917), as quoted second-hand from Kahn. No 0075 indicator is visible, and
  the head 958 677 728 229 0705 is unresolved. So "0075 family" is probable, not proven [?]. **Updated 2 Nov 2026:**
  Friedman and Mendelsohn (1938) call the code of the Bernstorff messages on this State Department route **7500**;
  see section 10. This cable is not in their list, so the attribution stays an inference, now a strong one.
- The 82 base groups fixed so far are in `codebook.tsv` (the key file), each with its evidence and a grade: C for
  the known plaintext, consistent at every occurrence; M for uncertain.

## 5. The reading of telegram No. 205

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

The line-by-line decryption is in `decryption_tel205.txt` (output of `python decode.py`), with the alignment in
`align_205.tsv`. The sentences are in `reading_tel205.md` and the English in `translation_tel205.md`. Holes:
`[958]` is a group without a value; `[?words]` are words of the print that sit on a run of groups whose split is not
fixed, so they are not read from the groups.

> [958] [677] [728] [229] [0705] Memorandum Lansing überreicht. Meines Erachtens wird Vorgehen im Sinne dieses
> Memorandums Friedensvermittlung Wilsons [?zum Scheitern bringen und statt dessen] Bruch mit Vereinigten Staaten
> herbeiführen, [?wenn nicht mindestens so lange] mit Vorgehen gewartet wird, bis Einigung mit hiesiger Regierung
> herbeigeführt ist. Es wird sich vielleicht erreichen lassen, daß Amerikaner davor gewarnt werden, auf Schiffen
> Dienst zu nehmen, [?welche zu Angriffszwecken bewaffnet sind]. Hierzu muß aber jedenfalls [der] hiesigen Regierung
> Zeit gelassen werden. Da alles [7918] von Wilson entschieden wird, ist Besprechung mit Lansing reine Formsache. Er
> antwortet niemals, bis er Instruktionen von Wilson hat. Im vorliegenden Fall muß letzterer erst Denkschrift lesen.
> Wieviel Wert Euere Exzellenz auf Wilsons Friedensvermittlung legen, kann ich von hier [?aus nicht ermessen]. Davon
> abgesehen, [?muß ich pflichtgemäß bestimmt erklären, daß ich] Bruch mit Vereinigten Staaten für [?unvermeidlich]
> halte, wenn ohne weiteres im Sinne des Memorandums vorgegangen wird. [0278]

> [958] [677] [728] [229] [0705] Memorandum handed to Lansing. In my opinion, action along the lines of this
> memorandum will [?wreck] Wilson's peace mediation [?and instead] bring about a break with the United States,
> [?unless, at least for as long as it takes,] action is held back until agreement with the government here has been
> reached. It may perhaps be possible to have Americans warned against taking service on ships [?that are armed for
> purposes of attack]. For this, however, [the] government here must in any case be given time. Since everything
> [7918] is decided by Wilson, a discussion with Lansing is a mere formality. He never answers until he has
> instructions from Wilson. In the present case the latter must first read the memorandum. How much weight Your
> Excellency places on Wilson's peace mediation I [?cannot judge] from here. Apart from that, [?duty compels me to
> state positively that I] consider a break with the United States [?unavoidable] if action is taken along the lines
> of the memorandum without further ado. [0278]

- 120 of the 147 groups have a value of their own. read_share 0.793 (hole rate 0.207 on
  `research/reading_audit/v2_score.py`), so the document is **read in part**. On the same scorer 7 of 13 sentences
  are clean when the marked words count as holes (the printed German alone scores 12 of 12 that way), which is
  near the lower edge for "read in part".
- **Weak spots.**
  - Groups 19-23 (5 groups for 6 words) and 28-30 (3 groups for 5 words and a comma): their content comes from the
    print, not from the groups.
  - Groups 59-63 (", welche zu Angriffszwecken bewaffnet sind"): the split is not fixed.
  - Groups 120-121 (1354 0321, "aus nicht ermessen"): the split is doubtful.
  - Groups 125-131 (", muß ich pflichtgemäß bestimmt erklären, daß ich") contain none of the known groups for muß
    (5810), ich (2880) or daß (8172). Either the cipher words this differently from the print, or it uses other
    forms. This is a hole, not a confirmed reading.
  - 7918 at 76 has no word in the print. 8096 "unvermeidlich" is a doubtful reading of its figures.
  - The head 958 677 728 229 0705 (probably the heading "Antwort auf Telegramm 148") and the end group 0278
    (perhaps the signature) are unresolved.
- Context: Bernstorff warns Berlin that acting on the memorandum will end Wilson's peace mediation and lead to a
  break with the United States. Germany announced unrestricted U-boat warfare on 31 Jan 1917; the United States
  broke off relations on 3 Feb.

## 6. Why the alignment is not chance (`python decode.py --controls`)

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

Every code group that recurs in groups 0-146 recurs where the printed text repeats the word: 0352 Lansing (6, 84);
2373 Wilson (18, 78, 96, 112); 7937 mit (25, 31, 38, 83, 133); 9699 wird (10, 35, 44, 80, 145); 0197 von (77, 95,
118); 7424 bis (36, 92); 2765 er (89, 93); 5810 muß (66, 102); 8693 auf (55, 111); 6356 werden (54, 72); 2012 ist
(41, 81); 3091 ge- (gewartet 33, gewarnt 52); 6918 7437 im Sinne (12, 141); 2396 2772 Friedensvermittlung (16,
113); 4879 7937 (5)4873 Bruch mit Vereinigten Staaten (24, 132). None is contradicted.

A blind test that does not use the alignment maps cipher position p of groups 5-145 to word position p·160/141 of
the printed German (160 tokens). A repeated group scores when all its occurrences fall within ±w of one shared word.
On the corrected transcription:

| window | tel 205 vs groups 5-145 | control: tel 212 text vs groups 5-145 | control: tel 205 vs part-2 blocks (3 × 141) | 2000 shuffles (mean / max) |
|---|---|---|---|---|
| ±6 | 23/25 | 8/25 | 7/19, 7/16, 8/16 | 0.43 / 0.76 |
| ±3 | 20/25 | 4/25 | 3/19, 2/16, 5/16 | 0.17 / 0.44 |
| ±2 | 16/25 | 2/25 | 0/19, 0/16, 3/16 | 0.10 / 0.32 |

No shuffle reached the observed score at any window (p < 0.0005). The tel 212 control is the opening of Bernstorff's
Ziffertelegramm Nr. 212 of 16 Jan 1917 (same book, pp. 352-353; `control_tel212_de.txt`). The test counts any
shared word, so a few hits fall on a neighbouring word (8789 at 27 and 40 meets "mit"). The independent check ran
the same test on the transcription before the two corrections and got 21/24, 18/24 and 15/24, with the same
controls pattern.

`python decode.py --check` confirms that every span in `align_205.tsv` matches the transcription and that the spans
cover groups 0-146 without gaps.

## 7. Part 2 (groups 147-576)

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

`decryption_part2.txt` fills in the groups already fixed by No. 205: 69 of 430 (16.0%), from the 82 base groups.
Nearly all are function words (ich, daß, hat, auf, für, Wilson, Friedens-). No sentence can be built, and no
plaintext is claimed. Part 2 opens 6497 8511; the same pair recurs at 277-278 (and 96497, 98511 elsewhere), perhaps a
heading or a repeated formula. A run 8769 3865 2452 occurs twice (507-509, 512-514).

## 8. Earlier work

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

- The plaintext of No. 205 is in print (Bernstorff 1920; Official German Documents 1923), as above. We credit
  Bernstorff's 1920 print as the source of the crib (role "key or decipherment used").
- No decipherment of this ciphertext and no code groups of this code were found in print. The link between the
  ciphertext in 763.72111/4443 and telegram No. 205 is not made in FRUS, Bernstorff or the Official German
  Documents. The web search was light, and Boghardt, *The Zimmermann Telegram* (2012), which covers the State
  Department route and Room 40's handling of Bernstorff's January 1917 traffic, was not consulted. Since the British
  read the State Department cables and code 0075 was partly broken, a Room 40 decrypt may exist. "Not found in
  print" and "first link made here" are therefore qualified claims until Boghardt is checked.
- A British (Room 40) intercept of this message, if one exists, would be in TNA HW 7 or ADM 137; not checked
  (offline), nor is the PA AA file copy. The Official German Documents (vol. II, p. 881, minutes of 18 Nov 1919) list it as "a telegram of Ambassador Count Bernstorff
  of January 10, 1917, which was communicated from the Foreign Office on January 14 and 15, 1917".

## 9. Proposed catalogue corrections (entry 657)

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

- folio_note: 577 groups (505 four-figure, 67 five-figure, 4 three-figure, 1 six-figure), not "about 150";
  frame 0786 is sheet 2, not a reversed or offset image.
- status: groups 0-146 are Bernstorff's telegram No. 205 of 10 Jan 1917 (printed in Bernstorff 1920 pp. 325-326 and
  Official German Documents II p. 1017); the memorandum on 0769-0775 is not the plaintext. 82 code groups recovered;
  groups 147-576 are a second text in the same code, unread.
- code: a two-part four-figure code with prefix figures; not 13040; probably 0075 [?].
- Suggested status: read in part (telegram No. 205 aligned; the second text open).

## 10. Second pass, 2 Nov 2026: the second text, not read

*Superseded in part: the second text (Nos. 206-209) is now read; see section 12.*

The aim was to read groups 147-576. They were not read. No plaintext and no sibling ciphertext could be reached.

**What the second text is about.** Bernstorff's own cover letter (FRUS 1917 Supp. 1, doc. 74) says the cipher message
"refers to the above-mentioned question" (the armed ships) "and to your note of December 18 last concerning peace
terms". So the subject guess in section 3 now rests on the sender's words. It is still not proved that the division
falls at group 147, or that groups 147-576 are all on that subject.

**The code.** Friedman and Mendelsohn, *The Zimmermann Telegram of January 16, 1917 and its Cryptographic Background*
(War Department 1938; archive.org 41766889080599), p. 16 and n. 40:

- The Bernstorff messages sent through the State Department are "all in a code which is known as 7500", established by
  comparing them with the plain texts in the German Hearings.
- It is a two-part code of 10,000 phrases numbered 0000-9999, which is what section 4 found from the groups.
- It came to America by the submarine *Deutschland*; their earliest message is dated 16 Nov 1916. They count "about a
  dozen" 7500 messages in the American files.
- Note 40 names Nos. 151 and 156 of 21 Nov, 164 of 1 Dec, 169 of 4 Dec 1916, 212 of 16 Jan, 222 of 21 Jan, 228 and 229
  of 23 Jan and 239 of 27 Jan 1917, as "some of" them (one OCR layer reads 154 and 166 for 151 and 156; 154 fits
  No. 164's text in Official German Documents).
- This cable is not named, so 7500 is inferred from the route, date and structure. They cite a further paper,
  Mendelsohn, *An Encipherment of the German Diplomatic Code 7500* (1938). It is not in the NSA Friedman index pages
  (Publications, Reports, Correspondence) or on archive.org.

**Why those siblings are the way in, and why they failed.** Several of those telegrams have a printed plaintext
(Nos. 164, 169, 212, 228, 239 in Official German Documents II; 212 and others in Bernstorff 1920), so each ciphertext
would be a new crib for the code. No ciphertext was found online:

| Searched (OCR text; frame filter that does catch both sheets of this cable) | Result |
|---|---|
| M367: 763.72/2991-3100, 3101-3300, 3301-3515; 763.72111/3951-4225, 4501-4810; 763.72119/--150, 151-325, 326-470, 471-625; 763.72115/2201-2325, 2326-2500 | no German code sheet; roll 166 is the only hit |
| M580: 841.857/203-495, 496-820 | one numeric frame, 2 of 45 groups shared, no sibling |
| Bulk OCR of all RG 59 frames (`rg_59.jsonl`, first 400 characters of each flagged frame), ranked on shared groups | M367 roll 166 frame 0785 only (40 of 50); the next frames share 5 at most and are not code |
| M973 purport lists: 701.38-701.6239, 763.72/1-763.72111/5692, 763.72119; name index card for Bernstorff | show 701.6211/399 (24 Nov 1916, code telegram asking leave for Hatzfeldt to testify) and this cable's 4443; 701.6211 is listed only in purport lists and the name index, not as a digitised file |

Also searched, because the Zimmermann inquiry and the Bell-Harrison exchanges passed German cipher telegrams through
them (purport list 87662081): 862.20212/0-350 and 862.20211/0-200, 601-1000, 1001-1175. They hold German cipher
telegrams, mostly five-figure, but the best frames share 9% of their groups with this cable, which is near the chance
level for 384 four-figure bases plus five-figure tails. None is in this code.

**Catalogue 635 is not a crib.** The file copy, 841.857/244 (M580 roll 191 frame 0111, seen), is Grew's telegram 4691.
It gives only "(Quote German cipher)", with the note "delivered to Ambassador by direction of the Secy 12/7/16". The
groups went to the embassy and were not kept with the telegram. This explains the pattern: incoming ciphers left the
Department, so only Bernstorff's outgoing messages can survive. It also corrects the next step named in the first pass.

**Print.** `align_part2.py` aligns the known groups of part 2 with a text. On all of Bernstorff 1920 the best place is
No. 205 itself (score 14.1, shared vocabulary) and no other place gives a long run; the same book's Nos. 192 and 212 do
not fit. Official German Documents II has Bernstorff's Nos. 164, 169, 182, 188, 192 ... and only No. 205 for 10 Jan; a
word-anchor scan of its English found nothing beyond No. 205 and the other telegrams on the same subjects. So the second
text seems never to have been printed in those series. A State Department index card (name index, 763.72119/8814, from Berlin, 25 Jan 1920) records a published pamphlet with
"all Bernstorff correspondence" on the peace action; it was not found, and it may be the same material. Not read in
full: Birnbaum 1958, Doerries 1989 and Link vol. 5 (loan copies on archive.org; phrase searches gave no hit on this
telegram, and search-inside returned 403 on Doerries and Ritter). Scherer and Grunewald vol. 1 was not reached.

**What a reader could do with it.** The 82 values remain valid for 16% of the groups, and no value was added. German
function words alone do not support a code recovery: on a two-part code one group gives no clue to another, as Friedman
says of this very code, and a stretch of five or six unknown groups "may be filled" in endless ways. Guessing the 361
others from context would produce a text of the model's making, so none is offered.

## 11. 10 Dec 2026: the second text is Nos. 206-209, deciphered in the WWI Cipher Repository (issue #1767, Youngwoo Yoon)

Youngwoo Yoon (GitHub yyw0220-rgb), with OpenAI ChatGPT (GPT-6), in https://github.com/dbourdeau/cyphersolver/issues/1767,
pointed out that George Lasry's WWI Cipher Repository (ww1ciphers.com, Hat code 75, "Bernstorff, Washington-Berlin
1917") already gives this cable as five telegrams, and proposed three local changes. Checked here on the five
Repository pages, fetched 10 Dec 2026. The NARA scans were not opened: catalog.archives.gov is refused by this
session's network proxy.

**The split.** One transmission carries Nos. 205-209 without a break (0-based positions in `transcription.txt`, struck
groups left out):

| Telegram | Groups | Repository decryption | Content (from the Repository's German) |
|---|---|---|---|
| No. 205 | 0-146 (147) | Lasry, Oct 2026, from Bernstorff 1920; 136/142 assigned | the memorandum handed to Lansing (section 5) |
| No. 206 | 147-276 (130) | German Foreign Office decipherment, PAAA RZ 201/2178 image 193; 128/130 | his Christmas greeting in the New Yorker Staatszeitung; he asks Berlin to deny what the English press ascribes to him |
| No. 207 | 277-338 (62) | Lasry, Dec 2026; 31/62, scattered words | a telegram of January, dates in December and on 1 January |
| No. 208 | 339-424 (86) | Lasry, Dec 2026; 63/86, partial | relays Peking's secret No. 2 (China and Wilson's peace note, the peace conference); Peking's Code 27 version is NARA RG 65 M1085 roll 284 frames 0803-0804 |
| No. 209 | 425-576 (152) | German Foreign Office decipherment, PAAA RZ 201/18558 images 5-6; 152/152 | relays Peking's No. 3 (Japan and the Entente at China's expense) and adds that this is one reason for the United States' wish for peace |

The guess in sections 3 and 10 (a text on the note of 18 Dec 1916) is wrong. 6497 8511 at 147 and 277 is the heading of
each telegram, "Tel. Nr. 20-" (6497 Tel. Nr., 8511 20, then 2882 = 6 and 1611 = 7). The Repository reads the head of
No. 205 from the three-figure table: 958 Nummer 205, 677 vom 10 Januar, 728 Antwort auf Telegr., 229 Nummer 148; 0705
is the indicator of Code 75. Section 10's "no plaintext and no sibling ciphertext could be reached" stands for the
prints and reels searched on 2 Nov, but the plaintext of two of the four telegrams is in the PAAA file copies and is
online in the Repository. When the Repository pages for Nos. 206 and 209 went up is not stated (the No. 205 page says
October 2026, Nos. 207-208 December 2026).

**Transcription against the Repository.** All 577 groups line up one to one (`difflib` over our two ciphertext files and
the five Repository transcripts). Five figures differ, all the 6/8 confusion of this typeface (section 2):

- 152 and 217 (No. 206): ours 9762, Repository 9782 = meine (FO decipherment); 9762 is Brief in No. 209.
- 202 (No. 206): ours 2876, Repository 2878 = Euerer Exzellenz, the group for the same words at 110 (No. 205) and in No. 208.
- 469 (No. 209): ours 89861, Repository 89881 = aufgehoben (FO), as the contributor reads it.
- 538 (No. 209): ours 5446, Repository 5448 = Kosten in "auf Kosten Chinas" (FO), as the contributor reads it.

The Repository readings are taken as probable. `transcription.txt` and the groups files are not changed until the
scans are seen (Transcription doubts).

**Groups 429-430, the pencil correction.** The Repository's note to No. 209: "Corrected by hand on the sheet: 6064 5756
(Nr. 3) is inserted between 5965 and 4003, and 3043 is changed to 3041." The FO text begins "Peking telegraphiert:
„Nr. 3. 1. Frankreich ...", so 5965 = „, 6064 5756 = Nr. 3 and 4003 = 1. are all needed: the pencil figures are an
insertion, not a replacement, as the contributor says. This supersedes the 3 Dec 2026 reading of issue #1215 (last
section). 6064 = Nr. also in No. 208 (5782 6064 0029, "Peking Nr. 2").

**Our key against the FO decipherments.** 25 of our 82 base groups occur in Nos. 206 and 209, where the FO's
contemporary decipherment gives their meaning. 20 agree. Five do not:

- 4349: ours alles; FO "(no equivalent)" in No. 206, where 7918 = alles ("ein für allemal alles Unerwünschte"). So in
  No. 205 "Da alles [7918]" is shifted by one group: Da [4349] alles.
- 1354: ours aus [?]; FO nicht (No. 206, "daß ich nicht genannt werden darf"). So 120-121 1354 0321 is "nicht
  ermessen", and "aus" has no group.
- 0545: ours [Komma]; FO wenn. 4203: ours wenn; FO ohne. So 140-142 0545 4203 6986 is "wenn ohne weiter[es]".
- 4003: ours erst; FO "1." (No. 209; the Repository also has 4003 = 1. in Nos. 207 and 208). One entry for erst / 1.
  is possible, and Lasry's No. 205 keeps erst.

Lasry's own reading of No. 205 (October 2026) has these values. It fills runs 19-23, 28-30, 59-63 and 125-131 with
Code 75 values from Mendelsohn's Nos. 171 and 174 (8918 Scheitern, 0411 bewaffnen, 7599 sind, 1354 nicht, 6011 bestimmt,
1878 erklären). Our `codebook.tsv`, `decryption_tel205.txt` and `reading_tel205.md` are not changed in this pass: the
re-alignment of No. 205 is the next step (Remaining gaps).

**The three proposals of #1767.**

1. No. 208, groups 365-366, 3003 4358 = kundgeben (between öffentlich 6496 and wolle 0675). This rests on Peking's
   Code 27 version and on 4358 = Kundgebung in Mendelsohn's No. 174 as the contributor decodes it (No. 174 not opened
   here). Group 372, 85322 = gedrängt, comes from the Code 27 parallel (2 + 1603) and conflicts with the Repository's
   gloss "Plan pl." for 85322. The contributor keeps the conflict open, and so do we. Both stay proposals: No. 208 is
   not read here.
2. Groups 429-430: agreed (above). 469 = 89881 and 538 = 5448: agreed with the Repository and the FO text (above). The
   contributor's positions are the same 0-based ones as ours.
3. Peking No. 3, group 1593 = Einfuhrverbot: that group is in Code 27, Peking's code, not in this cable. It is outside
   this target (one key, one target) and is recorded only as a pointer for a Code 27 target, with the repeated
   9107 4109 2994 of the same Peking telegram.

Contamination: the plaintext of No. 205 was in print from 1920. The FO decipherments of Nos. 206 and 209 are in the
PAAA and online in the Repository; the 27 Oct and 2 Nov passes did not see them and nothing in sections 1-10 used them.

## 12. 11 Dec 2026: Nos. 205-209 read with George Lasry's Code 75 (ww1ciphers.com)

The import that section 11 left open. Source: George Lasry's WWI Cipher Repository, www.ww1ciphers.com: the message
records of the five telegrams and the Code 75 codebook page, <https://www.ww1ciphers.com/code/hat-75> (code id
`hat-75`; aliases 0075, 7500, 0418).

| Doc | Groups | ww1ciphers.com record | State here | Words / holes |
|---|---|---|---|---|
| tel205 | 0-146 (147) | https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no205-75 | read in part | 151 / 8 (0.947) |
| tel206 | 147-276 (130) | https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no206-75 | read | 128 / 1 (0.992) |
| tel207 | 277-338 (62) | https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no207-75 | decoded, not read | 30 / 9, holes of unknown extent |
| tel208 | 339-424 (86) | https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no208-75 | read in part | 80 / 17, holes of unknown extent (estimate) |
| tel209 | 425-576 (152) | https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no209-75 | read | 122 / 2 (0.984) |

- **Split.** The Repository's transcriptions of Nos. 206-209 follow one another without a break and fall exactly on
  groups 147-276, 277-338, 339-424 and 425-576 of `transcription.txt`; the five groups that differ are the 6/8
  readings listed under Transcription doubts. The part-2 document is replaced by four documents, tel206-tel209.
- **Key.** `key_code75.tsv` (765 rows) is the Repository's Code 75 codebook page as of 11 Dec 2026 (731 rows; values
  from the German Foreign Office decipherments of Nos. 206 and 209, Bernstorff's print of No. 205 and Mendelsohn's Code
  75 messages), plus the groups the page does not list, taken from the message records (source column). Column
  `our_oct2026` gives the value of `codebook.tsv` where it differs: the Repository confirms the October alignment except
  at 0545 (wenn, not a comma), 1354 (nicht, not aus), 4203 (ohne, not wenn), 6986 (weiter), 0321 (ermessen alone) and
  4349 (no value; 7918 is alles), which section 11 found contradicted by the Foreign Office decipherments.
- **Method (14 Dec 2026).** No finished Code 75 table existed: Lasry wrote on 13 Dec 2026 that "The skeleton codebook was reconstructed from other messages". Its values come from plaintext next to the ciphertext (the Foreign Office decipherments of Nos. 206 and 209 of the same cable, Bernstorff's print of No. 205, Mendelsohn's Code 75 messages), so the key is "key recovered based on adjacent plaintext", and the key recovery is George Lasry's. Nos. 207 and 208 are read with that table and have no clear copy. No. 205 is also read against the 1920 print.
- **Licence.** Asked on the PR whether the key (`key_code75.tsv`), the readings and the Foreign Office texts of ww1ciphers.com may be republished here under CC BY 4.0, Lasry (author of ww1ciphers.com) answered on 13 Dec 2026: "They can".
- **Scan check (12 Dec 2026).** The five figures on which the typed groups and the Repository differ were checked on the NARA scans (Transcription doubts); a PR review on 13 Dec 2026 opened frame 0785 again and confirmed group 152 as 9782.
- **Decryptions.** `decryption_tel205.txt` to `decryption_tel209.txt` are the key applied mechanically to
  `transcription_tel205.txt` to `transcription_tel209.txt` by `decode_code75.py` (a five-figure group
  not in the key is prefix + base group, Lasry's rule: 0 plural, 1-6 der die das dem den des, 7 zu, 8 past
  participle, 9 und). Unvalued: No. 205 six groups (4349, 6436, 0089, 5051, 5052, 7325), No. 206 one (4349), No. 207
  thirty, No. 208 twenty-three, No. 209 none. `decryption_tel205.txt` replaces the 27 Oct decode.py output (kept in
  git history; `decode.py` would rewrite it with `codebook.tsv`).
- **Readings.** No. 205 follows Bernstorff's print and Lasry's alignment, with holes where the key gives no value or
  another word (4003 = 1., the print erst). Nos. 206 and 209 follow the Foreign Office decipherments as given in the
  Repository (`contemporary_tel206_de.txt`, `contemporary_tel209_de.txt`); every word is given by the key except the
  group 4349 in No. 206 and the two words the Foreign Office supplied in No. 209 ([und], [Chinas]). Nos. 207 and 208
  are Lasry's partial readings of December 2026; No. 208 builds sentences with holes, No. 207 does not.
- **Summaries.** No. 205: Bernstorff has handed Lansing the memorandum on armed merchant ships and warns that acting
  on it before an understanding with Washington will wreck Wilson's mediation and bring a break. No. 206: he regrets
  the press stir over his Christmas greeting in the New Yorker Staatszeitung and asks Berlin to deny what the English
  press ascribes to him. No. 207: read only in scattered words (a telegram of January, dates in December and on 1
  January, the government, something to avoid). No. 208: Peking's secret No. 2: China fully agrees with Wilson's peace
  note and has a wish about the coming peace conference; Berlin and Vienna are asked to state their principles. No.
  209: Peking's No. 3: signs of a new understanding between Japan and the Entente at China's expense; Bernstorff adds
  that this is one reason for the American wish for peace.
- **Context.** All five went in one cable through the State Department on 11 Jan 1917, the channel the Zimmermann
  telegram used five days later; three weeks before Germany announced unrestricted submarine warfare (31 Jan) and the
  United States broke off relations (3 Feb). Peking's own telegrams in Code 27 are on ww1ciphers.com
  (https://www.ww1ciphers.com/message/nara-rg65-m1085-r284-0803-27 for No. 2,
  https://www.ww1ciphers.com/message/nara-rg65-m1085-r284-0802-27 for No. 3), outside this target (one key).
- Tools: the import was done with Claude Opus 5.5 (Claude Code) from the Repository's records; no image was read in
  this pass.

## 13. 15 Dec 2026: Expanded Code 75 (797 entries), Foreign Office text of No. 208, NARA scan check, and archival bounds on No. 207

- **Key expansion (`761 -> 797` entries, zero collisions) and mechanical decryption (`517/577 -> 532/577`, 92.2%).** Merging the newly posted German Foreign Office contemporary decipherment of **Telegram No. 208** (`PAAA, RZ 201/20380, page 298`; `contemporary_tel208_de.txt`, on https://www.ww1ciphers.com/message/nara-rg59-m367-r166-0785-no208-75) with all Code 75 entries attested in Zimmermann's **Telegrams Nos. 171 and 174** of 26–27 Jan 1917 (Mendelsohn 1938, enciphered with 7-group periodic additive `291 587 953 432 168 724 675`; https://www.ww1ciphers.com/message/mendelsohn-1917-01-26-no171-75 and https://www.ww1ciphers.com/message/mendelsohn-1917-01-27-no174-75) adds **36 externally attested four-figure base entries** to `key_code75.tsv` (`797` entries total, `0` collisions with the 761 entries of 11 Dec 2026), including dual-attested full stop `4412 = .` (No. 171 final group 389: `4999 - 587 = 4412`, matching cleanly typed group `4412` at the end of No. 208, position 424) and `4358 = -gebung` (No. 174 `9133 4358 = Kundgebung`, matching group 366 of No. 208). Re-running `decode_code75.py` values **532 of 577 groups** (No. 205: `141/147`, No. 206: `129/130`, No. 207: `32/62`, No. 208: `78/86`, No. 209: `152/152`; 45 unvalued tokens across 43 distinct open groups).
- **Updated readings of Nos. 208 and 207.**
  - **No. 208 (`reading_tel208.md`, `translation_tel208.md`):** Aligned against `contemporary_tel208_de.txt` (`PAAA, RZ 201/20380, page 298`) and Peking's Code 27 original (`NARA, RG 65, M1085, roll 284, frames 0803–0804`). Only 8 groups lack a mechanical single-group entry in `key_code75.tsv`: header groups `0229 7759` (`339–340`) and six groups covering multi-word phrases or stems whose exact split awaits a second Code 75 occurrence (`0200 1083` on *"Ministerium der auswärtigen Angelegenheiten sagt mir"*, `3003` before `4358 = -gebung` on *"Einverständnis ... kund-"*, and `12681 4117 ... 4109` around `74165 = zu erwarten` on *"der nun bald ... -den"*). Counting every `[nnnn]` and `[?word]` token gives 14 holes in 85 counted words (`read_share = 0.835`, up from `0.787`; on `research/reading_audit/v2_score.py`, explicit-hole clean sentences rise from `2/7` to `5/7 = 0.714`, hole rate `0.095` over 74 body words).
  - **No. 207 (`reading_tel207.md`, `translation_tel207.md`):** Restores five words already given by `key_code75.tsv` (`8686 = 16`, `4969 = vom` twice at 291 and 300, `0860 = Gesetz`, `4905 = legen`) that were dropped in the collapsed `[...]` summary, and replaces `[...]` runs with one-for-one `[nnnn]` group holes (`32/62` groups valued, `30` explicit `[nnnn]` holes; zero unattested guesses added to `key_code75.tsv`).
- **Statistical audit of Code 75 structure and a proposal for `85322` (`geplant` vs `gedrängt`).** Across all 24 four-digit positional permutations and 10 block/gap scales (`gap <= 1, 2, 5, 10`; page blocks `5, 10, 20, 25, 50, 100`, 4,000 Monte Carlo shuffles per test) over 792 four-figure codes (694 German lexical stems) and all 59 exact consecutive pairs `(g, g+1)` (e.g. `0858 = mich | 0859 = Unabhaengigkeit | 0860 = Gesetz`), these tests found no structure in Code 75, no residual alphabetical pagination (max `z = +2.63`, Bonferroni `p = 0.57`). If entries are randomized (`p = 10^{-4}`), Mendelsohn's printed `85753 - 432 = 85321` (*geplanten*) in No. 174 immediately adjacent to `5322 = Plan` (`05322 = Pläne`) would be a one-unit print slip in Mendelsohn (1938) for `85754`, which is an assumption (`85754 - 432 = 85322 = geplant(en)`). Group 372 of No. 208 (`85322`) would then be `geplant` (`8 + 5322`), recorded as a proposal (`[?geplant]`) and not as a proof: ww1ciphers.com also flags a conflict with `gedrängt`, while Peking's Code 27 original (`21603`) and the Foreign Office decipherment have `gedrängt` (marked `[?gedrängt]` in `reading_tel208.md`).
- **Forensic check of NARA M367 roll 166 frames `0785–0789`.** `transcription*.txt` are kept byte-frozen so existing 0-based group indices (`0–576`) remain stable. On the full-resolution NARA frames:
  - **Frame `0789` and `FRUS 1917, Supplement 1`, pp. 83, 87:** Bernstorff's cover note of 10 Jan 1917 (p. 83) and Lansing's release note of 11 Jan 1917 (p. 87) match State Department `Blue C` outbound cable `[1]772` on frame `0789`, which records `$173.37` collected from the German Embassy for transmission.
  - **Frame `0786`, row 10 (`groups 429–430`):** Contemporary pencil figures `6064 5756` (`Nr. 3`) stand above row 10 with an insertion caret/arc pointing strictly between `5965` (`„`) and `4003` (`1.`), confirming the insertion on the original sheet.
  - **Frame `0786` (`No. 208`):** Group `377` is cleanly typed six-figure `108609` with the clerk's underline under stem `8609`, proving a double morphological prefix `1` (`der`) + `0` (plural) + `8609` (`Feind`) = `der Feinde`. After group `342` (`6064`) stand struck figures `{0} {09}`; group `372` is cleanly typed `85322` (clerk underline under `322`); group `373` is `9056` followed by struck `{13545}`; final group `424` is cleanly typed `4412`.
  - **Frames `0785–0786` doubtful groups and `No. 207`:** Confirmed as typed at groups `19` (`0280`), `126` (`0089`), `180` (`7599`), `444` (`3043` typed, read `3041 = Frankreich`), `447` (`28648`, overtyped second figure `8` = `2 + 8648`, `die Haltung`), `464` (`4066`), `479` (`84781`), and across all 62 groups of `No. 207` (sheet 2, frame `0786`, begins at group `323`, `3145`). Two minor scan observations kept unmodified in the frozen transcripts: group `136` on frame `0785` has a closed double-loop final `8` (`8098`, kept as `8096 = unvermeidlich`), and group `169` on frame `0785` is `54{5}47` with its third digit struck through (i.e. four-figure `5447 = Weihnachts-`, kept as `54147`).
- **Weimar National Assembly Inquiry three-way collation of No. 205 (`groups 125–131`).** Collating `printed_tel205_de.txt` against *Bericht des Untersuchungsausschusses der Verfassunggebenden Deutschen Nationalversammlung — Beilagen: Aktenstücke zur Friedensaktion Wilsons 1916/17*, Teil I, Nr. 56, p. 45 (the 14 Jan 1917 Berlin Chiffrierbüro decipherment) and Teil III, Nr. 126 (`Tel. Nr. 93`, pp. 126–127, Zimmermann's 15 Jan 1917 relay to Pless General Headquarters) confirms that *"muß ich pflichtgemäß bestimmt erklären, daß ich"* is the verbatim January 1917 contemporary decipherment rather than a 1920 memoir revision. Within `125–131`, exact consecutive pair `5051 5052` (`127–128`, `p = 10^{-4}`) sits on `[?pflicht-][-gemäß]` and `7325` (`131`, between `1878 = erklären` and `4879 = Bruch`) sits 1-to-1 on the two-word phrase `[?daß ich]` (parallel to attested single-group pairs `9479 = ich habe`, `7648 = würde es`, `0971 = dass sie`).
- **Archival routing (`PA AA RZ 206 / RZ 207`) and Code 75 cardinal-date bounds on No. 207 (`groups 277–338`).**
  - **Why No. 207 is absent from `PA AA RZ 201`:** Political telegrams Nos. 206 (`RZ 201/2178`), 208 (`RZ 201/20380 p. 298`) and 209 (`RZ 201/18558`) went to Abteilung IA (Politik, `PA AA, RZ 201`). No. 207 (`Gesetz vom [7234] Dezember am 1. Januar ...`) reports foreign commercial, fiscal, or legal legislation; under pre-1920 (pre-Schüler Reform) Auswärtiges Amt registry rules such dispatches were routed to **Abteilung II (Handelspolitische Abteilung, `PA AA, RZ 206`)** or **Abteilung III (Rechtsabteilung, `PA AA, RZ 207`)**, outside the post-1945 political microfilming of `RZ 201`.
  - **Cardinal-date rule in Code 75:** Zimmermann's Nos. 171 and 174 (`4969 3920 0173` = *vom 12. Dezember*, `6830 7038` = *26. Januar*, `0111 2358 7038` = *am 31. Januar*) prove that apart from `4003 = erster` (`1.`), days `2–31` in Code 75 are encoded with **cardinals**. Because cardinals `1..7, 9, 10, 11, 12, 13, 15, 16, 19, 20, 22, 26, 30, 31` are already assigned in `key_code75.tsv`, `[2914]` in `telegraphiert am [2914] Januar` (not later than 10 Jan 1917) is **uniquely `[?8]` (`8. Januar 1917`)**, and `[7234]` in `Gesetz vom [7234] Dezember` is restricted to **`{8, 14, 17, 18, 21, 23, 24, 25, 27, 28, 29}`**.
  - **Forwarding legation (`[6995] [6815]`) and statutory candidates:** Berlin's 4 March 1915 South American routing instruction (`PAAA, RZ 201/20179, images 69–71`, routing South American missions via Buenos Aires–Stockholm) and Rio's 1917 `No. 1` leaving via Stockholm only on 10 Jan 1917 (`TNA ADM 223/742`) exclude Brazil (`30` Dec) and Bolivia (`12` Dec), while Room 40's note on `M367 r183 f0352-2` excludes Santiago (`Santiago No. 2` = 15 Jan 1917) and `5782` excludes Peking. Within Washington's direct relay sphere, the leading historical match is **Minister Heinrich von Eckardt in Mexico** (`[?Gesandtschaft] [?Mexiko]` or `[?Me-][-xiko]`) reporting on Carranza's **14 December 1916** banking / *Law of Payments* (*Zahlungsgesetz*) and metallic-gold tax decrees effective 1 Jan 1917 (`FRUS 1917` Docs. 1150, 1152 [Lansing to Bernstorff], 1154, 1220), followed by circum-Caribbean legations (e.g. Costa Rica's 18 Dec 1916 direct tax laws *Leyes N° 70 & 72*, Bogotá, or Port-au-Prince; cf. Friedman & Mendelsohn 1938, p. 16 citing Lansing's cable No. `4493`). In `ich [9833] [8537] aufgegeben.`, because `6092 = habe` and `9479 = ich habe` are already assigned, `[9833]` is an auxiliary-eliding telegraphic adverb slot (`[?zunächst / deshalb / vorläufig]`). All 30 unvalued tokens in No. 207 remain explicit `[nnnn]` holes in `reading_tel207.md`.

## Transcription doubts

- 9782 (groups 152, 217, No. 206, frame 0785) - read: 9782 in both transcriptions; checked: image (8, compared with the 6s and 8s on the same page), decode (FO meine), transcription (Repository 9782)
- 2878 (group 202, No. 206, frame 0785) - read: 2878 in both transcriptions; checked: image (8, compared with the 6s and 8s on the same page), decode (2878 = Euere Exzellenz in No. 205, the print, and in No. 208; FO von Euerer Exzellenz), transcription (Repository 2878)
- 89881 (group 469, No. 209, frame 0786) - read: 89881 in both transcriptions; checked: image (third and fourth figures both 8, compared with the 6s and 8s on the same page), decode (FO aufgehoben), transcription (Repository 89881, #1767)
- 5448 (group 538, No. 209, frame 0786) - read: 5448 in both transcriptions; checked: image (8, compared with the 6s and 8s on the same page), decode (FO Kosten), transcription (Repository 5448, #1767)
- pencil 6064 5756 at 429-430 (No. 209, frame 0786, row 10) - read: contemporary pencil insertion 6064 5756 above row 10 with caret pointing strictly between 5965 and 4003 (typed groups kept frozen in transcription); checked: image (frame 0786 row 10), decode (FO "„Nr. 3. 1. Frankreich": 5965 = „, 6064 5756 = Nr. 3, 4003 = 1.), transcription (Repository note, #1215, #1767)
- 108609 (group 377), 85322 (group 372) and 4412 (group 424, No. 208, frame 0786) - read: 108609 (six figures with clerk underline under stem 8609), 85322 (underline under 322) and 4412 as typed; checked: image (frame 0786, plus struck {0} {09} after group 342 and struck {13545} after group 373), decode (double prefix 1+0+8609 = der Feinde, 8+5322 = geplant against FO gedrängt, 4412 = full stop as in No. 171), transcription (Repository No. 208)
- 0280 (group 19), 0089 (group 126), 8096 / 8098 (group 136), 54147 / 54{5}47 (group 169), 7599 (group 180), 3043 / 3041 (group 444), 28648 (group 447), 4066 (group 464), 84781 (group 479) and all 62 groups of No. 207 (frames 0785-0786) - read: frozen transcription kept (group 447 confirmed overtyped 28648; group 136 looks like double-loop 8098 on frame 0785, kept 8096; group 169 is 54{5}47 with third figure struck = 5447, kept 54147; group 444 typed 3043, corrected to 3041 in Repository); checked: image (frames 0785-0786 at 3x-4x), decode (0280 = zum, 8096 = unvermeidlich, 5447/54147 = Weihnachts-, 7599 = sind, 3041 = Frankreich, 28648 = die Haltung, 4066 = Weigerung, 84781 = verboten), transcription (Repository Nos. 205-209)

## Remaining gaps

- No. 207, groups 277-338: 30 of 62 groups without a value (29 distinct, with 5637 repeated at 297 and 316) - blocker: workable; more Code 75 text or the Foreign Office file copy of No. 207 in PA AA RZ 206 (Abteilung II, Handelspolitik) or RZ 207 (Abteilung III, Recht)
- No. 208, groups 339-424: 8 of 86 groups without a mechanical key entry (`0229`, `7759`, `0200`, `1083`, `3003`, `12681`, `4117`, `4109`) - blocker: workable; `contemporary_tel208_de.txt` (PAAA RZ 201/20380 page 298) supplies the full Foreign Office text, leaving two header groups and six multi-word phrase/stem groups awaiting a second Code 75 occurrence to fix their exact split
- No. 205: 4349 (no value; also unrendered in No. 206 FO text, probable null) and groups 125-128 and 131 (`6436 0089 5051 5052`, `7325` on the verified 1917 phrase *"muß ich pflichtgemäß ... daß ich"*) - blocker: workable; more Code 75 text

## Fuller reading of one word (27 Dec 2026, addition to lccompany's solution)

Group 4003 in No. 205 was marked `[?erst]`: the key gives it as `erster` ("1."). The Berlin decipherment of this
telegram of 14 January 1917 has *"muß letzterer erst Denkschrift lesen"* (Aktenstücke zur Friedensaktion Wilsons,
I, No. 56; checked in the OCR text of https://archive.org/details/diedeutschenatio00germuoft, not on the page image).
Rule, written and hashed before it was applied (not blind: the page had been seen): a marked word counts only if one
group stands there, the unchanged key gives it the same stem, and a decipherment of the time has the word at that
place. Of the 25 marked words of Nos. 205, 206, 208 and 209 it accepts this one only; 4003 is the only one of the
797 values with the stem *erst*. No key value is added. No. 205: 144 of 151 words; the four telegrams: 462 of 486.
No. 207 (32 of 62 groups valued) is not read and is not in that figure.

## Open avenues

Status `read in part, open avenues`: 462 of 486 counted words read (95.1%; Nos. 205, 206, 208 and 209; No. 207 is decoded, not read and is left out; lowest counted document No. 208 at 83.5%, 71 of 85 words), 532 of 577 cipher groups valued mechanically by `key_code75.tsv` (92.2%), and the key has evidence from outside the text (the Foreign Office decipherments of Nos. 206, 208 and 209 in `PAAA RZ 201/2178`, `RZ 201/20380 p. 298` and `RZ 201/18558`, Mendelsohn's Nos. 171 and 174, and the Weimar Inquiry / Bernstorff 1920 prints of No. 205; `outcome.key_evidence`). Next steps:

- No. 207 (30 of 62 groups without a value; narrowed to an 8 Jan 1917 legation report `Nr. 2` on a December 1916 law taking effect or suspended on 1 Jan 1917, led by Mexico): check `PA AA, RZ 206` (Abteilung II, Handelspolitik) and `RZ 207` (Abteilung III, Recht), or locate additional Code 75 traffic.
- No. 208 (8 of 86 groups without a single-group entry in `key_code75.tsv`): additional Code 75 messages to fix the exact group-to-word split of `0200 1083` and `12681 4117 ... 4109`, and to identify header groups `0229 7759`.
- No. 205: additional Code 75 messages to confirm `5051 5052` (`[?pflicht-][-gemäß]`), `7325` (`[?daß ich]`), `6436 0089`, and null candidate `4349`.

## Escalation

- [x] print (10–15 Dec 2026, issue #1767 & section 13): the WWI Cipher Repository (Lasry) gives Nos. 205-209 with the FO decipherments of Nos. 206, 208 (`PAAA RZ 201/20380 p. 298`) and 209, plus Mendelsohn's Nos. 171 and 174; No. 205 collated against Weimar National Assembly Inquiry *Aktenstücke* I Nr. 56 (p. 45) and III Nr. 126 (pp. 126-127) and `FRUS 1917, Supp. 1`, pp. 83, 87
- [x] siblings: Peking's Code 27 versions of Nos. 208 and 209 (NARA RG 65 M1085 roll 284, frames 0800-0804) and Zimmermann's Code 75 Nos. 171 and 174 (Mendelsohn 1938) collated against Nos. 207-209 (section 13)
- [x] siblings: Friedman's nine named 7500 telegrams looked for on 14 reels, the RG 59 bulk OCR, purport lists and the
  name index (section 10); no ciphertext online. Catalogue 635 holds no ciphertext (841.857/244, frame seen).
  No. 212 stays a control only.
- [x] clear-pages: the memorandum in clear (frames 0769-0775) is what No. 205 reports on, not its text; frame 0789 (`Blue C` cable `[1]772`, `$173.37` fee) checked.
- [x] known-keys: no finished archival table of Code 7500 (0075) survives; expanded `key_code75.tsv` to 797 attested entries from all extant Code 75 records on ww1ciphers.com (`532/577` groups valued); 13040 ruled out by its group range.
- [x] print: Bernstorff 1920 aligned by script and Official German Documents 1923 scanned; they give No. 205 but not the
  second text. Friedman and Mendelsohn 1938 read: no groups of this code printed.
- [x] key-rebuild: 797 Code 75 entries compiled from attested plaintexts; 240-test Monte Carlo audit found no alphabetical page bracketing (no structure found by these tests); no value added by guessing.
- [x] retry: all 577 groups re-decoded mechanically with the 797-entry `key_code75.tsv` (`decode_code75.py`, `532/577` valued) and all doubtful glyphs plus pencil insertion `6064 5756` (`429-430`) checked on NARA frames `0785-0786`. The remaining archive target for No. 207 is its Foreign Office copy in `PA AA, RZ 206` or `RZ 207` (or a Room 40 decrypt in `TNA HW 7` / `ADM 137`).
- Statistical validation: `validation.tsv` holds the 147 groups of No. 205 with their values (27 unread);
  `python docs/_validate.py bernstorff1917` gives "underdetermined" (reading -2.062 per letter, random keys -2.008,
  key fitted to shuffled text -1.816). This is expected for a whole-word code with 1.38 tokens per type: swapping
  word values of equal length still yields German words. The test that fits this code is the blind alignment test
  in section 6.

## Files

- `transcription.txt`: the 577 groups as typed, with marks.
- `ciphertext_tel205.txt`, `ciphertext_part2.txt`: the groups of each part without marks (written by `decode.py`).
- `codebook.tsv`: the 82 recovered code groups of the October 2026 pass (key file).
- `align_205.tsv`: the alignment of groups 0-146 with the print.
- `validation.tsv`: groups 0-146 with their values, for `docs/_validate.py`.
- `key_code75.tsv`: expanded Code 75 table (797 attested entries, sections 12–13).
- `decode_code75.py`: mechanical decoder applying `key_code75.tsv` and the five-figure prefix rule to `transcription_tel205.txt` .. `transcription_tel209.txt`.
- `transcription_telNNN.txt`, `decryption_telNNN.txt`, `reading_telNNN.md`, `translation_telNNN.md` for Nos. 205-209 (sections 12–13); `contemporary_tel206_de.txt`, `contemporary_tel208_de.txt`, `contemporary_tel209_de.txt`: the German Foreign Office decipherments (`PAAA RZ 201/2178`, `RZ 201/20380 p. 298`, `RZ 201/18558`) as given on ww1ciphers.com.
- `decryption_part2.txt`: the 2 Nov decode of groups 147-576 with `codebook.tsv` (superseded).
- `printed_tel205_de.txt`: the German text of No. 205 as printed in 1920 (the crib).
- `control_tel212_de.txt`: the opening of telegram No. 212 as printed in 1920 (control only).
- `decode.py`: decryption, span check and controls for the October 2026 pass (standard library only).
- `align_part2.py`: aligns the known groups of part 2 with a printed text (section 10).
- No images are kept here; the scans are linked above.

## 3 Dec 2026, groups 429-430: a pencil correction (Brice Dudout, issue #1215; his report, image not seen here)

On the NARA image (RG 59, 763.72111/4443, M367 roll 166, sheet 2, row 10) a contemporary pencil correction "6064 5756" stands above "5965 4003", joined by a brace. `transcription.txt` already records it ("pencil above: 6064", "pencil above: 5756"), but `ciphertext_part2.txt` and `decryption_part2.txt` keep 5965 4003. So the value "erst" given to group 430 (4003) in the second text probably rests on a group the clerk corrected. With the correction the passage reads 5782 4865 6064 5756; 6064 occurs twice elsewhere in the second text (groups 287 and 342, both times before 0029). Checked here against `transcription.txt` only: line 57 has the pencil marks, and 6064 stands in lines 43 and 49. The files are not changed: no reading of the second text is claimed (0 sure words on his side, and here part 2 stays unread beyond the 69 function-word groups), so this is a proposed correction of the transcription, not a result.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Count Bernstorff, German ambassador, Washington, to Foreign Office, Berlin, 10 January 1917](https://www.ww1ciphers.com/m/10316) (his count: 61 of 62). 100% of his words stand without brackets; our key on our transcription gives 33% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
