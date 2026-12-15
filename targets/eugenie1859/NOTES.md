# Napoleon III / Empress Eugénie (both directions) → Empress Eugénie / Napoleon III (both directions), June 1859, BnF NAF 11355 — Emperor–Empress code

Status: no write-up of our own (result by George Lasry, presented on docs/eugenie1859.html; his full report text extracted 24 Oct 2026)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (NAF 11355 — Emperor–Empress code): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

**22 Oct 2026, reading audit** (George Lasry's test): the token table of ff. 9r, 15r, 17r, 18r, taken in order, builds French sentences, and the three report excerpts (ff. 19r, 35r, 27r) read; both are *excerpts* of Lasry's reading, whose full text is not in the repository. Krajcovic's corrections file is *not prose*. fraction_read 0.841 (Lasry's identified elements) -> about 0.31, what the repository shows.

Earlier status (before the 22 Oct 2026 reading audit): no write-up of our own (result by George Lasry, presented on docs/eugenie1859.html)

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## Verification by Jozef Krajčovič (issue #39, 16 Oct 2026)

Jozef Krajčovič (GitHub kjfriedo) re-read f9r, f15r, f17r and f18r by hand, then applied Lasry's key; he says
plainly this is not a ciphertext-only re-solution. Crib and control pages f19r, f27r, f29r, f30r, f35r; negative
control f21r-v (headed Emperor to the War Ministry: values above the Emperor-Empress range, no French under this
key, so a different nomenclator). Agreements, for example f15r 1155 1113 660 1244 199 *sans résistance*, f18r 195
1265 563 608 888 *Castiglione*, f27r/f30r 1333 30 785 1342 *va à merveille*.

Proposed corrections to the token transcription (not applied here; the transcription and key are Lasry's, and the
list goes to him): f9r 1143 -> 1193 (501 419 1193 = expr-[419]-sion, so 419 = es); f18r 1268 -> 1265 (1265 = ti,
also in fa-ti-gue); f15r 1115 -> 1155; f17r 839 -> 889 and 353 -> 355; provisional f9r 1200 = sort (*en sortant
avec le roi*). He would keep f17r 1325 = une. His package (token streams, a verification script, page locators) is
attached to the issue.

He also pointed out that the page said "Extent: complete" against 9 of 11 cipher pages deciphered; the profile class
was corrected to read in part on 21 Oct 2026.

## Lasry's answer to the proposed corrections (22 Oct 2026)

George Lasry checked each proposal against his final transcription and key (10 Oct 2026) and against the Gallica
images of f9r and f17r. No change to his transcription or key follows. His token streams for the four pages are in
`lasry_tokens_f9_f15_f17_f18.tsv` (code, value, confidence, as in his working files).

- Already in his transcription: f9r 1193 = sion, f18r 1265 = ti, f15r 1155 = sans, f17r 889 = ons and 355 = der.
  The values these were to replace (1143, 1268, 1115, 839, 353) are not in his transcription or his key.
- f9r *expr-es-sion* is 501 **459** 1193, not 419. The middle digit is the scribe's long ʃ-shaped 5, as in 515,
  54 and 598 on the same page. 459 = es also sits in the alphabetical run 453 er, 457 er, 459 es, 462 esp; 419
  would fall before 425 em.
- f9r *en sortant avec le roi* is 432 **1210** 85 126 708 1132; 1210 = sort is in his key. The image shows 1210
  twice, in the struck-out first line and in the clean line. Not 1200.
- f17r line 2 begins **151**, not 751: the first stroke is the hooked 1 of 1232 on the line, not the barred 7 of
  753 and 708. His key has 151 = bataille (between 142 bai and 160 bien), so the passage reads *nous espérons une
  bataille sur Chiese*. That keeps 1325 = une, as Krajčovič suggested, and removes the anomaly of *une main*.
- f17r ends 237 **868** (*Min-ci-o*), not 808 (808 = mon in his key).
- Other differences in the token streams: f9r line 4 (ink blot) has 751? 717? 515 in his reading against ?51 773
  518; f15r, in the unread tail, 925 and 656 against 935 and 616 (not re-checked against the image); the header
  numbers 753 (f15r) and 1098 (f17r) are outside his cipher streams; 329 is his marked code 329z.
