**Verdict: not ready.** The 11 margin values are mostly sound, but the draft does not meet the 95% bar by the project's own counting rule, it resolves about 30 words without the marks the rules require, and five word signs it inherits from key v6 (lun, 162, 166, mal, F) are contradicted by margins and by the 4137 clear folio that are already transcribed in this repository. Those five also affect the filed reading #1506. The good news: almost every problem below has evidence-backed fixes, and with them the letter should clear 95% honestly.

Independent review, 2026-12-08. Nothing was changed except this file. No held-out test was run. Method: every glossed occurrence of each sign was located in both readers' cipher files and matched to the margin text (helper scripts in `/tmp/claude-0/s/332432609366/scratchpad/rev/`, `marg.py` and `occ.py`); page images f36–f38 and h218 were cropped and enlarged for the places marked "image". Image readings are mine at PARES web resolution and need Charles's confirmation. Line references: `reading_es.md:N` is the file line in `results/cs4135/fuller_v7/reading_es.md`; "p2 l13" is page 2, manuscript line 13, as numbered in `ld4135_v7.txt`.

## 1. Values and grades

### The 11 new v7 values

| Sign | v7 value | Grade | Evidence checked |
|---|---|---|---|
| 154 | para que | supported | 4 glossed places in 3 letters: f044 l19 "para que estos vean" (G, H), f045 l4 "p.a q [pidan]" (G; H reads "gra.s q"), f075 l15 "pa q me digan" (K, L), f085 l6 "para q vengan" (I; J "q q"). Fits 4135 p1 l4. Source note cites 4137 "para que con esta", but the clear folio there has "porque con esta"; reword. |
| 198 | también | supported, single gloss | One place: f075 l15 "se le ha dado tambien" (K, L; same hand as 4135). Fits p1 l10. Two readers of one passage are one occurrence, not two. |
| 165 | quanto | supported | f069 l1 "q.to al M.r de la caxa" and l13 "Quanto al legado" (C, D): 2 places, 1 letter. Fits p2 l12. |
| 150 | oficio | supported, single gloss | f067 l17 "tomase aquel officio" (C, D). Alphabetical run 150–153 (oficio, obligación, otro, orden) agrees. Fits p2 l17. |
| 199 | tenga | supported | 3 letters: f070 l13 "q tengan esta ley" (199 + n), f055 l18 "pues tengo harto" (199 + /), f087 l4 "q yo tengo" (199 + /). The stem is TENG-; "/" changes the ending. Fits p3 l27. |
| 201 | tanto | supported | f070 l7 "alborotado tanto" (C, D), f084 l15 "perdido tanto" (I, J), f085 l16 "ochenta y tantas mil" (201 + CR + s). One I-only "201" at f085 l6 is 204 misread ("tratar"). Fits p3 l16. |
| 163 | particular | supported | f060 l4 "cabezas particulares, las quales" (A), f084 l17 "particular-mente" (I, J). Fits p2 l2. |
| 2= | dos | supported, strong | Over ten places in five letters, as numeral ("entrasen dos ministros Españoles" f044 l24; "dos vezes" f058; "estas dos mentiras" f070) and as syllable (reduci-dos, trata-dos, aboga-dos, introduci-dos). |
| T | después | supported | f058 l14 and l19 (A), f069 l5 "de a quatro despues" (C), and twice on the 4137 clear folio ("q. despues de mi llegada", "hasta despues de ido"). Fits p1 l13 as a sign, but see issue 9 for what follows it. |
| et^4 | dede | supported | f059 l8 "pude dexar" (pu-dede-i-a-r), f044 l13 "permission de dexarlo", and f041 l8 "puede dezir" (held-out letter, after v7). Doubling rule also glossed for ab^4 = tata ("esta tan", f059 l19, f085) and 30^4 = haha ("q ha havido", f070). |
| la^4 | rara | weak (rule only) | No gloss supports it. The cited "f059 (B) aligned" is against it: `al_B.txt:171` gives la^4 = LA (margin "gavelas"), reader B's "la" is reader A's "al" by the README convention, and reader A read the same sign "ar" with no mark. It rests on the doubling rule alone. Keep the value if you like, but correct the source line in `key_v7.json` and say "rule only". |

### Context and grid values used by the draft

