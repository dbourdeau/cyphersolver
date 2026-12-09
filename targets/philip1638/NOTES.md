# Philip IV to the Count of Siruela, Madrid, 20 November 1638 (catalogue 841, AGS EST,LEG,3594,312)

Status: in progress (read in part: 851 words, 544 sure, 241 probable, 50 restored, 16 unresolved, reading N9 of 3 Dec 2026 with Fable's independent reading integrated; below the 95% read bar. N8 of 27 Nov 2026: 868 words, 561 sure, 180 probable, 81 restored, 46 unresolved).

Contributed by Brice Dudout (Europe chiffrée), 28 Oct, 27 Nov and 3 Dec 2026. Not published.

## Document

Archivo General de Simancas, Estado, legajo 3594, no. 312 (EST,LEG,3594,312; PARES 3588323), images 01-03 (04 is the back).
PARES title "Minuta de despacho cifrada". It is a despatch entirely in cipher; only the address is in clear ("Conde de
Siruela, Pariente, … mi embajador extraordinario en Génova y a los Príncipes de Italia"). Signed "Yo el Rey", Madrid,
20 November 1638. It answers Siruela's letters of 4 and 20 October 1638.
PARES record: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3588323. Images are not reproduced here.
3594,311 (PARES 3588327) is a consulta of the Council of State on the same matter (its last page is dated 27 Nov 1638);
it paraphrases the thanks to Genoa for the episode of the French fleet and the galleys.

Subject: the negotiation with the Republic of Genoa after the French fleet tried to take galleys out of the port of
Genoa: thanks to the Republic, the dispute between the colegios and the supremos over the passes, the exchange of
prisoners, more galleys for Naples, Sicily, Genoa and Sardinia, the King's need of ports and passes for the State of
Milan, the port of Finale, and Galeazzo Giustiniani.

## System

The Genoa embassy cipher of 1638 (family of `targets/genes1638`, key K3): vowels 16-20, syllabic series of five numbers,
disguised syllables, single letters and a nomenclator of three-digit codes and underlined sigla. 312 is in the hand of
the royal chancery, which gives some signs other values than the embassy hands (ℰ = t or h, ꝓ = n, tall long-s = s).

## Key and validation

`key_K3k.tsv` (SHA-256 55df1254…), trained on declared pairs of the same chancery hand (3594,149/148, 158/157, 160/159,
151/150 pp. 1-2, 3595,308/309), frozen, then tested once on 3594,151 image 3 against its clear 3594,150 image 3, never
seen before: 0.888 of characters, 0.812 of words (normalised spelling fixed in advance; 0.877 / 0.776 without it);
200 permuted-value control keys: 99th percentile 0.313 / 0.161 (`validation/`). Two earlier frozen keys (K3h, K3j)
failed their tests (0.694 / 0.569 and 0.788 / 0.612) and were not used.
`key_K3k_read.tsv` adds values declared after the test (87 = que, 0 = a beside 0 = b, 4 = i, 22 = z, 2 = z, 7 = f,
n = z, m = p beside m = s): it is the key the reading uses (`outcome.key_file`). On 27 Nov 2026 its m line was written
`s|p`: the copy had replaced K3k's m = s by p, while the reading takes m as s in most places. ʒ = a is already in K3k.
`decryption.txt` is `key_K3k_read.tsv` applied to `transcription.txt` by `decode.py`, token by token, nothing edited
(69 lines, 1,818 tokens, 116 without a value).
`transcription.txt` (1,818 tokens, frozen 28 Oct 2026, SHA-256 568ba1dd…) keeps its French header lines.

## Reading

`reading.md`, line by line; English translation in `translation.md`. Count by `count_words.py` (one mark per word,
the weakest; a word cut at a line end counted once): **851 words: 544 sure, 241 probable, 50 restored, 16 unresolved,
307 holes, 0.639 sure**; 0.922 sure + probable; 0.981 all but unresolved (reading N9, 3 Dec 2026; see the next
section). N8 (27 Nov 2026): 868 words, 561 sure, 180 probable, 81 restored, 46 unresolved, 0.646 sure, 0.854 sure +
probable.

Recount of 27 Nov 2026, after Daniel Bourdeau's review (#1024), with one rule for values outside the validated key:
- Before: 868 words (884 when the halves of a word cut at a line end were counted apart), 742 sure, 42 probable,
  38 restored, 46 unresolved (0.855; 0.857 by the old split).
- 138 sure words that rest on a value added after the test (87 = que 48 tokens, 0 = a 82, 4 = i 18, m = p 15, 22 = z 8,
  n = z 6, 7 = f 3, 2 = z 1) are now probable, as the period-clear codes already were. The words were found by aligning
  `decryption.txt` with the reading line by line; an alignment can place a token one word off, so the figure is
  within a few words.
- 43 sure words where the reading departs from what the key gives for the signs as transcribed are now marked [x]
  (holes), among them the three Daniel Bourdeau named: L07 "si lo vno" read "[y] lo [que]", L26 "heteido" read
  "he te[n]ido", L29 "assi de" read "[año] de". The others: n (= z) read d five times (a[d]mitirla, a[d]mitirle,
  serenida[d], a[d]vierte, po[d]ría); the unvalued t read c five times (es[c]rito, a[c]reciente, es[c]ribe, es[c]-ribir,
  es[c]ribiran) and ꝯ read ge/je (reco[ge]r, re-se[je]cutando); 9 (= c) read m or n (ro[m]per, desco[m]prar, e[n]vía);
  vowels changed (p[e]lo, qu[i]ero, com[u]nicar, algun[o]s, cas[o], re[u]nidas, [e]stas, cu[a]rtel, aqu[í] twice,
  est[a]r for 2 = z, [se] for 38 = so); letters added (te[n]dido, ente[n]der, [a]cuerdo, [l]o, di[fe]rencia for the
  unvalued exo, [i]nstant[e], [pre]cisamente); S̲ = genovesado read genoves[es] twice; whole words not given by the key
  ([entendiendo] for "en se g u n do", [esa] for "s h|t a", [hallado], [t]as for 32 = ci).
- ʒ = a is in K3k (line 193), so its words stay sure.
Before 27 Nov (reading C07, 28 Oct): 758 sure, 8 probable, 57 restored, 61 unresolved, by the old split.

## Fable reading of 11 Nov 2026, integrated 3 Dec 2026 (reading N9)

An independent reading by Fable (Anthropic API, 11 Nov 2026; it saw no image and received the transcription, K3k,
K3k_read, the C07 reading and the declared pairs 148/149, 150/151, 308/309) proposed about 65 values in five levels
and about 30 transcription corrections. It is not independent of C07 (C07 was among its inputs), so no word becomes
sure because Fable agrees with us. Rules used for N9:
- a value from Fable alone is marked {x}; a word whose sign was corrected on the image is marked {x} too (one reader,
  an AI agent, not a person);
- a value that contradicts a period clear is left out;
- the frozen `transcription.txt` (SHA-256 568ba1dd…), `decryption.txt` and both key files are unchanged; the image
  corrections are listed below and in "## Transcription doubts".

**Values taken from Fable** (all {x}): 304 puerto (×4), 282 ocasión (×2), 168 emperador, 236 libertad, 324 cuando,
149 después, 113 conformidad (zones of the nomenclator, which runs in alphabetical order: Fable measured 0.995
agreement between code and initial, against at most 0.71 for shuffled lists); the two-digit syllable grid 62 fin,
64 fun, 65 man, 70 ban, 76 den, 81 ten (K3k has 81 = te; ten fits 4 of 4: tenido, intentaron, entender, entendido);
86 = qui beside que (quiero ×2, quien, aquí ×3); n = d (admitir ×2, advertido, advierte, Serenidad, podría,
esquadras; none gives a word with z, the value in key_K3k_read); bis armada and 160 embajador (L36 only) from the
consulta 3594,311; P̲ Génova (×3), H̲ gracias (×3), nos trata(r) (×5, in place of "usar"), pul vuestra (×3), clu bien
(×2), pel vos (×2), nafs = tengo / tenga without "que" (×3; the K3k value "que tengo" comes from the embassy hands and
gives no sentence here).
Fable's reading of the passages also replaces several unmarked words of N8 that built no sentence: L01 "del estado"
(41 8 179 = de-l estado, not "de los Estados"), L21 "en segundo ... la tiene [ro]ta conmigo", L27 "mi bisagüelo [lo]s
libró", L28 "[y]o les defendí desta misma tiranía", L36 "se casual la junta" (36 30 39 50 = se ca su al, all K3k),
L57 "se haga un hospital", L60 "vos irés e[je]cutando".

**Left out:** 191 Francia stays [Francia] (restored): 3594,146 has 191 = luego in its period clear (Medina de las
Torres); C̲ guerra stays restored (K3k writes guerra with another sigil); lest is restored [socorrer] (Fable gives
alternatives); 160 in L44, pul and 238 in L64 (Fable: no sentence); the codes Fable left open (A̲, 264, 300, 100, 258,
197, 392, cli, cla, loc, lis, bus, vn, 6); bat in L02 (Fable: "hallan"): the image shows bat; 88 in L17 (Fable: 85/86
que): the image shows 83, a code without a value (read [que]); 47 in L12 (Fable: "o li"): the image shows 43;
2 in L51, 27 in L63 and 9 in L67-68 (Fable: ʒ, 20, 0, 8): the image shows the signs as transcribed, or cannot settle
them, so those words stay restored.

**Image check of 3 Dec 2026** (PARES 3588323, images 01-03, 963 px; crops enlarged; not reproduced here). Of the 33
places of 11 Nov, 31 were looked at (L64 at hi pul 238 and L65 were not: no question of sign shape); with the two of
27 Nov, every place but those two has now been seen.
Signs read otherwise than in `transcription.txt` (the words they touch are {x}):
- L07 `208 37 48 x ho` is `208 37 43 x ho`: habiendo sido uno (Fable's prediction);
- L12 `A̲ 15 47 85 43` is `A̲ 15 43 85 43`: "‹A̲›[t]odo quedo advertido" (Fable: o li quedo);
- L16 `lat` is `lac` = Sicilia, the value of 3594,149 with its clear 148 (Fable's prediction);
- L17 `88` is `83` (a code without a value; not Fable's 85/86);
- L29 `65̊` is a crossed 25 with a first stroke before it (625 or 25): the year 1625 of the Franco-Savoyard attack on
  Genoa (Fable's prediction);
- L42 `263` is `269` = Nápoles in K3k: "tomado en Nápoles" (Fable had "en mente", without a sentence);
- L43 `λ 16 ℰ 45 an 3 ℰ 18` is `λ 16 ꝓ 45 an 3 ℰ 16`: "En la parte" (Fable's prediction);
- L47 `ilt` is `nlt` (no dot, first stroke n): nlt = avisa in K3k, "se os avisará" (Fable's prediction; L50 ilt has
  its dot and is aunque);
- L57 `39 m 20 8 46` is `39 ut 20 8 46`: ut = mu in K3k, "que alargue su muelle" (Fable had ‹pelle›);
- L59 `+` is `4` (= i): "un instant[e]".
Signs confirmed as transcribed: L02 bat, L13 no sign between 43 and 255 (do[y]), L22 ge (same form as ye in L03, so
read re: precisamente), L36 36 30 39 50 45 222, L39 265 m, L41 166 25 mal, L45 238, L51 2, L56 vn, L58 3 with a
small r above (ce[rr]ado), L60 pel 11 ye λ ℓ (no sign missing: irés), L63 27, L68 9. Still open on the image: L52 the
second figure of ℰ 1? is cut by the page edge (15 would give tomar); L67 the sign after 321 (9 or a).

## Nomenclator codes read through contemporary clears (27 Nov 2026)

Each code below was found in another letter of the same cipher that has a contemporary clear copy, at the same place
in the text (`nomenclator_alignments.tsv` gives the piece, line, cipher context and clear words):
106 consideración, 311 posible, 154 dicho, 293 príncipe, 75 dan, nef(s) teniendo, 262 ministro, gor carta,
nas también, mal satisfacción, 117 conveniente, 208 habiendo. The values V̲ galeras, 94 camino, 251 Milán, 321 cuanto
and 167 ere (read from the sense in C07) are confirmed the same way.
These words are marked probable, not sure: the values are outside the validated key K3k (same rule as duben1764,
27 Nov 2026). Making them sure would need a new key tested on a clear not used yet.
The pairs come from legajo 3594 (1638) and from 3595,308/309 (Leganés to Olivares, Asti, 24 July 1639), which is
another legajo but the same cipher; its clear pages 309 images 06-08 were read for this.
New cipher transcriptions made for this, each before its clear was opened: `alignments/3594-165_cipher.txt` (clear
3594,164), `alignments/3595-308_img03_cipher.txt` (clear 309 images 05-06). `alignments/3594-169_img02_l16-27_cipher.txt`
was transcribed after its clear 3594,168 had been seen (in Oct 2026).

**One contradiction.** In 3594,146 (Medina de las Torres), "se le remitiría 191" is "luego" in the clear 3594,145.
In 312 the five uses of 191 need "Francia" (el rey de 191, el residente de 191, la armada de 191); the image shows 191.
The royal chancery may use this code otherwise. It stays [Francia] (restored).

**Erratum for genes1638.** `targets/genes1638/key_K3f.tsv` has "97 = camino". The group in 3594,143 image 2 line 3 is
the same glyph "9ʒ" with a bar as the 4 of "43" on that line, and unlike the 7 of 17, 27, 37: it is 94, as in 3594,147
("en el 94 que podrá tomar" = "en el camino que podrá tomar"). The frozen key file is left unchanged; 94/97 is not used
in 3594,156.

## Transcription doubts

The 33 places flagged on 11 Nov 2026 (`A-REVOIR-IMAGE`, from the decode, before the image was looked at). Two were
checked on the image on 27 Nov 2026 and 31 on 3 Dec 2026 (results in the section above; the entries below are those
of 27 Nov and are kept as they were). The PARES images are 963 px wide.
- 36 bat ꝓ (L02) - read: bat (= razón); not checked on the image; checked: decode; a sigil other than bat ("hallan") would fit the sense
- 208 37 48 x ho (L07) - read: 48; not checked on the image; checked: decode; 43 for 48 would give "sido uno"
- A̲ (L07, L12, L13) - read: A̲, unresolved; not checked on the image; checked: decode; three uses that one value does not fit; L13 may be H̲
- A̲ 15 47 85 43 (L12) - read: as transcribed; not checked on the image; checked: decode; 15 47 (o li) to look at
- du (L13) - read: du; checked: image, decode; the image shows du (27 Nov 2026); clu (bien) was the expected reading
- 43 λ 255 (L13) - read: as transcribed; not checked on the image; checked: decode; a sign (11 = y) may be missing
- 392 20 ℓ (L14) - read: 392; not checked on the image; checked: decode; a code over 326 is out of the code's zone
- lat, 16̊ 18̊ 10̊ 16̊ (L16-17) - read: as transcribed; not checked on the image; checked: decode; lat may be lac; crossed figures
- 88 33 r 166 (L17) - read: 88; not checked on the image; checked: decode; 85/86 (que) for 88 (de) would give "y que con efecto"
- 8 V̲ ℓ 0 ha 26 33 / 15 6 (L17-18) - read: as transcribed; not checked on the image; checked: decode; builds no sentence; 8 and 6 letters or figures
- go (L21) - read: go; checked: image, decode; the image shows go (27 Nov 2026); yo (la tiene rota conmigo) was the expected reading
- ge (L22) - read: ge; not checked on the image; checked: decode; ye would give p-re-cisamente
- 51 ins 41 65̊ (L29) - read: as transcribed; not checked on the image; checked: decode; a sigil for año, and a crossed 25 for 65, would fit
- 36 30 39 50 45 222 (L36) - read: as transcribed; not checked on the image; checked: decode; "se ca su al la junta" builds no sentence
- 265 m (L39) - read: as transcribed; not checked on the image; checked: decode; "nuevos" or "de nuevo"
- 166 25 mal 41 45 ℓ H m 3 32 0 ℓ (L41) - read: as transcribed; not checked on the image; checked: decode; builds no sentence
- 20 r 263 (L42) - read: as transcribed; not checked on the image; checked: decode; "en mente" ends a sentence badly
- λ 16 ℰ 45 an 3 ℰ 18 (L43) - read: as transcribed; not checked on the image; checked: decode; ℰ for ꝓ/r and 18 for 16/20 would give "En la parte"
- 0 20 ℓ ℰ 16 160 (L43-44) - read: 160; not checked on the image; checked: decode; 160 (embajador) gives no sentence here
- 238 (L45, L64) - read: 238 (= liga); not checked on the image; checked: decode; the same code in two places that read differently
- ilt ya (L47) - read: ilt; not checked on the image; checked: decode; nlt (avisa) would give "se os avisará"
- ℓ H 2 3 (L51) - read: 2; not checked on the image; checked: decode; ʒ for 2 would give es-t-a-r (the reading marks est[a]r)
- ℰ 19 at 3 (L52-53) - read: 19; not checked on the image; checked: decode; 15 for 19 would give "tomar acuerdo"
- 36 vn 33 r (L56) - read: vn; not checked on the image; checked: decode; a verb is expected (reading [van])
- 0 45 3 c x 20 39 m 20 8 46 (L57) - read: as transcribed; not checked on the image; checked: decode; builds no sentence
- 31 3̊ 0 43 (L58) - read: as transcribed; not checked on the image; checked: decode; crossed 3 as rr? (reading ce[rr]ado)
- x r + r ℓ mab (L59) - read: +; not checked on the image; checked: decode; the sign + (in?) for "un instante"
- pel 11 ye λ ℓ (L60) - read: as transcribed; not checked on the image; checked: decode; a 4 or g (i) may stand before ℓ
- un 27 75 (L63) - read: 27; not checked on the image; checked: decode; 20 for 27 would give "puedan escribir"
- at hi pul 238 (L64) - read: as transcribed; not checked on the image; checked: decode; builds no sentence
- 20 9 27 ʒ; t ye ℰ 20 r 32 ʒ (L65) - read: as transcribed; not checked on the image; checked: decode; 9 as ꝓ (e-n-bía, reading e[n]vía); ℰ as n/tt in credencia
- 321 9 48 (L67) - read: 9; not checked on the image; checked: decode; 0 (a) for 9 would give "en cuanto a lo que toca"
- 33 9 m ya 3 (L68) - read: 9; not checked on the image; checked: decode; 9 as 8 (l) would give desculpar (reading desco[m]prar)

## Remaining gaps

- 32 codes with no attestation in a letter with a clear - blocker: open-codes; 15 of them now have a value from
  Fable's reading or from the image (282, bis, P̲, 236, 168, 324, 160 in L36, pul, clu, 64, 76, pel, 113, 149, and lat,
  which the image shows as lac = Sicilia), counted probable; still open: A̲ (×3), cli, 392, 6, go, lest, lis, cla, loc, bus, 160 in L44, 264, 300, 100,
  258, 197, 83, vn; most are words of the royal voice that the ambassadors' letters to the King do not use, and no
  other royal despatch in this cipher with its clear copy is known
- 241 probable words (61 more than in N8): 138 rest on the values added to the key after the test, most of the new
  ones on values from Fable's reading of 11 Nov 2026 alone - blocker: no-key-material; making them sure needs a new
  key, with these values in it, tested on a clear not used yet
- ten signs read otherwise on the image on 3 Dec 2026 by one reader (an AI agent) - blocker: not-attempted (by a person); the words
  they touch are probable until a person looks at the same places; `transcription.txt` is left frozen

## Escalation

- [x] siblings: every 1638 cipher letter of EST,LEG,3594 with a clear copy (142-169, 164 fetched 27 Nov) and
  3595,308/309 searched for the codes of 312 (27 Nov 2026); Siruela's letters of 1639 in EST,LEG,3595 marked
  "Descifrada" (116, 117, 128, 130 checked) are clear deciphered copies only, with no cipher original next to them
- [x] clear-pages: consulta 3594,311 (all four images): crib for 282, bis, P̲, 160 only
- [x] known-keys: the Rome embassy keys of Philip IV (philippe4-rome-1643, OSUNA CT.2 and CT.7, letters to Siruela in
  1644-45) have another nomenclator (88, 250, 294 differ) and were not used; genes1638 K3f is the same family
- [ ] print: no edition of the despatch searched beyond the PARES record and catalogue 841
- [x] key-rebuild: K3k learnt on declared pairs and frozen before its held-out test (K3h, K3j failed); values added
  after the test are in key_K3k_read.tsv and count as probable; alphabetical bracketing of the nomenclator and the
  syllable grid (Fable, 11 Nov 2026) used for reading N9, values counted probable
- [ ] retry: the unread groups were regraded with Fable's values on 3 Dec 2026 (reading N9) but not with a new
  tested key; not yet tried either: the original sent to Genoa and
  Siruela's own papers

### Integration check of reading N9 (3 Dec 2026, maintainer review round 5, PR #1205)

Reproduced: `count_words.py` gives 851 words, 544 sure, 241 probable, 50 restored, 16 unresolved (0.639 sure, 0.922
sure + probable). Every word that is unmarked in N9 but was not sure in N8 (L01 "del estado", L21 "en segundo ...
conmigo", L25 "otras", L27 "bisagüelo ... libró", L36 "casual", L57 "su", L60 "irés", ...) was checked against
`decryption.txt` and `key_K3k.tsv`: each rests on validated K3k values, none on a value from Fable alone or on a sign
corrected on the image (L07 "uno" is `x ho`, the corrected 43 is in {sido}). The frozen files are unchanged. Still
doubtful as Spanish: L36 "haciendo se casual la junta", L44 "me conforma", L45 "hechos estos ligas", L64 "la
mani‹pul› liga". The images were not compared by the reviewer; the ten image corrections rest on one reader (an AI
agent), as the gap above says.
