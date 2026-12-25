# PRIOR ART: ferrara1486valentini (DECODE R1119, R1121; Cesare Valentini's cipher, Pozsony 1486), v1.0, 25 Dec 2026

Task FILE-FER-01. Checks made 25 Dec 2026 by Claude agents (Opus 5.5); the earlier checks of BRK-R1121 and CMP-FER-01 the same day are folded in and marked. Our own deposits never count as a catch. Each search had a positive control where the source allowed one.

## Verdict

1. **The readings are not new.** Both cipher passages survive in contemporary clear text, on slips of 1486 that are public on Vestigia (R1121: slip 46, Vestigia 4011, the decipherment pasted on its verso; R1119: no. 9a, Vestigia 1426, a contemporary clear text of the cipher passages; hand attributed to Giovanni Maria Parenti (Valentini's chancellor) by Kuffart, Verbum 23/2 (2022), App. II p. 325; a Ferrarese origin is not excluded (the hand resembles 20a, DF 294575-a); originals at ASMo not seen). Corrected 25 Dec 2026: the filed text called 9a a chancery decipherment made in Ferrara, which was an assumption (NOTES.md, Correction).
5. **Kuffart newness check (25 Dec 2026).** Ten works searched (Kuffart and Neumann 2021; Kuffart 2022, 2018, 2026, 2020, 2023 and two of 2024; W. Somogyi 2020; Kuffart 2014 by summary only; one 2024 chapter not reached): none prints slip 9a or uses the cipher content of DF 294499. Kuffart 2022 cites DF 294499 as unpublished (n. 39) and lists 9a as "cedola allegata" with no edition (App. II, p. 325). [sourced]
2. **The key is new, as far as these checks reach.** No sign-value table for Valentini's 1486 cipher was found in print (MDE III and IV), on DECODE, in Cyphersolver, in Tomokiyo's Cryptiana, in Lasry's GL.htm or HistoCrypt and Cryptologia papers that surfaced, on Zenodo, arXiv or GitHub. The two Ferrarese keys of neighbouring years held in Cyphersolver (Sadoleto 1482, Costabili 1491) are different alphabets. One thing is not excluded: a period key sheet in ASMo, Cancelleria, Cifrario, "Cifre con Ambasciatori e Agenti Estensi all'Estero, B. 4 (XV century)", not online.
3. **The CMP comparison is new, as far as these checks reach.** No published, human, line-by-line comparison of either cipher passage against its decipherment was found. Vestigia gives no bibliography for the slips; MDE prints neither letter; Kuffart (2022) says the letters in Valentini's own hand are largely unpublished.
4. **Method precedent.** Cyphersolver already holds this kind of result for Ferrarese envoys to Hungary: `sadoleto1482` (key rebuilt from slips, 1482) and `costabili1491` (key rebuilt from a clear copy and tested on a held-out letter, 23 Dec 2026). The approach is not new; the key is.

## Checks

### (a) The printed edition: MDE III and IV

Nagy Iván and B. Nyáry Albert, *Magyar diplomácziai emlékek Mátyás király korából 1458-1490*, III (1877) and IV (1878). Monumenta Hungariae Historica, IV. osztály.

1. Where held. archive.org has vols. I and II only (advancedsearch on the title: identifiers `magyardiplomacz01mattgoog`, `magyardiplomacz00mattgoog`). [measured] HathiTrust catalogue record 008648556 has all four volumes in full view: vol. III `hvd.32044050954130`, vol. IV `hvd.32044050954122` (Harvard), also `uiug` (v.3-4) and Michigan State copies (record 100884527). [measured] HathiTrust full-text search from the cloud returned 403 ("Blocked from HathiTrust"), so the volume was read in Chrome, page by page through the text-only view (`/cgi/ssd`), 2-2.5 s between pages. MEK returned 404 to the search URLs tried; Google Books API was over quota; Arcanum was not reached (subscription).
2. Pages read. MDE III seq 150-248 = pp. 110-208 (offset 40 measured: seq 159 is printed p. 119), the Valentini letters of July to November 1486. MDE IV seq 405-440 = pp. 361-396 (offset 44), the supplement's 1486-1490 items. [measured]
3. Search words, none found in either range: "cinquemil", "vintemil", "Bernardino", "Soldan", "promittens", "farebe", "saldare", "offerisse", "ungaro preto", "cifr", "zifr", "ziffr". Positive control: "Valentin" occurs on 39 pages of the MDE III range, "Strigon" on several, "Maximian" on pp. 122, 126, 127. [measured]
4. What MDE prints of Valentini in 1486 (headings, MDE III): no. 100, p. 137, Valentini to Ercole; no. 101, p. 144, Valentini to Eleonora (these are the 3 and 4 Aug letters in Parenti's hand that Kuffart and Neumann 2021 cite as "Dipl. Eml. III. 137-143" and "144-152"); no. 121, pp. 189-190, Valentini to Ercole about couriers and the Queen's annoyance at Ippolito's delay, a different letter of the same day as R1121 (Vestigia gives no. 23 = MDE III no. 121). [sourced] No. 121 ends with the address "Herculi Duci Ferrarie. (Modénai államltár.)" and has no cipher passage. [measured]
5. MDE's practice with cipher: at p. 168 the editors mark an omitted passage of another 1486 letter "(..... titkos jegyekkel)", i.e. "in secret signs". [sourced] MDE IV supplement no. 45 (p. 367) prints Beatrice's deciphered passages of 8 Mar 1486 (Cyphersolver `beatrice1486`), so the editors did print some decipherments; none of Valentini's.
6. Supplement items of 1486-1490 that name Valentini (MDE IV nos. 47 and 49, pp. 370-374) are Eleonora's letters of 1487-1488 about his fee and a christening, not these ciphers. [measured]
7. Verdict for (a): neither R1119 (DF 294499) nor R1121 (DF 294584) nor their slips is printed in MDE III or IV. Kuffart and Neumann 2021 cite the 4 Aug letter by its photocopy number, "1486. augusztus 4.: MNL OL DF 294499", where they cite printed letters by MDE page, which agrees. [sourced]

### (b) Tomokiyo, Cryptiana

1. Fetched (plain GET, 1.5 s apart): `code/unsolved.htm`, `code/index.htm`, `code/crypto.htm`, `code/GL.htm`, `code/decode1.htm` to `decode20.htm` (24 pages). [measured]
2. Searched for Ferrar, Hungar, Valentin, Beatri, Corvin, Matthias, Modena, Ercole, R1119, R1121, Ungheria, Pozsony, Pressburg. Hits only on other matters: GL.htm on Gaspar Sormano's letters "Da Ferrara" of 1529 and other 16th-17th-century items; unsolved.htm on a Thirty Years' War cipher of the King of Hungary and Bohemia. Nothing on a 15th-century Ferrarese or Hungarian cipher. [measured]
3. WebSearch "site:cryptiana.web.fc2.com Ferrara OR Hungary OR Valentini OR Beatrice cipher 1486": no Cryptiana page on the subject (results were HistoCrypt, Tartu and other sites). [sourced]
4. Earlier the same day (BRK-R1121, CMP-FER-01): three WebSearch queries, no page found.

### (c) Lasry's papers

1. Lasry's GL.htm (on Cryptiana, above): no Valentini, no 1480s Ferrara.
2. HistoCrypt 2020 and 2023 proceedings (full PDFs, 86,120 and 118,752 words) and Megyesi et al., "What Was Encoded in Historical Cipher Keys in the Early Modern Era?" (HistoCrypt): searched for Valentini, Ferrara, Este, 1486, Beatrice, Hungary next to cipher words. Hits are other subjects (Hungarian keys of 1660 and 1703, a Hungarian cryptological manual, WWI). [measured]
3. WebSearch "Lasry Ferrara Este cipher 15th century Hungary ambassador decipherment HistoCrypt": no paper on this cipher. [sourced]
4. Not reached: the full list of Lasry's Cryptologia papers was not walked one by one; OpenAlex (needs an API key here) was not available.

### (d) Cyphersolver

Fresh shallow sparse clone, HEAD 42676d5c4db2441d7d1170f29efb3a750f2f1a60 (2026-12-25T00:46:58Z), and the GitHub REST search API.

1. Issues and pull requests (`repo:dbourdeau/cyphersolver is:issue` / `is:pull-request`): "Valentini" 0 / 0; "R1119" 0 / 0; "R1121" 0 / 0; "Pozsony 1486" 0 / 1 (#1486, paets1675, unrelated); "Ambasciatori Ungheria" 1 (#3755, Maffeo da Treviglio, Milanese) / 1 (#3352, costabili1491). Positive control: "Sadoleto" is:pull-request 1 (#3273). [measured]
2. Code search: "Valentini" 8 files, of which two concern this envoy (`research/oldest/CANDIDATES.md` B2: "Cesare Valentini, Pozsony 1486 (R1119, R1121)" with "Valentini and Costabili not checked"; `research/sweep_2026-11_hungary_czech/README.md`, listed as known); the rest are other people of the name. "R1119" 3 files and "R1121" 2 files, the same listings (plus an unrelated number in `targets/kz2208`). No target folder, key or reading. [measured]
3. Neighbouring targets read in the clone: `sadoleto1482` (Nicolò Sadoleto, 1482, key rebuilt from slips; "key recovered based on adjacent plaintext", read in part), `costabili1491` (Beltrame Costabili, 1491, key rebuilt and held-out test; "not read", known in clear), `beatrice1482`, `beatrice1486`, `beatrice1486b` (the Queen's letters to Eleonora; found in print, no key recovered), `buda1489`/`buda1490` (Milanese keys). The Sadoleto and Costabili keys give other values to the shapes they share with ours (NOTES.md, Escalation). [measured]

### (e) Zenodo (API in Chrome, own tab, same-origin fetch)

`/api/records?q=...`, totals: "Valentini AND cipher" 0; "Valentini AND Ferrara" 8 (all biology and botany, none relevant); "\"Cesare Valentini\"" 0; "R1119 AND DECODE" 0; "R1121 AND DECODE" 0; "Valentini AND Hungary AND 1486" 0; "Ferrara AND Hungary AND cipher" 0; "Beatrice AND Hungary AND cipher" 0; "Este AND Ungheria AND cifra" 0; "Matthias AND Corvinus AND cipher AND key" 0; "Ambasciatori AND Ungheria" 0. Positive control "Voynich AND cipher" 205. [measured]

### (f) DECODE

Plain GET of RecordsView/1119 and /1121, 25 Dec 2026, HTTP 200. [sourced]

1. R1119: "Name: SAMo_Amb_b_1_13_9", "State Archives of Modena, Ambasciatori b. 1/13, 9, Envoy reports, Ferrara", "Author: Cesare Valentini", "Receiver: Ercole I d'Este", "Pozsony", 4 Aug 1486, "Status: Partially decrypted", "Symbol Set: Graphic signs", "No. of Pages 3", "Inline Cleartext Yes", "Inline Plaintext No", "Plaintext Language Italian?". Two images. No key record linked; the key fields are empty.
2. R1121: "SAMo_Amb_b_1_13_22", same series, 7 Oct 1486, "Status: Partially decrypted", "No. of Pages 1", "Inline Plaintext No". One image (the recto; the verso with the slips is not on DECODE).
3. Both: "The image is not in the public domain. Publishing it is only possible with the permission of the archive." and "See other related manuscripts on http://vestigia.hu/kereses."
4. DECODE corrections owed (not sent): both records have a decipherment of the time (Vestigia 1426 and 4011); R1121's is on the verso, which DECODE lacks; the cipher of R1119 is all on p. 3.

### (g) Vestigia (from BRK-R1121 and CMP-FER-01, 25 Dec 2026)

1. 1512 (no. 22, DF 294584): original, 2 pp., languages "latin, olasz, titkosiras"; incipit "Per risposta de una de XIII agosto"; bibliography empty. 4011 (no. 22c, DF 294584-c): "extract-copy", note "No. 22-re ragasztva" (pasted on no. 22), incipit "Dopo la maesta de la Regina"; bibliography empty. 4010 (no. 22b): a second clear extract. [sourced]
2. 1425 (no. 9, DF 294499): original, 4 pp.; 1426 (no. 9a, DF 294499-a): "simple-copy", 1 p., incipit "Intendo la conformatione portara spexe ducati cinquemilia", explicit "non voria che io intendesse verso de lui"; bibliography empty for both. Vestigia gives MDE III numbers for neighbouring letters (no. 8 = III 100; nos. 10 and 10a = III 101) and none for no. 9 or 9a. [sourced]

### (h) The literature on Valentini's embassy

1. Kuffart Hajnalka and Neumann Tibor, Történelmi Szemle 2021/3 (full PDF read by script): on Ippolito's household; cites Valentini's reports; nothing on a cipher or key. [measured]
2. Kuffart Hajnalka, "Il diario di Giovanni Maria Parenti sul viaggio verso il Regno d'Ungheria (1486)", Verbum 2022/2: Valentini wrote about eighty reports in fourteen months; almost half are in Parenti's hand and almost all of those are printed, while the ones in Valentini's own hand "sono rimasti in gran parte inediti"; a report to the duke dated 4 August is in the orator's own hand. Nothing on a cipher. [sourced]
3. Vestigia 4 (Eger 2023, *Chapters from the history of Italian-Hungarian relations*): mentions Valentini's 1486 commission; the only cipher remark is that envoys of 1488 "were even given a cipher key". [sourced]
4. NoAutopilot/cipher-lab (GitHub; an AI-agent research repository): works on Costabili and DECODE R1162/R1168; no Valentini folder. It is the source of the ASMo Cifrario B. 4 lead (citing Ilardi, *Studies in the Renaissance* 9, 1962). [measured]
5. GitHub-wide code search: "\"Cesare Valentini\" cipher" 1 file (Cyphersolver CANDIDATES.md); "SAMo_Amb_b_1_13" 4 files, all DECODE record registries (NoAutopilot/cipher-lab, seeton/Voynich-public), no work on the records. Positive control "Voynich cipher" 11,104. [measured]
6. arXiv API: "all:Valentini AND all:cipher" 0; "all:Ferrara AND all:cipher" 0; "all:cipher AND all:Hungary AND all:historical" 0; control "all:Voynich" 22. [measured]

## Not done (for Malcolm's sheet)

1. A non-Anthropic check (Perplexity with GPT, Gemini and Grok) before filing: not done. The outside non-Anthropic prior-art check was waived by the project owner because the available models refused; the waiver is recorded.
2. Arcanum (Hungarian full-text, subscription) and Google Books phrase searches: "cinquemilia" with "Strigonio"; "multa promittens ut moris est"; "Cesare Valentini" with "cifra" or "zifra".
3. Berzeviczy, *Beatrix királyné levelei* / *Aragoniai Beatrix* (1914) and Guerra, *Il carteggio tra Beatrice d'Aragona e gli Estensi* (2010), for a printed decipherment of R1121's passage (it reports the Queen's words).
4. Kuffart, Quaderni Estensi 6 (2014), not opened.
5. ASMo Cifrario B. 4 (needs the archive).
6. Re-check on filing day: done 25 Dec 2026 on GitHub (issues, pull requests: "Valentini Ferrara cipher" 0, "\"Cesare Valentini\" cipher" 0, control "Ferrara cipher" in dbourdeau/cyphersolver 14; code: "ferrara1486valentini" 0, "Cesare Valentini" 7 files, none on this cipher; R1119 and R1121 absent from catalogue.json, results.json and decode_updates/) and Zenodo (records API: "Valentini AND cipher" 0, "\"Cesare Valentini\"" 0, "Ferrara AND cipher AND 1486" 0, "R1119 AND DECODE" 0, "Valentini AND 1486" 2, both on marine biology; control "Voynich" 1,091). Nothing found that holds this key.

AI-checked; no person has checked this by hand.
