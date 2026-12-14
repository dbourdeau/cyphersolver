# Diego Portales to Ventura Lavalle, Santiago, 27 December 1836

Portales tells the Chilean envoy in Ecuador why he distrusts the terms proposed for an alliance. A single substitution alphabet reads the cipher on six of the letter’s seven sides. Both a 2001 history and the 2007 *Epistolario* print decipherments. The contribution is an independent recovery of the key and a corrected reading of the manuscript. Craig Vander Galien directed the work. OpenAI Codex made the first transcription, fit and reading. Anthropic Claude Opus made the second transcription and reviewed the readings against the image and the books. [Navy archive item 23653](https://arhisar.infodi.cl/items/show/23653) · [Seven-page facsimile](https://arhisar.infodi.cl/files/original/b572a749804ee064ceabc38cc1c5642a.pdf) · [Catalogue 7097](https://cyphersolver.com/solve/7097.html)

## Order of events

All times are Central Standard Time (UTC−6), 10 December 2026. File modification times, freeze manifests and the search record are local evidence. Hashes identify the inputs and outputs. They cannot authenticate a clock.

| Time | Evidence |
|---|---|
| 08:19:18–08:35:57 | Codex saved the sign transcription at 08:19:18, then the fit protocol at 08:33:59. The fit on pages 1–3 finished at 08:35:57. The same second, in order, it wrote the 96-restart table, wrote and hashed the normalized key, then applied it to the held-out pages. SHA-256 of the original [FROZEN_KEY.json](FROZEN_KEY.json) is `3304341da1bd9557c41737d07a54f7b9e074d3b86dfaf1997a503890073ca74f`. |
| 09:22:46–09:24:49 | Codex saved its Spanish reading and word alignment at 09:22:46, then its English translation at 09:24:49. Its count at this stage was 512 exact of 539. The provisional wording and mechanical readings where it failed are retained in the pre-books column of the [word list](words.tsv). |
| 09:30:28–09:32:34 | The coordinating reader queried the Google Books volume feed at 09:30:28. Both printed texts first appear in the same returned batch at **09:31:01**. The 2001 book was found with the false-friend phrase on page 5, the 2007 book with the judicial-misconduct phrase at the end of that page. A further batch returned the wording behind the two hints at 09:32:34. The ledger entry headed **09:45** reports this discovery. A local commit timed 09:32:48 already describes both editions. |
| 09:33:09–09:43:17 | The review assignment supplied print-derived hints. At 09:36:32 the reviewer froze the signs and doubts for pages 2, 4, 5 and 6, before opening the Codex reading. The reviewer had seen its transcription conventions and the phrases disclosed below. At 09:43:17 the settled signs, intended words and counts were frozen, before the reviewer’s own search of the two books. Pages 1 and 3 were reread with knowledge of the proposed readings. |
| 09:44:57–10:00 | The reviewer’s own Google Books searches ran from 09:44:57 to 09:50:13. The 52-place collation was saved at 09:51:43, the final Spanish text at 09:52:13, and the final review freeze at 09:53:15. The 10:00 ledger entry records the revised counts and corrects several provisional readings in the 09:45 entry. |

## What went into the fit

The input parser took only material inside braces in the [first transcription](transcription_prefit.txt). It lowercased and folded the signs to a–z, broke spans at punctuation, and removed spaces and uncertain non-letter marks. This gave 1,855 observations in 80 segments on pages 1–3. The headings, surrounding clear Spanish, proposed words and printed editions contributed no letters, cribs, seeds or training text. The transcriber could see the clear passages, and used them to identify where the cipher began and ended. They supply context in the edited reading.

The language model used character frequencies from two volumes of Mariano José de Larra (Project Gutenberg 67676 and 68444). Control text came separately from Balmes (28929). The solver tried a permutation and a limited homophonic/null alternative by simulated annealing. Its preselected scoring rule chose the permutation, with all 96 restarts giving the same key. Eleven of twelve fresh planted controls recovered their entire used keys. None of twelve shuffled fits scored as well as the real fit. SHA-256 of the fit input is `1bfc6bff2a03ee4a5e5a96c2d00ec709c6226fd34438672259b9752c2dafb7c2`. The normalized key, in cipher a–z order, is `cyedlnjfwpihaqsbkotvgxzrum`.

The [reading key](key.tsv) records the manuscript alphabet. Among the post-fit sign decisions were joined ll = h, single l = z, g = ll, i = ñ, w = j and the rare v = x (already x in the normalized key). All six have examples on pages 1–3. The supposed separate rr = g was a misreading of w, giving *jefe* and *jeneral*. The one provisional cipher q disappeared on rereading *Miller*. There are 26 attested types in the settled transcription. The catalogue method is **key recovered from ciphertext-only**. The final edition draws on print as described below.

## Checks on the reading

Each reference in the [line transcription](transcription.tsv) gives the page of Navy item 23653 and the physical body line on which the signs occur. Page 7 contains clear prose only. The diplomatic transcription keeps pen gaps and marks a doubtful sign with a following apostrophe. The [unedited decryption](decryption.tsv) follows the same lines. The [Spanish reading](reading_es.md) and [English translation](translation_en.md) mark repairs in brackets. Parentheses expand Spanish manuscript abbreviations. The seven doubt marks follow the signs in the word list, including the second *las* at 1.9–10, before *consideraciones*.

The [independent transcription](independent.tsv) preserves the original file (SHA-256 `5ce279d5b81d3e05a9c9a71954b2f8a00968df6bf3f18fb6343669caee5d1745`). Its [doubts](independent_doubts.tsv) were frozen with it. Page 2 was an extra check within the fitting pages. Only pages 4–6 count as held out. The [173-word comparison](comparison_4-6.tsv) shows the exact output of each key against the later agreed word divisions. The transcribed signs were frozen independently of these divisions.

| Held-out page | Words | Exact with normalized key | Exact with historical key | Exact after settling signs on image |
|---|---:|---:|---:|---:|
| 4 | 13 | 9 | 11 | 11 |
| 5 | 155 | 134 | 149 | 150 |
| 6 | 5 | 4 | 5 | 5 |
| Total | 173 | 147 | **165** | 166 |

On page 5 the additional exact word was *la* before *alianza* at 5.14. The independent signs c m give *ea*. The settled reading e m gives *la*. The whole letter has 520 exact words, 7 further exact spellings with a doubtful sign and 14 words requiring a repair, out of 541. The counts and the identity of each sign can be checked with `python3 verify.py` in this folder.

## Where the printed texts helped

Only Google Books search snippets were available. The 2007 edition prints both ciphertext and deciphered prose. The 2001 history prints deciphered prose. No printed key was used. The dates and page references are to the books whose snippets were retrieved. [Carmen Fariña Vicuña, ed., *Epistolario 1833–1837* (2007), no. 573, ending p. 661](https://books.google.com/books?id=TWXjAAAAMAAJ) · [*La inteligencia militar en Chile* (2001), approximately pp. 85–88](https://books.google.com/books?id=jPhjAAAAMAAJ)

- **Words chosen with printed hints.** At R07, Codex had a hole followed by *referencias*. The 2001 snippet prompted **zelillos, preferencias**. The image has o at the end of *zelillos* and j at the beginning of *preferencias*. The hint included the next words *a sujetos*, both already exact. At R32, the 2001 snippet divides the verb and its object. The reviewer was given **repulsarle** and *repulsarla* as alternatives. The final cipher e gives l and c gives e, establishing *-le*. All three adopted words have exact support on the image. Their selection was assisted by print.
- **Printed confirmation of disputed signs or a prefix.** The 2007 printed cipher independently supports **ese** against Codex’s *el*, the missing sign in **[s]ido**, the end of **zelillos**, and the missing vowel in **d[e]más**. Its deciphered text also confirms **ex-** in **ex-presi[d]ente**, where the cipher v for x is doubtful. Codex had already proposed the prefix. The 2007 witness does not remove the internal *t* for *d* on the manuscript. The 2001 text supports the editorial intentions **[D]e** and **[s]ido**. Both remain holes.
- **Image decisions before the reviewer looked up the books.** Among the earlier holes the reviewer read *plenipotenciario, primer, extinguido, atiza el, fundamento bastante, posición de U.S., U.S.* at R20, *recompenza, popularidad, inquietarla, algún, podrá(?), hoi debe causarle, consentirá* and *de* before *esa* at 5.16. Some agree with a book in the subsequent collation. The review brief had also named neighbouring words and adverse printed variants at R08, R13, R15, R16, R17, R21 and R39. These are flagged in the word list. A reader who knew that brief was not blind to all of the printed wording.
- **Later collation.** All 52 comparisons are indexed by manuscript location. The words, signs and word targets had already been frozen when the reviewer ran the separate snippet search. A later match supplies corroboration, even where it had no part in choosing the word. The surviving record establishes the specific hints and checks above, but cannot establish a reader’s private motivation for every judgement. [Comparison of the editions](collation.tsv)

In [words.tsv](words.tsv), each row is one cipher word in manuscript order. `pre_books` records Codex’s earlier proposal, with the actual decode in parentheses at a hole. A dash means that there is no corresponding separate word, and a grouped entry covers a change of division. `decision` records how the reading was settled. `brief` flags wording disclosed before the independent transcription. `comparison` points to the numbered collation. The two edition columns distinguish corroboration (=), the same intended word with different spelling, inflection, abbreviation or a supplied letter (~), a different reading (!), corroborating printed cipher signs (c), a gap (g) and no word-level evidence recorded here (.). Each column describes the cited fragment only. An image decision and subsequent printed corroboration can appear on the same row.

## Differences that affect the sense

At 2.19–20 Portales calls the hostility **rencorosa** (rancorous). The 2007 edition has “peligrosa” (dangerous). At 2.16 **zelos de partido** means party jealousies, where the 2007 text has “cientos de partidos.” At 2.25–26 the cipher gives **designios**, the noun missing before *ambiciosos* in 2007.

At 2.30 the 2001 book drops the prefix in **ex-presi[d]ente**. The distinction matters because Portales fears that aid offered to Ecuador’s present leader would be used against the former president. At 2.14 the two manuscript abbreviations **gabin. ecuatori.** identify the Ecuadorian cabinet. At 1.9 the manuscript *dmas* supports **d[e]más**, where the 2001 text gives “dos.” The corrected text has candidate status pending comparison with full printed pages. If a full page already gives an apparent correction, that particular difference should be withdrawn.

## Transcription doubts

Seven signs carry a doubt mark (an apostrophe) in the [settled transcription](transcription.tsv). Each sits in a word that still reads exactly under the key (the `(?)` words in the [word list](words.tsv)). Pages 1 and 3 have no independent transcription, so for them the check is the image reread and the decode only. A sign marked below stays marked.

- e' (1.9, first sign of *las*, line end) - read: e = l; checked: image (settled reading), decode; no independent transcription of page 1; unresolved, mark kept
- c' (2.14, last sign of *noble*) - read: c = e; checked: image, decode, independent transcription (its doubts list an e/c choice in the same stretch, `pcenyc`, third sign filled in); unresolved, mark kept
- e' (2.24, second sign of *el*) - read: e = l; checked: image, decode, independent transcription (it reads c c here, which would give *ee*; the settled pass reads c e); unresolved, mark kept
- e' (3.9, in *auxilios*) - read: e = l; checked: image, decode; no independent transcription of page 3; unresolved, mark kept
- m' (3.17, last sign of *guerra*) - read: m = a; checked: image, decode; no independent transcription of page 3; unresolved, mark kept
- x' (3.23, fourth sign of *podrá*) - read: x = r; checked: image, decode; no independent transcription of page 3; unresolved, mark kept. The unmarked decode gives *podca* (word list, `pre_books`)
- o' (3.32, last sign of *Las*) - read: o = s; checked: image, decode; no independent transcription of page 3; unresolved, mark kept

The fourteen holes in Remaining gaps below are also doubtful signs or missing signs; each is listed there with what was tried. The independent transcription's own doubts (all pages it covers) are in [independent_doubts.tsv](independent_doubts.tsv). (Section added for the write-up, 11 Dec 2026, from the files named; the signs were not looked at again on the image.)

## Remaining gaps

In each row the key was applied without a repair, then the disputed place was reread on the image. The proposed Spanish supplies the intended sense. The count leaves all fourteen open.

| Page.line | Proposed word | What was tried and why the spelling remains open |
|---|---|---|
| 1.1 | [D]e | Compared the initial with the capitals of *Diciembre* and *Dios*. It looks like A, giving *Ce*. The 2001 text supports the intended D. |
| 1.3 | [s]ido | Looked for an o sign before k d r. Both the image and 2007 printed cipher start with k. They give *ido*. |
| 1.9 | d[e]más | Compared the signs with *otras* and with 2001 *dos*. Both the image and 2007 cipher give d z m o, or *dmas*, with no sign for e. |
| 2.17 | pers[o]najes | Compared the two occurrences of the noun. Here j c x o f m w c o gives *persnajes*, with no cipher r for the vowel. |
| 2.23 | pers[o]naje | Checked the same gap in the singular. The image gives *persnaje*. The expected vowel would require an extra sign. |
| 2.26–27 | pres[i]dentes | Read across the line break. Cipher x gives the first r after *pres* in *presrdentes*. The required k for i is absent there. |
| 2.30 | ex-presi[d]ente | Compared the two suspect signs and both printings. The prefix is supported. The later s gives t in *expresitente*, where d is required. |
| 4.3 | concurri[d]o | Compared the blind and settled readings. The short stroke lacks the bowl of d. The chosen sign t gives v in *concurrivo*. |
| 4.3–4 | to[r]cida | Followed the word across the line end. Both transcriptions give *tocida*. No x sign supplies r. |
| 5.14 | [u]n | Compared the two-letter group before *punto*. Both passes have c f, giving *en*. The 2001 edition gives the intended article. |
| 5.17 | cualesquie[r] | Checked the final descender. It is f rather than x, giving *cualesquien*. |
| 5.17 | obje[t]os | Checked the loop in the middle of the group. It is e rather than s, giving *objelos*. |
| 5.17–18 | teng[a]n | Counted the short strokes before f. There is one fewer than m requires. Doubtful n gives *tengqn*. |
| 5.24 | Ecuado[r] | Compared the final sign with crossed x elsewhere. It is round o, giving *Ecuados*. |
