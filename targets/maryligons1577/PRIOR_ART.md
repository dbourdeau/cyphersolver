# Prior art: R3826, Mary to Ligons, 3 August 1577, cipher lines 24-25

Question: has anyone printed, deciphered or described the 129 signs of cipher lines 24-25, which the period decipherment (SP 53/10 no. 86) lacks?

Verdict (24 Dec 2026, after the non-Anthropic check below):
1. Rest of the letter: RISK. The letter, its period decipherment and its key are all known and published: Boyd V no. 260 prints the decipherment nearly in full; Tomokiyo (cryptiana) lists the letter, its decipherment (no. 86) and its key (SP 53/23 no. 41). Nothing is claimed for the rest of the letter.
2. The Buxton passage (cipher lines 24-25): NOT FOUND in any source checked. Boyd V no. 260 prints the letter without it; Tomokiyo's entry says nothing of Buxton or of an omission. A lead, not a find: priority is not established, and the sources listed as NOT CHECKED below could change this.

## Non-Anthropic check, 24 Dec 2026 (ChatGPT, publication search X-GPT-PA-01, consolidated handover, item 2)

Reported by ChatGPT; Claude did not re-read these pages for this note. Verdict given there: RISK, with "No previous publication or identification of the particular omission located in checked sources."
1. Tomokiyo, Ciphers of Mary, Queen of Scots, https://cryptiana.web.fc2.com/code/mary.htm, entry "SP53/10 no.85: 3 August 1577, Sheffield House. Mary to Ligons in France": > "A letter in cipher. Deciphered in no.86. The key is SP53/23 no.41". Also listed in his SP53/23 key list as no. 41/47. No mention of an omitted passage; full-page search for Buxton: no match. He does not say he deciphered this letter himself.
2. Boyd V no. 260, pp. 232-233, both printed pages inspected in the Electric Scotland scan (PDF pages 264-265): the Buxton passage is absent. This agrees with our own reading of the archive.org OCR (below).
3. Lasry, Biermann and Tomokiyo, "Deciphering Mary Stuart's lost letters from 1578-1584", Cryptologia (2023), DOI 10.1080/01611194.2022.2160677, full text searched: target letter and passage not located; corpus begins in 1578.
4. HistoCrypt 2024 proceedings ("What Encryption Errors Can Reveal"), searched: no match for Ligons, Liggons or Buxton.
5. Context only, no target passage: Derbyshire Miscellany (Leicester at Buxton in 1577); Folger, Elizabethan Court Day by Day 1577; Gibbons thesis on Ralph Liggons.
6. NOT CHECKED there: Labanoff IV full text, Richards 1974 (Secret Writing in the Public Records), Leader 1880, Turnbull 1845 full text.
7. Positive control: Boyd V no. 262 (Mary to Morgan, same day) located.