- He agrees that f21r-v uses a different nomenclator.
- 2 Dec 2026, Brice Dudout (issue #1157) [contributor's report, not checked here]: Jimmy Apples' key also fails on f. 21r (Brescia, 20 June 1859, Emperor to War, no. 1108): groups above 1396 (1422, 1515 twice, 1559, 1572), 11 of 78 groups with an entry, the most frequent group 141 (9 times) falls between *avons* and *bai*, and none of the code-E function words occurs (de 323, la 702, le 708, que 1040, vous 1385). This agrees with Lasry's control above, with the second key; f. 16 is probably the same other code, not tested. Recorded as a one-line note (decision by Daniel Bourdeau, 3 Dec 2026); no reading, key, count or class change.
- Checked here (22 Oct 2026) against his TSV: 1193, 1265, 1155, 889, 355, 459 = es, 1210 = sort, 151 = bataille and
  868 = o all occur on the folios he names; 1143, 1268, 1115, 839, 353, 419, 1200, 751 and 808 do not. The images
  were not re-checked here.

## His metadata

- Report status: 15/15 pages transcribed; 9/11 cipher pages deciphered; 2 more in part
- Ciphertext-only: Yes
- Sender: Napoleon III / Empress Eugénie (both directions)
- Recipient: Empress Eugénie / Napoleon III (both directions)
- Date: June 1859
- Key: 233 codes, 12 letter signs, 220 in nomenclature, 1 separator
- Ciphertext: 440 elements, 370 identified (84.1%); 4 assumed readings; 50 ?
- Contents: Napoleon III’s policy toward the Pope, his criticism of diplomatic speculation, and reports from the Italian campaign; private family news exchanged with Empress Eugénie.
- Method category (our classification): key recovered from ciphertext-only; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
NAF 11355 — Emperor–Empress code
Contents: Napoleon III’s policy toward the Pope, his criticism of diplomatic speculation, and reports from the
Italian campaign; private family news exchanged with Empress Eugénie.
15/15 pages transcribed; 9/11 cipher pages deciphered; 2 more in part
Ciphertext-only: Yes
Sender: Napoleon III / Empress Eugénie (both directions)
Recipient: Empress Eugénie / Napoleon III (both directions)
Year: June 1859
Key: 233 codes, 12 letter signs, 220 in nomenclature, 1 separator
Ciphertext: 440 elements, 370 identified (84.1%); 4 assumed readings; 50 ?
Literal plaintext: f35r: L’ennemi s’est retiré cette nuit. — One ciphered sentence only; fatigue passage not
printed. · L’Écho saumurois, 28 June 1859, p. 1 ·
Gallica ff3r–5r
Gallica f9r
Gallica ff14r–15r
Gallica ff17r–19r
Gallica f27r
Gallica ff29r–30r
Gallica ff32r–35r

Excerpt and Translation
Excerpt
f19r — the Pope and diplomacy
Je suis bien peiné au milieu de mes travaux d’avoir à répondre à toutes les sotte[s] suppositions de
la diplomatie. Je maintiens le pape à Rome avec mon armée. Je ne me mêle en rien du reste de
ses États.
Translation
I am very distressed, amid my work, to have to answer all the foolish suppositions of diplomacy. I keep the
Pope in Rome with my army. I do not interfere in any way with the rest of his States.

Excerpt
f35r — the battle and the Austrian emperor’s room
Impossible de donner des détails sur la bataille d’hier. Tout [le] monde était mort de fatigue. L’ennemi
s’est retiré cette nuit. J’ignore le nombre précis de canons, de drapeaux et de prisonniers. J’ai couché
cette nuit dans la chambre où l’Empereur d’Autriche a déjeuné hier matin. Niel est nommé Maréchal. La
bataille prendra le nom de Solférino.
Translation
It is impossible to give details of yesterday’s battle. Everyone was dead tired; the enemy withdrew during the
night. I do not know the exact number of cannon, flags and prisoners. I slept last night in the room where the
Emperor of Austria had breakfast yesterday morning. Niel has been appointed Marshal. The battle will be
named Solferino.

Excerpt
f27r — Eugénie’s message
Je suis désolée de vous avoir fait de la peine, ce n’était? pas mon intention. Ne vous inquiétez
pas du petit, il va à merveille. J’écris aujourd’hui par la poste.
Translation
I am sorry to have caused you sorrow; that was not? my intention. Do not worry about the little one; he is
doing wonderfully. I am writing today by post.
```

## Links

- <https://archives.ville-saumur.fr/_depot_amsaumur/_depot_arko/fonds/echo_saumurois/pdf/1859/FRAC049328_ECHSAU_1859_06_28.pdf>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f11.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f23.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f33.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f39.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f57.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f61.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f67.item>

## Images

- `lasry_p027_2.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p026_1.png, p028_3.png, p029_4.png, p030_5.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b52517729k/f67.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f32r = Solferino telegram "Cavriana 24 juin 1859, Empereur a Imperatrice", clear text + code "941 325 274 1155 / 163 1142 1162"; his key gives 274=connais, 163=ble, 1142=s (fragmentary, no excerpt covers this run); f19r/f35r excerpts not image-checked
- Verdict: **partly confirmed** (method key recovered from ciphertext-only, extent partial). The check is a sample, not a re-solution.
- Notes: 84.1% identified, 50 ?; 2 cipher pages only in part. Telegrams of 1859 were partly printed in the press (he cites L Echo saumurois 28 June 1859) - external plaintext available for f35r.

## 23 Oct 2026: verification 3 (explicit-hole score)

The v3 sweep scored the Lasry-tokens entry on `lasry_tokens_f9_f15_f17_f18.tsv` itself (one value per row; 0.0): the
entry had no reading file. Lasry's values are now divided into words per folio in
`texts/eugenie1859_f9_f18_reading.md` (letters no value carries bracketed, his "?" tokens as [?]): 0.625 explicit-hole
(5/8 sentence windows), plain 0.5, the unknown words being the place names. ff. 9r, 17r, 18r and the first sentence
of 15r hold; the end of 15r is a run of tokens without values. Keeps read, barely.

## Verification 5, 23 Oct 2026

Plain-bar check (French 1859). `texts/eugenie1859_f9_f18_reading.md`: plain 0.5, explicit 0.625; two of the failing
windows fail only on place names (Chiese, Mincio, Lonato, Castiglion), the real hole is the unvalued run at the end of
f. 15r. Keeps read. The report-excerpt file had been scored with its English and page furniture (plain 0.488); the
French excerpts alone are now `texts/eugenie1859_lasry_excerpts_reading.md`, plain 1.0; keeps read.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.982 (v10_relabel.measure), deciphered passages 0.948 (bare ? counted as unread). His status: 15/15 pages transcribed; 9/11 cipher pages deciphered; 2 more in part. Outcome: read in part.

## Lasry's update: f. 15r read, codebook revised (30 Oct 2026)

George Lasry sent a new version of his report, in French (`lasry/report/08_naf-11355-emperorempress-code_fr.pdf`,
made with the help of Claude Opus 5.5). It starts with the partial reconstruction of the codebook, then gives each
folio cropped to the telegram sheet, its decryption with the enciphered parts in bold, and a note on its context.

- f. 15r, the run left without values, now reads: 677 1074 310 925 357 381 708 81 1099 123 495 656 257 914 439 =
  *Je re-cueille partout des do-lé-ances relatives aux exact-ions commises par l'ennemi.* Each new value falls in
  the alphabetical order of the codebook between its neighbours (310 cueille between 297 cou and 318 dans, 925
  partout between 916 parait and 926 pas, 381 do between 379 dites and 398 du, 81 ances between 65 al and 85 ant,
  1099 relatives between 1094 regard and 1109 répond, 123 aux between 122 aut and 124 av, 495 exact between 494 ex
  and 501 expr, 656 ions between 649 intention and 660 is, 257 commises between 255 comment and 262 compensé).
- f. 15r: the group transcribed 981 is 381 on the image (981 would fall between 978 posi and 996 pre, where *do*
  cannot stand). `lasry_tokens_f9_f15_f17_f18.tsv` is updated.
- Eleven readings lose their question mark, each checked against the alphabetical order and the sense: 116 aura,
  151 bataille, 1232 sur, 233 402 1162 Chiese, 773 284 mécontents, 771 matérielle, 482 1074 étrangère, 357 886
  désolée, 1044 qui, 622 il a, and the marked codes 329z Autrichien and 1102z Sardaigne.
- Still uncertain: *dictature* in f. 19r needs 1216 = tu, which breaks the alphabetical order (1216 lies between
  1210 sort and 1226 sui); *Légations* and 980z *Piémont* in f. 19r; *officiers* in f. 29r.
- The multi-group header lines (f. 5r 865 442 163 824 204 543 225; 163 455, 163 723 on ff. 29r, 32r, 35r) are not
  deciphered: of the f. 5r line only 163 is in the codebook, and 163 opens all these lines, so they are probably a
  separate coded header.
- The codebook now has 242 groups (12 single letters). It is in `lasry_key.csv` (code, value; status read, uncertain
  or assumed) and, as a page image, in `lasry/report/images/key_1.png`. `lasry/report/readable.md` follows the new
  version; the first PDF is kept.

## Proposed sign corrections from blind shape checks (issue #1122): awaiting George Lasry

Brice Dudout (with Claude) checked doubtful signs of this reading on blind shape plates (29 and 30 Nov 2026, issue #1122):
one sign per question, thumbnail options taken elsewhere in the same hand with no value shown, rule and criteria hashed
before the thumbnails, three hidden controls per plate, all passed (the plates and hashes are with him, not in the
repository). **Decision by Daniel Bourdeau, 1 Dec 2026:** the proposals are recorded here as a re-reading log, **awaiting
George Lasry's yes or no**. George Lasry's own report (`lasry/report/readable.md`) is not edited, and no reading, key,
count or class here is changed until he answers. Recorded by Claude (AI agent) for Daniel Bourdeau; the shapes were not
looked at here. Credit, if used: "blind shape check, Brice Dudout, plate eugenie1859-2911 (plate 116) and eugenie1859-3011 (plate 151)".

| place | as transcribed | sign seen (blind) | proposed |
|---|---|---|---|
| f. 30r l. 5 | "768" | the last figure is a 3 (plate 151); the 29 Nov proposal "708 = le" (plate 116) is **withdrawn** by Brice Dudout | **703**: not in `lasry_key.csv` (702 la, 704 lai): a key gap |
| "162z" | 162 + an overwritten figure | the visible final state reads 3 (plate 151; under his pre-written rule this settles nothing) | 1623: not in the key, a key gap |
| f. 30r l. 4 | "565" (middle figure overwritten) | 555 confirmed | *général*, as read |
| f. 9r l. 3 | "?51" | 751 confirmed | *main*, as read |
| f. 9r l. 8 | "485" | as transcribed | a key gap, as recorded |

A third witness at the same places (added 2 Dec 2026, from Jimmy Apples' `apples/transcription.txt`, issue #1157; not
checked on the images): f. 30r, the group before 162z, Lasry's "768", is their `#708` (*le*), the reading Brice Dudout
proposed on 29 Nov and withdrew for 703 on 30 Nov; f. 30r "565" is their `#565`, left unread (Lasry and Brice: 555
*général*); f. 9r "?51" is their `#751` (*main*), as Brice confirms; f. 9r "485", a key gap for Lasry, is their `#485` =
*eurs* (FL-EURS, "fleurs"). It is passed to George Lasry with the #1122 questions.

Effect if accepted: no word is gained; 703 and 1623 are recorded as key gaps. Not settled: the other "z" groups (329z,
980z, 1047z, 1102z) may be worth a look on the images. Checked here: `lasry_key.csv` has 702 = la, 704 = lai, 708 = le,
no 703 and no code in the 1620s; 555 = général and 751 = main are there.

## Remaining gaps

- the cipher pages: unread groups between the deciphered runs - blocker: no-key-material; left as George Lasry marks them; no other plaintext known; Jimmy Apples' own decipherment (`apples/`, issue #1157) has 4 groups Lasry's key lacks (10z, 26z, 485, 882) and leaves 22 distinct groups unread, ten of them groups Lasry's key values; whether it fills any of his holes is for him to judge
- 2 of 11 cipher pages, deciphered in part: not transcribed or deciphered in full in Lasry's report - blocker: no-key-material; his report status says so; outside this project's work, no other key or plaintext known

## Escalation

- [x] siblings: neighbours belong to George Lasry's BnF survey; no sibling key found here
- [x] clear-pages: the report's pages and the manuscript on Gallica checked against his text; a second decipherment, Jimmy Apples' (published on X 5 Oct 2026, issue #1157), is in `apples/` and compared above
- [x] known-keys: Lasry's reconstructed key, shown on the page, and Jimmy Apples' key of 232 groups (`apples/key.tsv`), compared group by group (2 Dec 2026)
- [x] print: no edition of the unread passages found
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them

## Update 4 Nov 2026: PR #201 merged as submitted, with open points

George Lasry's PR #201 (French report, f15r read, codebook revised to 242 groups) was merged as submitted. Five questions
put to him on the PR on 31 Oct and 1 Nov were not answered by the time of the merge, and are open:
- The body says eleven readings lose their question mark; the list shows ten words plus 329z and 1102z.
- `readable.md` drops the f9r group line (432 1210 85 126 702 588 / 65 / 27) and the stray numbers 753, 1098, 302, 136 and 504.
- 1216 `tu` breaks the alphabetical order in `lasry_key.csv` (before 1222 `sub`); it stays uncertain.
- 163 is `ble` in the key but also opens the header lines on f5r, f29r, f32r and f35r; whether those are a separate coded header is not confirmed.
- The f15r sequence has no code for `l'` before `ennemi`, so the French reads "par ennemi": either `l'` is uncoded or a group is missing from the transcription.

Jozef Krajčovič's token streams for f7r, f10r, f11r and f12r (issue #194) are in `kjfriedo/`, not checked against the scan.

## Prince Napoléon dispatches: the f12 alignment checked (8 Nov 2026, issue #194)

Jozef Krajčovič's alignment of the 135 groups of f12r with the prince's own minute (400AP/118 n° 59) and his dictionary of 149 codes (`kjfriedo/`, PR #285) were checked as far as the project can: the four images that carry decipherments of f7, f10, f11 (as received in Florence) and the Emperor's reply of 11 June were read at the size shipped and every value the issue lists is written over the groups; the 15 groups of f12 whose code has a value on those decipherments agree with the alignment (all in meaning, 10 in exact wording); and 18 of the 23 repeated-code pairs of f12 fall on the same plaintext unit, against at most 2 for any shifted alignment or shuffle of the units (`kjfriedo/PROJECT_CHECK.md`). Not checked: the BnF transcription of the groups against the scan (Gallica is not reachable), the tier B and C values, groups 87 to 97, 78 and 110. The Prince Napoléon key is **not** written up: it is a different key from Lasry's Emperor–Empress key and would be its own target, after the groups are compared with the scan and a stretch is held out.

## Prior art: Jimmy Apples' decipherment (X, 5 Oct 2026; issue #1157, 2 Dec 2026)

**Decision by Daniel Bourdeau, 2 Dec 2026:** Jimmy Apples' decipherment of code E is recorded as prior art, with its dates
beside George Lasry's: both decipherments, no ranking beyond the dates. Lasry's reading, key, counts and class are not
changed. His CC0 files are imported into `apples/` (`apples/PROVENANCE.md`) beside Lasry's, not in place of them. Recorded by
Claude (AI agent) for Daniel Bourdeau.

The GitHub account Jcode1956 filed issue #1157 (https://github.com/dbourdeau/cyphersolver/issues/1157, 2 Dec 2026, 05:17 UTC):
a decipherment of all twelve code-E telegrams of NAF 11355 from the Gallica images, "from the ciphertext alone", with GPT 6
Astra and Opus 5.5; key of 232 groups (68 confirmed, 149 probable, 15 tentative), 422 of 447 coded text tokens read (94.4%),
22 distinct groups unread; transcription, key, checker, output and a paper in the repository
https://github.com/Jcode1956/1859-Napoleon-Code-E (CC0). Credit asked for: "Jimmy Apples, with the help of GPT 6 Astra and a
little bit of help from Opus 5.5" (the repository README says "Anonymous").

**The dates.**
- Jimmy Apples: by the issue, published on X on 5 Oct 2026 (https://x.com/apples_jimmy/status/2106790735647539352). The post
  was not seen (x.com is blocked from this session). Its number decodes, by X's public ID scheme, to 4 Oct 2026, 16:57 UTC,
  which is 5 Oct, 03:57 at UTC+11, the offset of the repository's commits: consistent with the stated date, if the link is
  the post. The repository's two commits are dated 15 Oct 2026, 11:52 and 12:08 (+1100) (self-declared dates).
- By the issue, S. Tomokiyo recorded it on Cryptiana (a blog post of October 2026 and `GL.htm#SEC4`), crediting Jimmy Apples
  "with the English translation and the f15 gap-filling". Not seen: cryptiana.blogspot.com and cryptiana.web.fc2.com are
  blocked from this session.
- George Lasry: report "BnF cipher research" dated 10 Oct 2026, sent 13 Oct; revised version with f. 15r read and the
  codebook at 242 groups, 30 Oct 2026 (sections above).

**Contamination question.** On the dates as stated, Jimmy Apples' X post comes before Lasry's report, and his f. 15r reading
(in the repository commit of 15 Oct) before Lasry's 30 Oct revision of f. 15r; his f. 15r sentence "Je recueille partout des
doléances relatives aux exactions commises par l'ennemi" is word for word Lasry's 30 Oct reading of the same run. Whether
Lasry saw the X post, the repository or Tomokiyo's post before 10 Oct or 30 Oct is not known; he is to be asked (with the
#1122 questions). Until he answers, the outcome method stays as Lasry reports it ("Ciphertext-only: Yes"), and the profile
records that another decipherment was published online before his report.

**Comparison (2 Dec 2026, the project's own script on `lasry_key.csv` and `apples/key.tsv`).** 228 groups are in both keys
(Lasry 242, Apples 232). Setting accents, apostrophes and capitals aside, 211 have the same value and 17 differ; most of the 17
differ only in where a syllable is cut (197 cau/cause, 227 ch/che, 524 fleurs/fl, 1274 tions/tion, 457 er/ère, 476
Etats/éta, 704 lai/laient, 284 contents/content, 109 assé/as, 512 faut/faux, 1 un/une); the different words are 262
compensé/consolé, 849 noms/nominations, 941 personne/pertes, 1038 quand/prince, 1043 que les/quelques, 1210 sort/sortant
(Lasry's value first). 14 groups are only in Lasry's key (85, 103, 151, 163, 274, 555, 633, 666, 735, 1142, 1197, 1203, 1216,
1230) and 4 only in Apples' (10z and 26z full stops, 485 eurs, 882 officiers). Such an overlap is what two correct
decipherments of one code should give; it neither shows nor excludes a shared source. The readings differ where those groups
fall: f. 29r Lasry "Quand on est loin, il faut y regarder à deux fois", Apples "répond du prince. On est [735]"; f. 32r Lasry
"Personne de connaissance blessé", Apples "Pertes de [274] sans [163] [1142]-se"; f. 17r Lasry "une bataille sur Chiese"
(151 bataille, his 22 Oct answer), Apples' repository "une main sur Chiese" but the issue "[1325] [751] sur la Chiese". The
issue's note "f15 Lasry reads 981 where we read 310" mixes two groups: both read 310 *cueille*, and Lasry's own correction
was 981 to 381 *do*. The contributor's `check.py` was read, not run; its figures are his. Not checked on the images.

## 2 August 1870: code E in use in 1870 (Craig Vander Galien, 12 Dec 2026)

Contributed by Craig Vander Galien with AI tools (AI disclosure below). Files: `vandergalien/` (its README lists
them), the reading `texts/napoleon1870_0802_reading.md` and its translation `texts/napoleon1870_0802_en.md`.

**Result.** The 2 August draft fits the alphabetical code E used in 1859. The alignment gives seven probable values.

Jozef Krajčovič published the draft, its groups and their pairing with a clear copy in the same fonds
in [“Imperial code”, 27 November 2026](https://github.com/kjfriedo/fr-1870-ciphers/blob/a54d513a3f47c61c4e201ec12947c20e499d62ec/README.md#imperial-code-emperor--empress). He reads 781 for the sixth group.
The contribution here is the identification with code E and the syllable alignment using Bapst’s printed text.

**The document.** Archives nationales (Paris), Fonds Napoléon, 400AP/68, dossier 3 ("Dépêches diverses, août 1870"),
day folder "2 Août", microfilm frames DAFANCH97_MIC018002957 and ...2958
(https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_053754/c-abwtr6ykc--w5kuyaziezu7). Napoleon III's
own draft of a telegram from Metz to the Empress at Saint-Cloud, "Metz 2 Août 1870 3-55 soir", headed twice "Chiffre
spécial à traduire", with clerks' notes in the margin ("N° 712", "Remise 4-35"). It tells of the Prince Imperial's
baptism of fire at Saarbrücken and is in clear except one clause:

    Je saurai [tenir, struck out] 1255 658 30 / 1352 785 181 1265 708 / 705 549 552 qu'il convient.

The whole draft, with its struck-out words, is in `vandergalien/draft_1870-08-02_transcription.txt`; the groups alone
in `vandergalien/draft_1870-08-02_ciphertext.txt`. The images are not copied (their reuse is under the Archives
nationales' conditions); the frames are open in its online reading room.

**The clear text in print.** Germain Bapst, *Le maréchal Canrobert*, IV (Paris, Plon, 1909), p. 199, prints the
telegram in clear, ending "Nous t'embrassons tendrement. Je saurai tenir à Vimercati le langage qu'il convient."
(page image https://archive.org/download/lemarchalcanrobe04baps/page/n212.jpg); the same sentence, with "qui
convient", is in a 1906 volume on the Défense nationale and in *La Revue hebdomadaire* 1908. Bapst gives the hour as
5 h. 55; the address, the Saarbrücken account and the closing tie his text to this draft. None of these prints the
groups or names the code. Count Vimercati was at Metz with the draft treaty with Italy and Austria.

**Decryption** (`vandergalien/draft_1870-08-02_decryption.txt`, written by `vandergalien/check_draft_1870.py`):

| group | piece of the printed text | code E (lasry_key.csv / apples/key.tsv) | check |
|---:|---|---|---|
| 1255 | ten | not in either key | between 1249 te and 1261 tes |
| 658 | ir | not in either key | between 656 ions and 660 is |
| 30 | à | a (Lasry) / à (Apples) | same value |
| 1352 | vi | not in either key | between 1346 ver and 1376 vons |
| 785 | mer | mer | same value |
| 181 | ca | not in either key | between 179 c and 195 cas |
| 1265 | ti | ti | same value |
| 708 | le | le | same value |
| 705 | lan | not in either key | between 704 lai (Lasry, uncertain) / laient (Apples) and 708 le |
| 549 | ga | not in either key | between 548 g and 553 gen |
| 552 | ge | not in either key | between 548 g and 553 gen; after 549 ga, as it should be |

Reading: Je saurai **ten-ir à Vi-mer-ca-ti le lan-ga-ge** qu'il convient: "tenir à Vimercati le langage", the five
words of the printed text, no hole. The word struck out just before the groups, "tenir", is what the first two
groups say.

**What is added to the key** (`vandergalien/key_1870_additions.tsv`): 1255 ten, 658 ir, 1352 vi, 181 ca, 705 lan,
549 ga, 552 ge, each from this one occurrence, graded "derived (known plaintext, one occurrence)", to be treated as
probable, not confirmed. Four published values are found again in a second, later document: 30 à, 785 mer, 1265 ti,
708 le.

**Method.** Two parts in `profile.json`: the clause is "read from existing decipherment" (the printed clear text);
the seven values are "key recovered based on plaintext from external sources", that is a key extension from the
alignment of the groups with the printed text. The research lane (Claude Fable 5.2) says it read the clause from the
1859 key and the alphabetical places before it searched for the sentence in print; that order cannot be shown to a
reader, and the result does not rest on it: the check below uses the printed text as known plaintext.

**Checks** (`python3 targets/eugenie1859/vandergalien/check_draft_1870.py --check`; output in `check_expected.txt`):
- Every way of cutting the printed words "tenir à Vimercati le langage" into eleven pieces, one per group, tested
  against both published keys (the key's value where a key has the group, a strict alphabetical bracket in each key
  where it does not): one cut of 27,132 passes; with pieces allowed across word boundaries, the same one of 1,144,066.
- `python docs/_replay.py eugenie1859/vandergalien --check`: 5 of 5 words and 11 of 11 groups are the key's output.
  The replay covers the 1870 draft only, not the 1859 readings.
- Control: the other Napoleon III code in print, Daniel Tant's transcription of a two-part code of about 1865-67
  (ARCSI 377, and 382, a partial copy), gives unrelated words at these numbers (1255 résist..., 658 mal, 30 les,
  705 Il,s,se, 552 mou,r).
- The script also prints the chance that eleven numbers drawn independently and uniformly from 1 to 1396 would agree
  with the keys as well (6.6e-29). That figure holds only under those assumptions and is an illustration, not a
  calibrated probability that the identification is right.

**Limits** (from the review). The draft shows that code E was used for this telegram in August 1870. It does not show
that the whole book was unchanged since 1859, or that it was the only private code of the campaign. The seven new
values rest on one occurrence each. The lane went through 400AP/68 dossiers 1 to 3 on contact sheets and saw no other
piece in this code; a short run of numbers inside a clear telegram could have been missed.

**Open item, not a reading.** The printed "Dépêches de la cour" (*Papiers et correspondance de la famille
impériale*, I, 1870, no. 13, pp. 420-421) has the Empress to the Emperor, Paris, 7 August 1870, 2.25 p.m., with a
clause of thirteen groups its editors could not translate: 56, 924, 39, 413, 873, 281, 247, 540, 47, 899, 161, 897,
681. Same correspondents five days later and the same form (a clear telegram with one coded clause), and all thirteen
groups are inside 1 to 1396, so code E is a candidate. But only 681 has a published value ("je vous", uncertain in
both keys), and the places the other twelve take between known entries give no clause we can defend. Not read; the
key attribution is a lead only. More values of code E (the unread groups of the 1859 telegrams, any other 1870
telegram in this code) are what could test it.

**A different telegram on 7 August.** [AN AE/II/1958, image 1](https://commons.wikimedia.org/wiki/File:Télégramme,_demeuré_en_partie_chiffré,_de_Napoléon_III_à_l’impératrice_Eugénie_1_-_Archives_Nationales_-_AE-II-1958.jpg) goes from the Emperor at Metz
to the Empress in Paris. The open item above goes from the Empress to the Emperor and contains neither
658 nor 705. Krajčovič noted both numbers in AE/II/1958. On the image the first cipher run starts
`705 560 866` after “4 heures”. On the next line, towards the right, we read `658 340 767`.
Applying the proposed entries and both published code E tables gives `lan […] […]` and `ir […] […]`.
Neither table supplies the next two groups in either case. The first sequence does not repeat
`705 549 552` (*langage*), and 658 does not follow 1255 (*tenir*). The final group 2293 exceeds
the highest number in the published code E tables. The repetitions alone establish neither the code
nor the syllables. This is a check on two occurrences only. No reading is claimed for AE/II/1958.

**Credits.** Jozef Krajčovič published the document and the pairing. Craig Vander Galien transcribed the draft,
identified the clause with code E and proposed the seven values with AI assistance. Germain Bapst printed the
clear text. George Lasry and Jimmy Apples supplied the keys used for the alignment. The 1859 credits stand.

**AI disclosure.** Claude Fable 5.2 (Anthropic) ran the research lane: it searched the Archives nationales file,
transcribed the draft, made the alignment and searched for prior art. OpenAI GPT-6.2 Sol read the eleven
groups a second time, blind, and checked the alignment. Claude Opus 5.5
(Anthropic) made this folder: it checked the groups and the header again on the frames, wrote the check script and
the replay adapter, redid the prior-art search on 12 Dec 2026 (`vandergalien/PRIOR_ART.md`) and edited this NOTES
section and `profile.json`. OpenAI Codex checked the two frames against Krajčovič’s readings and tested the two recurrences. The review is by tools of the contributor's own toolchain and is not claimed as an
independent verification; no `reading_review` is written for the new text. Responsibility rests with Craig Vander
Galien.

## Transcription doubts

- 181 or 781 (2 Aug 1870, frame DAFANCH97_MIC018002958, second line, third group) - read: 181 for the alignment; checked: image, decode, transcription; Krajčovič reads 781. The first digit has a short horizontal stroke across a short slant, like the initial 1 of 1352 and the last 1 of 181. The 7s of 785 and 708 have much longer descending strokes. The shape alone leaves room for doubt. Only 181 admits *ca* in *Vi-mer-ca-ti*, between 179 *c* and 195 *cas*. In both keys 781 lies between 780 *men* and 783 *ment*. Replacing 181 with 781 leaves no passing cut.
- 1265 (2 Aug 1870 draft, AN 400AP/68 frame ...2958, second line of groups, fourth group) - read: 1265 (ti), not 1261; checked: image, decode, transcription; the last figure has the long descending stroke of every 5 in this hand (1255, 658, 1352, 785, 705, 549, 552), a blind second transcription (OpenAI GPT-6.2 Sol) also has 1265, and 1265 = ti is in both published keys where the printed text needs "ti".
- the other nine groups of the 2 Aug 1870 draft - read: as transcribed; checked: image, decode, transcription; read at full size, the same in the blind second transcription, none marked doubtful by either reader, and each agrees with the printed clear text under code E.
- the 1859 telegrams (NAF 11355; summarised here from "Proposed sign corrections from blind shape checks" above, not re-checked by this contribution) - read: as George Lasry's transcription (f. 30r "768", "162z", "565"; f. 9r "?51", "485"); checked: image, decode, transcription (Brice Dudout's blind shape plates 116 and 151; Jimmy Apples' transcription as a third witness); open, awaiting George Lasry's yes or no.
