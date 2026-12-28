# SWET-Latin Radiogram No. 302 — German Reading (27 April 1921, Catalogue #9082)

**Route:** Louis P. Lochner (Federated Press, Berlin) via Viktor Kopp (Berlin) → Georgy Chicherin (Moscow), for Santeri Nuorteva or Ludwig Martens  
**Source:** CAW-WBH (Warsaw), NDWP Division II, I.301.8.660, part 4, PDF pp. 52–53 (`nr 400 berlin 381 - tschitscherin moskau funkspruch nr 302 vom 27 april 1921 swet.`, closing `kopp ar`). Verbatim transcription from David Oranchak (`9082.txt`).  
**Key:** Frozen `targets/swet1921_latin/key.tsv` (80-cell) and `targets/swet1921_latin/extended_key.tsv` (90-cell, unchanged) + novel 21-column transposition **Order `056`** (`order_056.txt`, first broken ciphertext-only on `#9152` `swet1921no159a`, PR `#4518`, Zenodo `25698269`).

---

## Unedited Mechanical Output

- **Frozen 80-cell `targets/swet1921_latin/key.tsv` (`decryption.txt`, `150/157 = 95.54%` pairs mapped, `7` `?`):**
  > `fuernuortevaodermartens.kostellotelegra?iertauschi?aisodop?lpunktteilebillha?woodmos?aumitdassdashoechstegerichtder?reigtenstaatenseinerueckkernachleavenworthbefohlenhat.wannkehtereduru?ck.loschisp.lochnerfederpressberlin`

- **Frozen 90-cell `targets/swet1921_latin/extended_key.tsv` (`156/157 = 99.36%` pairs mapped, `1` `?` — confirms `27=ph`, `35=c`, `91=pe`, `98=y`):**
  > `fuernuortevaodermartens.kostellotelegraphiertauschicaisodoppelpunktteilebillhaywoodmosphaumitdassdashoechstegerichtder?reigtenstaatenseinerueckkernachleavenworthbefohlenhat.wannkehteredurucck.loschisp.lochnerfederpressberlin`

---

## Word-Divided German Reading (with minimal bracketed restorations)

⟨Berlin → Moscow · Radiogram No. 302 of 27 April 1921 · SWET-Latin · Viktor Kopp relaying Louis P. Lochner → Chicherin for Nuorteva / Martens⟩

Fuer Nuorteva oder Martens. Kostello telegra[ph]iert aus Chi[c]a[g]o Dop[pe]lpunkt teile Bill Ha[y]wood Mos[k]au mit dass das hoechste Gericht der [Ve]re[in]igten Staaten seine Rueckke[h]r nach Leavenworth befohlen hat. Wann keh[r]t er [z]uru[e]ck. Lo[u]is P. Lochner Federpress Berlin

*(Normalized German: «Für Nuorteva oder Martens. Costello telegraphiert aus Chicago: „Teile Bill Haywood, Moskau, mit, dass das Höchste Gericht der Vereinigten Staaten seine Rückkehr nach Leavenworth befohlen hat. Wann kehrt er zurück?“ Louis P. Lochner, Federpress Berlin.»)*

⟨Kopp ar⟩

---

## Strict Verbatim Whole-Word Counts (36 Cipher Words)

Both table counts are reported transparently across all **36 words** (`fuer`, `nuorteva`, `oder`, `martens`, `kostello`, `telegraphiert`, `aus`, `chicaiso`, `doppelpunkt`, `teile`, `bill`, `haywood`, `mosphau`, `mit`, `dass`, `das`, `hoechste`, `gericht`, `der`, `?reigten`, `staaten`, `seine`, `rueckker`, `nach`, `leavenworth`, `befohlen`, `hat`, `wann`, `keht`, `er`, `edurucck`, `loschis`, `p`, `lochner`, `federpress`, `berlin`):

- **Frozen 80-cell `targets/swet1921_latin/key.tsv` (`150/157 = 95.54%` pairs mapped, `7` `?`):**
  - **26 / 36 words (`72.22%`, 10 holes)** counting phonetic German `kostello` as table-exact (frozen 80-cell `key.tsv` lacks `c`; the 10 holes are `telegra?iert`, `chi?aiso`, `dop?lpunkt`, `ha?wood`, `mos?au`, `?reigten`, `rueckker`, `keht`, `eduru?ck`, `loschis`).
  - **25 / 36 words (`69.44%`, 11 holes)** if `kostello` is counted against English *Costello*.
- **Frozen 90-cell `targets/swet1921_latin/extended_key.tsv` (`156/157 = 99.36%` pairs mapped, `1` `?`):**
  - **29 / 36 words (`80.56%`, 7 holes)** counting `kostello` as table-exact (`27=ph` resolves `telegraphiert`, `91=pe` resolves `doppelpunkt`, `98=y` resolves `haywood`; the 7 residual holes are `chicaiso`, `mosphau`, `?reigten`, `rueckker`, `keht`, `edurucck`, `loschis`).
  - **28 / 36 words (`77.78%`, 8 holes)** if `kostello` is counted against English *Costello*.