| Sign | Draft value | Grade | Evidence checked |
|---|---|---|---|
| 3= | tres | supported by rule, not in key | 2=, 4= (f069 "de a quatro"), 5= (f057, f075 "cinco") are glossed numerals; the one gloss of 3= is "tercio" (f074 l15, L; K reads "exercicio"). `key_v7.json` has no entry for 3=, so the decode prints `[3=]` and the reading prints "tres" unmarked. |
| 4^T | quatro | weak | Image (p1 l12): the 3 has a clean double bar; the mark over the 4 is a small struck loop, not a double bar. The glossed quatro is 4=. Context only. Stays `[?quatro]`. Not in key. |
| 36 | ye | supported with one contrary gloss | f085 l6 "nombro a-ye-r" (I, J); grid neighbours glossed (35 ya, 38 yo, 39 yu). Against: f076 l13 "mas hi-36" glossed "mas hize" (K and L, the 4135 hand); probably 26 misread, check h076. Key entry is empty at p 0.20, so the decode prints `[36]`; the filed reading marked `cre[ye]se`, the draft dropped the mark. |
| lu | ru | supported, single gloss | f069 l10 "dest-ru-ydos" (C, D) plus the looped-l row. Key p is 0.258, under the 0.3 cut, so the decode prints `[lu]`. |
| Z (p2) | i | supported in this hand | 4137 clear folio, twice: "segu-i-do" and "Gu-i-sa" (reader N: Z; reader M: F?). Fits ru-i-do, conclu-i-r, Legu-i-a, and "habría. Y". Key still has Z = RGRA at p 0.27. |
| Z (p1) | (draft: `[?f]`) | different sign | Image: the p1 sign (l7, l23) is a full-height flat-topped 3, drawn like the 3 in this hand's 30, 38, 53. The p2 sign is a small crossed f-like stroke. They are two glyphs under one label. I read p1's as the lone number 3, which has no key value; single numbers are letters (1 r, 2 i, 4 a, 5 n, 6 c, 7 d, 8 e, 9 g). F fits both places (Ono-f-rio, su-f-ren) and nothing else does, but it is context only. Relabel p1's sign `3`, keep `[?f]`. |
| n^- , n^' | a | transcription variants | Image p2 l20 and l24: an ordinary n with a stray dot or tick. Record under Transcription doubts and transcribe as n; no key entry needed. |
| 193 | [?secretario] | context only | No glossed occurrence anywhere. Correctly marked; counts as a hole. |
| 81 | [?he] | context only, with a contrary gloss | The glossed sign for "he" is 31 (13 places: "me he turbado", "siempre he deseado"). 81 is glossed "(h)allo" at f041 l12 (O, P). The first digit on p3 l25 is ambiguous at this resolution. If it is 31 the key gives "he"; if 81 the word stays a hole. |

### Inherited v6 values that the margins contradict (not in the brief, found while checking)

| Sign | Key value | What the evidence says | Evidence |
|---|---|---|---|
| lun | plaza (context) | **junta** | f044 l14 "ha formado … una junta del Reg.te Casanate" (G, H), f045 l6 "se comenzara esta Junta tratando" (G, H), f057 l13 "espero junta-remos el millon" (A, B). One odd place: f056 l10, margin "govierno". |
| 162 | digo (CraigVG) | **pues** | 8 glossed places in 5 letters: f055 l18, f057 l12 (dis-pues-to), f067 l18, f068 l3 and l13, f085 l19, f075 l16 and l19; and the 4137 clear folio ("pues yo no dudo"). Our own aligner had PUES; `COMPARISON_WITH_CRAIGVG_KEY.md` records it being overridden. |
| 166 | pues (context) | **quando** | f058 l10 "y quando yo llegue", f044 l10 "y mas q. la venida", f084 l18 "multiplicauan q. los criados", f041 l16 "aunq.do se creya". Sits between 165 quanto and 168 qual. |
| mal | cuidado (CraigVG) | **España / Españo-** in 4135 | 6 places in 3 letters (f056 l16, f067 l14, f068 l17, f070 l12 and l19, f044 l24); f070 l19 is the same sequence as 4135 p1 l9, `mal / le s` = "Españoles". But I/J gloss "cuyd.o" twice (f085 l19, f088 l4) and CraigVG has cuydado from frame 101, so two similar glyphs may share the label. In 4135 España fits both uses and cuidado fits neither. |
| F (p3) / f (p1) | ministro / S. A. | one glyph, two labels, two values | Image: the long crossed f on p3 l1, l4, l6, l10, l22 is the same glyph as p1's f. The 4137 clear folio gives S. A. for it three times ("y S.A. mandase responder", "dado a S.A.", "despues de ido S.A."). "ministros" there (f218 l1) and on 4135 p3 l12 is a smaller sign followed by s. |
| CR (p2–3) = ~ (p1) | unvalued (A, p 0.21) | feminine / -a marker | Glossed: f057 l11 "otr-a-s menudencias", f058 l9 "con ella", f085 l16 "tantas", f042 l5 "dicha"; 4137 clear folio 202~ = "toda" twice. Same small mark on p1 (110~, 79~) and p2–3 (152, 204, 110, 201 + CR). |