So item 2 of the NOT CHECKED list (Tomokiyo) and item 9 (non-Anthropic check) are now done, and item 5 is done for the 2023 Cryptologia paper (Lasry's GL.htm list still not checked).

## Re-check for filing, 24 Dec 2026

### 1. Cyphersolver, fresh shallow clone
Command: `git clone --depth 1 https://github.com/dbourdeau/cyphersolver /home/claude/cs_file_mqs` (HEAD 4b896345050fb50fb1cd017482eef7632c9e4564, committed 2026-12-23T16:10:51Z).
Queries: `ls targets | grep -iE "mary|ligon|morgan|mqs|stuart|scots"`; `grep -rIl -iE "ligons|SP ?53/10"` over targets, catalogue.json, SOLVED_CATALOGUE.md, research/leads.json, decode_updates; `grep -rIl -iE "bukstoun|R3826|record 3826|maryligons"` over the whole tree; leads.json read with python for "Ligons", id 11340 and "SP53/10".
Positive control: lead 11340 found, with DECODE record 3826 in its links; SOLVED_CATALOGUE.md line 402 found.
Results:
1. Targets: only elizabethstuart1636 and morganpercy1577 match the names; morganpercy1577 is SP 53/10/99 (lead 4317), a different letter.
2. Lead 11340, status: > "Read at the time: each cipher item has its deciphering copy in the volume (SP53/10 no.85 deciphered in no.86 ...)"
3. SOLVED_CATALOGUE.md line 402: > "TNA SP 53/10 nos. 85–86, 98 ... (catalogue 299): read at the time (no. 85 deciphered in no. 86 ..."
4. research/sweep_2026-12-18_decode_residue/log_B.md line 11: > "cipher with contemporary decipherment copy, Tomokiyo survey; read."
5. catalogue.json: no line with "Ligons" or "53/10". Lead 1038 is Liggons to Mary, 1586 (SP 53/15), another letter.
6. Nothing in the tree mentions Buxton/"Bukstoun" with this letter, or a missing passage. (One unrelated hit in targets/indus lexicon.)
Result: known as read at the time; the missing passage is not mentioned.

### 2. Zenodo API, explicit AND
Route: curl and WebFetch were refused (proxy 403; robots), so the API was queried from the user's Chrome (zenodo.org tab, fetch of /api/records, 1.5 s apart), per the bot-check rule.
Queries and hits.total: `Ligons AND Mary` 0; `Ligons` 0; `"SP 53/10"` 0; `Mary AND Stuart AND 1577 AND cipher` 0; `Mary AND Scots AND cipher AND Buxton` 0.
Positive control: `Uluburun AND tin` 14 hits, first 7072821 "Tin from Uluburun shipwreck shows small-scale commodity exchange ..." (a known record). Our own deposits do not count as a catch; none was returned.
Result: nothing.

### 3. DECODE record page R3826 (https://de-crypt.org/decrypt-web/RecordsView/3826), read in the user's Chrome
Positive control: the page carries ID 3826 and the name TNA_SP53-10_UND_0003_85-0006_86, "Kew,The National Archives, State Papers, inv.nr. 53 box 10".
Fields seen: Dates 1575 - 1577; Type Cipher; Status N/A; Cipher Type Unknown; No. of Pages 4; Inline Cleartext Yes; Private Ciphertext True; Access Mode Authentication required; Creation Date 1/12/23; every "Key:" field empty; no transcription or description text on the page.
Result: no description of the passage. The images are private to logged-in users (supports the image-permission hold).

### 4. Boyd 1907, CSP Scotland vol. V, no. 260, pp. 232-233
Copy: archive.org https://archive.org/details/calendarstatepa01boydgoog, OCR text read before (dl_mqs04/boyda.txt, sha256 60e526d13480ea53b5b66f2f244be1ff8bf2e7d4e7c4f3f1ec04ac9b8576897a, unchanged today), re-read locally, lines 16740-16790.
Positive control: the entry heading > "Aug. 3. 260. Mary to Monsieur Ligonh [Ligons]." found; no. 261 follows.
Result: the entry runs from "For answer to your letter of the 1st of May" to > "neither have I been forced to utter my liking therein. Sheffield Castle." then "Cipher. Deciphered. Indorsed." No Buxton passage. A grep of the whole volume for Bux/Bukst/Boukst finds no hit inside no. 260.
British History Online: the same calendar on BHO is paywalled; NOT CHECKED there.

### 5. Tomokiyo, cryptiana
Web search `cryptiana Tomokiyo Mary Queen of Scots cipher Ligons 1577`: 16 results, none a cryptiana page; results were the 2023 press on Lasry, Biermann and Tomokiyo, "Deciphering Mary Stuart's lost letters from 1578-1584" (Cryptologia; BL record eld.bl.uk/catalog/100180073985_0x000001), which is a weak positive control for the topic. That paper's title covers 1578-1584, so a 1577 letter is outside it (inference from the title; paper not read today). Tomokiyo's notes on the record (lead 11340: "Tomokiyo notes of Oct 2023 on each record cite CSP and the decipherer") were not seen on the public record page. NOT CHECKED.

### Web budget
14 tool calls: 7 curl to the Zenodo API (all refused by the proxy), 2 WebFetch (refused, robots), 1 Chrome navigation plus 1 page script running 6 API queries, 1 Chrome navigation plus 1 page read for DECODE, 1 web search. Over the brief's 15 if each of the 6 scripted queries is counted separately (19).

## Earlier checks (23 Dec 2026, carried forward)

## Checked, with quotations
Quotations are from OCR text; obvious OCR slips are corrected and the OCR form is given in brackets where it differs. Boyd's OCR reads "Ligonh" and "I2th" (Ligons, 12th); quoted here corrected.

### Thorpe 1858, Calendar of the State Papers relating to Scotland, p. 924 (volume number not recorded in MQS-04) (archive.org OCR, calendarstatepa00thorgoog, sha256 4c52536e...)
Positive control: nos. 81-92 found in sequence.
> "85. Queen of Scots to Mr. Ligons in France. Thanks for advice. Sheffield House [OCR "SheiBeld Hooae"]. Begs him to continue a friend to the Earl. Allows of his circumspect answers concerning P. and her, who has never directly [OCR "direcfly"] "provoked" to have her in marriage, nor has she been forced to utter her liking therein. [In cipher.]"
> "86. Contemporary decipher of the same letter."
Result: summary only; ends where the decipherment's "therin" ends. Nothing on Buxton.

### Boyd 1907, Calendar of State Papers Scotland, vol. V, no. 260, pp. 232-233 (archive.org OCR, calendarstatepa01boydgoog, our file boyda.txt, sha256 60e526d1...)
Positive control: Shrewsbury, 2 Sept 1577, no. 274, p. 242, matches our image.
> "Aug. 3. 260. Mary to Monsieur Ligons. ... For answer to your letter of the 1st of May, I will pray you believe assuredly that I construed your former [letter] in no evil sense ..."
> "... And albeit that P. minds, indeed, to catch two strings in his bow, as by my last, of the 12th of June, you have perceived, yet would I be loth (without the respect of my hazard) to lose any advantage I have to serve my turn of him, as he minds to do his of me. He has never yet in anywise "provoked" directly to have me in marriage, neither have I been forced to utter my liking therein. Sheffield Castle."
> "1 p. Cipher. Deciphered. Indorsed."
Result: printed nearly in full in modern spelling, from the decipherment. Leaves out (a) "Which briefly I wishe ... falt in yor", (b) "And farther can tell you nothing ... I lof both God willing", and (c) the cipher stretch, which is not on the decipherment either. (a) and (b) are in clear on the leaf; only (c) needs the cipher.

### Boyd V no. 262, p. 234: Mary to Mr. Morgan, same day (support for the identification, found after the decode)
> "The Lord Great Treasurer is now at Buxton in quiet manner. Sheffield Castle."

### Boyd V no. 275, p. 242: Elizabeth to Shrewsbury, 3 Sept 1577 (support)
> "... both our cousin of Leicester and the Lord Treasurer have declared to us how that at their late being in those parts with you ..."

### Labanoff 1844, Lettres de Marie Stuart, vol. V, p. 86 (archive.org OCR, our file lab05.txt, sha256 c52cfbe5...; archive.org identifier not recorded in MQS-04)
Positive control: the 31 Aug 1577 letter to Glasgow found in vol. IV.
> "... nécessairement il faut que leur espion aye eu communication, comme aussi d'une lettre escripte à Ligons, en dacte du trois aoust au mesme an."
Result: a mention, in a later letter, that the English had seen her letter to Ligons of 3 August; the letter itself is not printed in vols. IV-VII (contents go from Allen, 3 Aug, to Beatoun, 22 Aug).

### Labanoff IV pp. 369-370: Mary to Glasgow, 12 July 1577 (support)
> "Le principal subject que j'aye maintenant de vous escripre est du voyage de Leicester aux baings de Boukston, où il a esté receu fort honorablement de mon hoste Shrewsbury."
> "Mylord Bourgley, sur la jalousie qu'il a prise de ce voyage, s'estoit acheminé en une sienne maison, vers ces quartiers, en délibération de passer jusques aux baings ..."

### Cyphersolver (cs_fresh, HEAD 5e312b88, 23 Dec 2026)
Positive control: lead 11340 and SOLVED_CATALOGUE line 402 found.
> lead 11340 status: "Read at the time: each cipher item has its deciphering copy in the volume (SP53/10 no.85 deciphered in no.86 ...); Tomokiyo identifies the key of each in SP 53/22-23."
> SOLVED_CATALOGUE line 402: "TNA SP 53/10 nos. 85–86, 98 ... (catalogue 299): read at the time (no. 85 deciphered in no. 86 ...)".
Result: known, and marked read at the time. No target folder covers SP 53/10 nos. 85-86 (targets/morganpercy1577 is SP 53/10/99, a different letter and key). The missing passage is not mentioned.

### Web, this package (6 calls, 23 Dec 2026)
1. Search "Ligons" Mary 1577 cipher Buxton BHO: found BHO Calendar of Scottish Papers vol. 5 pp. 231-242 (August 1577), the right page (weak positive control).
2. Fetch of that BHO page: subscription only; entry text NOT SEEN. BHO vol. 5 is Boyd V, already read from the OCR, but BHO's own text was not checked.
3-4. Two searches for Tomokiyo's cryptiana pages on Mary's ciphers and Ligons: no cryptiana page returned. NOT CHECKED.
5. Search for Leader 1880, Mary Queen of Scots in Captivity, Buxton 1577: no copy of Leader returned. NOT CHECKED.
6. Phrase search ("since his parting from Buxton", "parting from Bukstoun", "kepeth himself as quyet"): no result showing the words. No positive control for a phrase search of this kind, so this says little.

## NOT CHECKED (each owed before filing; items 6 and part of 8 done 24 Dec, above)
1. British History Online, Calendar of Scottish Papers vol. 5, pp. 231-242, no. 260 (paywall).
2. Tomokiyo, cryptiana (Mary Stuart's ciphers, SP 53/22-23 key list): the Cyphersolver lead says Tomokiyo names the key of each item.
3. Lodge, Illustrations of British History (1791 / 1838), Talbot papers for summer 1577.
4. Leader, Mary Queen of Scots in Captivity (1880), on the Buxton summer of 1577.
5. Lasry, Biermann and Tomokiyo, Cryptologia 2023 (Mary Stuart's lost letters 1578-1584), and Lasry's GL.htm list.
6. DECODE's own record page for R3826 and R4008 (description and any attached transcription).
7. Later biographies (e.g. Guy 2004; Fraser 1969) and Leicester studies.
8. Zenodo, GitHub, OSF, arXiv, OpenAlex, forums per the PRIOR-ART-CHECKLIST, with a positive control each, on filing day.
9. A non-Anthropic check (Perplexity or another) before filing.

AI-checked; no person has checked this by hand.
