# capituli1520: a summary of eight articles of a condotta, Sforza chancery, undated (ASMi cart. 1598 no. 19; DECODE R5493; from catalogue 2637)

Status: in progress. **Read in part** (method: key recovered from ciphertext-only; contributed). R5493 deciphered with a key that Jakub Frąckiewicz (KubaFracek, issue #2582, 17 Dec 2026) recovered from the ciphertext alone, with Claude; the review of #2582 re-ran the key recovery independently from the ciphertext and reached the same text. 136 of 153 cipher words unmarked (88.9 %), 145 (94.8 %) if the `erit` sign, set to *che* from the sense and used nine times, counts as read; the open pieces are three code signs and one rare sign. Not written up yet: printed editions are still to be searched. Folded in on 17 Dec 2026 by an intake agent for the maintainers.

**The year in the folder name (1520) is an inference from the neighbours only.** The page has no date and no names in clear. Other sheets in this part of cart. 1598 are of the 1520s, and no. 11 is dated January 1529 (the contributor's note). That does not date this page; nothing in the text was used to date it, and `profile.json` keeps the year "unknown".

**The reading comes from one AI-assisted reader** (the contributor, with Anthropic Claude, who made the sign list from the DECODE image). There is no blind second transcription. The heading, article 1 and row 2a were checked by eye on the image by the review of #2582.

## The document
- **R5493:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Cancelleria segreta, Chiavi e cifrari, cart. 1598, no. 19 ([DECODE R5493](https://de-crypt.org/decrypt-web/RecordsView/5493)). One page in paragraphs, 22 rows: a clear heading word *Summario*, then eight articles, each opening with a sign that looks like *erit*. Unsigned, undated, no address.
- **Catalogue:** R5493 was one of the two records of catalogue 2637 (family J of `targets/sforza1598/`, split from catalogue 1311 on 14 Nov 2026). The other, **R5490** (cart. 1598 no. 16, one page with an address leaf), is in another cipher by the contributor's statement; the review of #2582 looked at the local image of R5490 (page 1, 200 dpi) and saw a different hand and sign set (h-, Z- and y-shaped signs and *ach* groups; no *erit* article openings). Without a transcription of R5490 that the R5493 key fails on, the difference rests on the look of the signs. R5490 has **no reading** and is a separate candidate: catalogue 2637 is narrowed to it (shared ledger edit of 17 Dec 2026), and R5493 leaves the catalogue for this folder.
- DECODE images are not reproduced here.

## Files
- `r5493_signs.txt`: the contributor's sign list (a copy of `outside_KubaFracek_2026-12-17/signs_r5493.txt`, identical to the block of the issue). `{...}` clear text, `[...]` hole, blot or deletion, `?` doubtful, `!` null by place.
- `key.tsv`: the key (30 labels; a copy of his `key.tsv`).
- `r5493_decryption.txt`: the unedited key output, nulls left out, gaps as `[..]`, written by `decode.py` (`python decode.py key.tsv r5493_signs.txt r5493_decryption.txt`). Equal to the decode rows of the issue on all 22 rows (17 Dec 2026).
- `reading.md`: his reading with marks, summary, English, doubts, date and people; `translation.md`: the English alone.
- `outside_KubaFracek_2026-12-17/`: his files, unchanged (experiment exp36_sforza_summario and docs/sforza_summario.md at commit aa7403fd453424ebdcdb5299f01f4d83ff9983fc), MIT licence (README there).

## The cipher
A simple substitution with a few homophones: each letter has one sign, only *a*, *i*, *e*, *o* and perhaps *h* have more than one. Many signs are two ordinary letters written together (`bz` a, `pu` l, `so` u, `9r` o ...). Code signs: `erit` (*[che]*, opens every article), `pp` (struck double p, *[pp.]*, very probably *papa*), `M+` (*[X]*, a struck M- or x-like sign taking the feminine article), `nauta` (*[nauta]*, the other party, the men who sign). `--measure --drop-first` on `r5493_signs.txt`: 616 tokens, 34 distinct (clear words and gap marks included), IC 0.059; the review's decoder counts 612 signs on 30 labels, all used, nulls 0, holes 1, doubtful 1.

## 17 Dec 2026: contributed reading (issue #2582)
- **Key recovery (contributor).** Simulated annealing on four-letter runs of Renaissance Italian, one value to a sign; the last values (and `erit` = *che*) set by hand from the words. His control: letter pairs of three other Sforza editions score the decode at −2.52 a letter; the best of 200 keys with shuffled values −3.23.
- **Reproduced (review of #2582).** The reviewer's decoder on the issue's key and sign rows gives his decode on 22 of 22 rows. Re-done here with `decode.py` (17 Dec 2026): every row equal, and his edition departs from the decode only at marked places.
- **Independent ciphertext-only re-run (review of #2582).** Simulated annealing, one letter per sign, a 4-gram model of Renaissance Italian built from `lang/corpora` (it-renaissance, it-quattrocento-tuscan, it-nunziature, Roman numerals removed), a unigram KL penalty, random starts, his values not used; code signs (`erit`, `pp`, `M+`, `nauta`) dropped (596 signs, 26 labels). Best of 3 restarts: 84.5 % sign agreement with his key (503 of 595), 18 of 25 single-letter labels equal; the solver's plaintext begins *ledacapitudiconcdusicumquestisianoordigatialseruirecumdapersonastatoetcompagnia...*; most of the disagreement is l/d and b/r swaps the model cannot settle. His key scores higher than the solver's best under the same model (−2.209 against −2.306 a sign): the solver stopped short of his optimum and does not point at another key. The script is in the review's scratch folder and is not kept here.

## Count (17 Dec 2026, from the bold cipher text of `reading.md`, review of #2582)
153 cipher words: 136 plain; 9 `[che]` (the `erit` sign; eight article openings and one inside article 4); 1 with a supplied letter (*of[f]esi*); 4 `[pp.]`; 2 `[X]`; 1 `[nauta]`. Unmarked 136 of 153 = **88.9 %**. If `[che]` counts as read (one key value with consistent sense in all nine places, as the standalone *et* of R5463 in `targets/sforza1597` were counted), 145 of 153 = **94.8 %**, just under the 95 % bar; if `[pp.]` were also taken as *papa*, 149 of 153 (97.4 %). The bar counts probable codes and supplied letters as holes (README Conventions, 19 Nov 2026): **read in part**, narrowly. The review called it read, counting the code tags as scattered codes.

## Content
Summary of the articles (*capituli*) concluded with "these [nauta]": they are bound to serve with person, state and company; to keep their company in their own states or where ordered; to help with all their forces those hired by the [pp.] or by the [X] who have a state "on this side"; to come into the open when the army of the [pp.] takes the field, or whenever those in the pay of the [pp.] or the [X] are attacked; after an advance of five pays, to ride within twenty days, the other pays every two months at the rate of their wage; to hold the muster where ordered; to obey the captains of the [pp.]; to ratify the articles within fifteen days. *[nauta]* stands in the plural for lords with states of their own and a company of horse, who serve for pay (the contributor's reading).

## Open questions (not holes)
- Who *[nauta]*, *[X]* and the hiring power are, and the date: no names in clear; a dated sibling or the print (below) is needed.
- Article 4, row 1: *per l'armata ... sara* is loose grammar; a letter is struck out in *scoprirse*; *per* is in clear. *queii* and *adaiutare* are so in the cipher.

## Remaining gaps
- `pp` [pp.] (4), `M+` [X] (2) and `nauta` (1): code signs without a sure value - blocker: open-codes; `pp` is very probably *papa* (a common short form), the others need a sibling in the same key or a parallel text
- `erit` read *che* from the sense (9) - blocker: open-codes; the value gives consistent sense at every place, but it was set from the words, not from a key
- *of[f]esi* (article 4): the sign for *ff* occurs once; *f* set from the word - blocker: too-short; one occurrence
- sign list by one AI-assisted reader, image checked for the heading and articles 1-2 only - blocker: workable; a second reader on the DECODE image (login)

## Escalation
- [x] siblings: R5490, the other record of catalogue 2637, is in another hand and sign set by the look of the image; no other record of cart. 1598 is known to share this sign set (`targets/sforza1598/` family list).
- [x] clear-pages: the only clear word on the leaf is the heading *Summario* (and *per* in article 4); no clear copy is known.
- [ ] known-keys: the 93 key sheets of cart. 1598 and the 115 of cart. 1597 have not been compared with this sign set (catalogue 2637 key check); a matching sheet would value `nauta`, `M+` and `pp`.
- [ ] print: not searched (the contributor's caveat); condotte of the 1520s printed in the Milanese and papal series, and Cerioni (1970), are the places to look once a date is proposed.
- [x] key-rebuild: key recovered by the contributor; re-run independently from the ciphertext by the review of #2582 (84.5 % sign agreement, same text).
- [ ] retry: the code signs to be retried after a sibling or key sheet is found.

## Prior art
See `PRIOR_ART.md`. Nothing earlier known.

## Credits
Jakub Frąckiewicz (KubaFracek, Historical Cipher Decipherment Laboratory): sign list, key recovery, reading and translation, with Anthropic Claude (issue #2582). Files copied under the MIT licence of his repository. DECODE: images (Milan State Archives).