## 2. Issues, most serious first

1. **The 95% bar is not met as the rules count it.** `NOTE.md:15-16` reports 95.3% by leaving out the six `[?word]` items. README Conventions ("A reading must read"; "Only sure words count as read") count `[?word]`, supplied words and supplied letters as holes. By the draft's own marks the figure is 94.1% (recount below), 93.5% with the four supplied-letter words. Fix: report the strict figure as the headline and drop the 95.3%.

2. **lun is junta, not plaza** (`key_v7.json` entry `lun`; `reading_es.md:16,17,21`). Three words are wrong in the draft and in the filed reading. Fix: lun = JUNTA with the three margins as source; read "para la junta que desea formar", "en esta junta", "quería hacer la junta". The spelled-out "plaça" on p2 l22 stays.

3. **"en no nombrar" is not what the key gives and probably reverses the sense** (`reading_es.md:15-16`, p1 l3). Decode: "en no m no ra r". The reading uses "no" twice and supplies a b, unmarked. The other reading, "en nombrar", agrees with frame 44's margin, where Casanate and Gaspar de Soto both sit on the junta Don Juan formed, and with the contrast "y en no meter … a Onofrio de Palma". Image: the fourth sign is a plain x. Fix: mark the emendation, state both readings in the notes, prefer "en nombrar" unless the image says otherwise.

4. **162 is pues and 166 is quando** (`key_v7.json` entries `162`, `166`; `reading_es.md:20,32` "digo"; `:30,48` "pues"). Four words wrong, also in the filed reading. Corrected: "Respondí que pues S. A., sin embargo de lo que yo había …, quería hacer la junta, mandase hacer los decretos"; "merced en dinero, pues se los podría contentar con eso"; "quando se trata de quitar a todos"; "quando solo considerara su servicio".

5. **mal is España here** (`key_v7.json` entry `mal`; `reading_es.md:18,20`). "dos cuidado [/] los" is "dos Españoles" and "la iornada a cuidado" is "la jornada a España", which also explains "querer a [25^4]cho en esa corte" on p2. Fix: value ESPAÑ(A) for this hand with the six margins, and record the I/J and CraigVG conflict openly in the notes.

6. **One glyph carries two key values** (`key_v7.json` entries `f` and `F`; `reading_es.md:41,43,44`). On p3 l1, l6, l10 the sign is p1's S. A. sign; "ministro" there forced the draft to supply "el" twice without a mark ("que el ministro", "el ministro resoluiese"). Fix: one label; S. A. at p3 l1, l6, l10 ("la autoridad de S. A.", "Respondíle que S. A., sin comunicármelo…", "sobre lo qual S. A. resoluiese"). Leave p3 l12 (smaller sign + s, "ministros" by the 4137 folio) and l22 open for Charles to compare on the image.

7. **Two signs are silently dropped on p3 l4** (`reading_es.md:42`; `cipherlab/linedecode.py:37` discards every `<desc:…>` token, so the decode never shows them). Both readers saw a flat-footed caret and an underlined crossed f between "quisiese" and "hauía". The same caret is "aunque" twice on the 4137 clear folio ("aunq. lo mandase", "aunque no …"; image h218 l5 and last line) and the underlined f is S. A. there. Reading: "…las mercedes que quisiese, aunque S. A. hauía escrito mostrando intención de moderarse en ellas." Fix: label both signs, print unvalued `<desc>` tokens as holes in the decode, and add the two words to the count.

8. **Context values are used without a key entry and without marks** (`reading_es.md:19` tres, quatro; `:33` ruido, "Y"; `:34` concluir, allane; `:36` Leguía; `:48` creyese). The decode prints `[3=] [4^T?] [lu] [Z?] [n^-] [n^'] [36]` for all of them. README: a value the reading uses must be in the key file, and anything the key does not give is marked. Fix: add 3=, 36, lu, Z (p2), CR with sources and p ≥ 0.3; keep `[?quatro]`.

9. **Unmarked changes and non-words counted as read.** Each needs a mark, a transcription fix or a hole:
   - `:18` "harría": decode ha-r-ri-a; not a word (ha[b]ría).
   - `:18` "Dióme": decode di-o-o-me; image shows 13 13. Probably "dixome" (17 for 13); mark it.
   - `:19` "ren [ato]" and "después s ya iustar": fragments standing as read words.
   - `:20` "anuargo": non-word (embargo).
   - `:23` "razones": decode is ua-ro-ne-i ("uarone-"); changed silently.
   - `:27` "A la medida": "A" is supplied; "muy" is decode "mu r" (X? in the transcription).
   - `:31` "a los otros": decode "a la s otro [CR] s" = "a las otras"; gender changed, and the s after [ben] dropped.
   - `:41` "resiguítía": non-word (image: uc is clear; the sense wants resistía).
   - `:42` "quisiese": decode "q q ∅ si e se" (65 for 66).
   - `:42` "[2d] intención": decode is "[2d?] te n ci on"; the "in" comes from nowhere. Image: 2d is `id`, as on p1 l10, so the word is simply "intención" and there is no hole.
   - `:43` "ello(s)": the s is written; with CR it is "ellas". `:46` "ellas" and `:47` "tanta" rest on CR, which the key does not value.
   - `:50` "calu(m)niará": the decode has a c there, so this is a corrected letter, not a supplied one.
   - `:51` "notiea": non-word. Image: blot then a 27-like sign, so "noti-ci-a".

10. **Punctuation breaks a clause** (`reading_es.md:16-17`). "…para que examine los priuilegios. Que será bien conceder…" is one clause: "los privilegios que será bien conceder a los pueblos y universidades del reyno" (compare f044 margin: "para que estos vean q mrds y gras. sera bien q S. M. haga a las ciudades y comunidades del reyno").

11. **Stale statements in the draft files.**
    - `reading_es.md:4` says "Built from `decryption_lines.txt` (key v6, unedited output)"; `:10` points to `key.json`.
    - `NOTE.md:29` says frames 41–42 were "never transcribed or used" and will be frozen first; the test has been run and reported (`heldout_f041-042/RESULT.txt`, PR #1535).
    - `NOTE.md:15` gives the v6 reading as 601 words, 51 holes; the filed `NOTES.md` says 595 words, 50 holes.
    - `NOTE.md:20` still lists the benchmark/controls rerun as to do.

12. **Key v7 is frozen and public** (sha256 a453bfbc…, held-out manifest). Every key change above makes a key v8. The held-out pass belongs to v7 only, and frames 41–42 are spent: anything v8 takes from them (fol, 81, et^4 support, 166) is in-sample and must be said so.

13. **The filed reading #1506 carries issues 2–6.** A corrected follow-up should state plainly that it corrects the filed text (plaza, digo, pues, cuidado, no nombrar, ministro), not only that it fills holes.

## 3. Holes that can be closed

With glossed or clear-folio evidence:

| Place | Draft | Proposed | Evidence |
|---|---|---|---|
| p1 l9 `110~` | [110~] | ella | 110 = ello/ella glossed many times; ~ = feminine (table above). "con que ha(b)ría en ella dos Españoles y dos [len]nos". |
| p1 l9 `mal /` | cuidado [/] los | Españoles | f070 l19, identical sequence. |
| p1 l11 `79~` | [79~] | alguna | 79 = alguna-s, f045 l8 (G, H), one gloss; ~ feminine. "y de alguna ren[ato]" (renta if `ato` is `ab`; image unclear). |
| p1 l17 `fol` | [fol] | dicho | fol + CR = "dicha" at f042 l5 (P) and f070 l20 (C, margin "Es d.e=cha"). "lo que yo hauía dicho". |
| p1 l22 `le_` | [le_] | S. M. | Image: the same underlined looped e as E_ on p2–3. "por orden de S. M." |
| p3 l4 | (dropped) | aunque S. A. | Issue 7. |
| p2 l12, p3 l6, l15, l16 | otros / ello(s) / tanto | otras, ellas, ellas, tanta | CR marker. |

By image re-reading (for Charles to confirm):

| Place | Transcribed | I read | Result |
|---|---|---|---|
| p2 l10 | Ho? | 110 | "no es razón para ello" |
| p2 l13 | 28 7= | 25 2= (the 2= is identical to l16's) | "con recados, dije que me parecía" |
| p2 l14 | ro? | it | "en dinero" from the key, no `[?]` needed |
| p2 l15 | 68? | 65 | "ellos quedarían acomodados" |
| p2 l18 | mil | nil | "del regente" |
| p3 l5 | 2d? | id | "intención" |
| p3 l27 | 118? | CR 18 | "muchas manos" (dul = mucho, f074 l9); 118 is "forzoso" in three margins and cannot be meant here |
| p3 l27 | a? | 27 | "noticia" |
| p1 l5 end | D | d (small, no tail) | "pue-b-los" from the key; `(b)` not needed |
| p1 l19 | sign omitted as a deletion | heavily inked X | "se-r-uido" from the key; `(r)` not needed |
| p3 l11 | 63 | 63 or 65, cannot tell | if 65: "lo que quisiese" |

By rule or context only (keep marked):
- `25^4` = caca by the doubling rule the draft already accepts for la^4, giving "el regente Cacacho" three times. This may be the regent Giovan Camillo Cacace, which would fit the "jornada a España" passage; I could not verify that identification and it should be checked before it is printed.
- `xw`: o-b-[xw]-do reads as "obligado". `len`: "dos [len]nos" wants a nationality. `87`, `197`, `193`, `buc`, `ben`, `val`, `Y`, `Fil … ui`, `88`: no evidence found.

## 4. Recount

Method: body of `reading_es.md` only; the six clear words ("Al Secretario Leguía vino a decirme") left out, as the cipher-words rule requires; "S. M." and "S. A." one word each; `[... 2]` counts two; a word containing any bracket is one hole.

| | Cipher words | Holes | Read share |
|---|---|---|---|
| Draft's own claim (`NOTE.md`) | 599 | 28 | 95.3% |
| Draft as marked, `[?word]` counted (README rule) | 581 | 34 | 94.1% |
| Plus the 4 supplied-letter words | 581 | 38 | 93.5% |
| Plus about 29 unmarked departures (issues 3, 8, 9) and the 2 dropped signs | 583 | about 69 | about 88% |
| Filed v6 reading, same method | 583 | 55 (61 with supplied letters) | 90.6% (89.5%) |

- The draft's 599 includes the six clear words and counts "S. M." as two words; neither changes the outcome.
- The 34 marked holes: [Y], Ono[?f]rio, [110~], [/], [len], [79~], [ato], [Fil], [... 2], [25^4]cho ×3, [fol], [le_], su[?f]ren, [197]n, [buc]es, [val], [Ho], [ben], reco[7=]dige, [?dinero], [68], re[mil], [87], b[xw]do, [?secretario], [2d], [63], [?ius]ti[vi]cada, [88], [?he], muc[118].
- The "about 29" is my tally of the words in issues 3, 8 and 9 and is an estimate. A further 12 words are read by the key but with a value the margins contradict (plaza ×3, cuidado ×2, digo ×2, pues ×2, ministro ×3).
- So: the bar is met only by counting context-only words as read, and not even then once unmarked changes are marked.
- Outlook: if the fixes in sections 2 and 3 hold on the images, roughly 20 of the 34 marked holes close on glossed or image evidence and most of the unmarked departures become key-given words. I did not rebuild the reading, so I give no figure, but it should pass 95% without context-only words.

## 5. What the English translation must change

The filed `translation_en.md` is v6. Do not update it until the Spanish is fixed; then:
- "not to nominate Regent Casanate to the post" → agreed to nominate him to the junta (issue 3); "post" → "junta/committee" three times.
- "[154] to examine the privileges; that it will be well to grant [this]" → "so that it may examine the privileges which it will be well to grant to the towns and communities".
- "[2=] care [/] them and [2=] [len] us" → "two Spaniards and two [...]" in it.
- "He told me [198]" → "He also told me"; "and of [79~] [ato]" → "and some [income]".
- "others [3=] or [4^T]" → "three or [?four] others"; "[T]" → "afterwards".
- "dispensed with care" → "the journey to Spain be dispensed".
- "I answered that, I say, His Highness" → "that since His Highness, notwithstanding what I had said, wanted to form the junta".
- "by order of [le_]" → "by order of His Majesty".
- Page 2: "very [163] circumstances" → "very particular"; "for [Ho], since" → "for it, when"; "[165] to the other lesser [ben] who came and went with [7=]" → "As for the other lesser [...] who came and went with messages, I said"; "[?money]: I say" → "money, since"; "They [68] would give accommodation [2=], without the [lu][Z] of giving them [150]" → "They would be left provided for, without the noise of giving them offices"; "unless he is called to the expedition" → "unless he agrees to the journey"; "[xw] the [193] [n^']" → "the [?secretary] Leguía, [obliged] by…".
- Page 3: "the authority of [his] minister" and the two later "the minister" → His Highness; add "although His Highness had written"; "moderate himself in it" → "in them"; "[saying] my opinion" → "from saying"; "[201] moderation" → "so much moderation"; "considering only his service" → "when I considered only his service"; "[81] I have thought" and "[199] he may know" → "[?I have] thought", "notice may be had of it".
- Keep every remaining hole in the same place as the Spanish.
