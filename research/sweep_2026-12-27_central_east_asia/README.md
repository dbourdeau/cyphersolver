# Central, South and East Asia sweep (27 Dec 2026)

Lane: Dunhuang and Turfan texts, coded Tibetan and Chinese, the Iranian world, India, early Arabic and Persian material before about
1500, looking for ciphertext nobody has read. **One row kept** (`candidates.json`), five doubtful items.

## Row

**Stockholm incantation bowl, Medelhavsmuseet** (about 5th-8th c. CE). Four circular lines, about 152 signs by our count, 22 different
signs by the editor's. T. Harviainen, *Studia Orientalia* 51:14 (1981), appendix "A cryptographic bowl text or an original fake?", pp. 24-25,
pl. 3-4 (journal.fi, free): he thinks of Aramaic letters replaced by new signs, tried to read it and failed. Plate seen.

- `scripts/bowl_unwrap.py` straightens the circular lines of the plate; `scripts/bowl_stockholm.txt` is a provisional transcription by eye
  (138 of 152 signs classed, in 18 classes, so some of the editor's 22 are merged). Reading direction and start are unknown.
- `scripts/bowl_stats.py`: 51 repeated pairs against 47.8 in shuffled lines (p = 0.18), 9 repeated triples against 8.5 (p = 0.48), no
  repeated run of four. **The sign order looks random.** That is what an invented script would give, but 138 uncertain signs cannot rule out a cipher.
- Most signs are one arch with one, two or three legs, and arches make up over half the text: another point for invented script.
- Not opened, and the first thing to check: D. J. Waller, "Curious characters, invented scripts, and ... charlatans? 'Pseudo-scripts' in the
  Mesopotamian magic bowls", *JNES* 78/1 (2019) 119-139. It may discuss or settle this bowl.

## Doubtful, not rows

- **Taiping jing 太平經, juan 104-107, the 複文 ("doubled characters")**, DZ 1101, Daozang vol. 24, 524b-541c (archive.org `daozang05_202201`, images
  0532-0549; seen). About 2,110 composite signs by our grid count; the preface says 2,128. Espesset (HAL halshs-00669890) calls them
  indecipherable. First reported as a strong find, then withdrawn: juan 92, section 136 of the same scripture says what "doubled characters" are for.
  They are written in cinnabar, swallowed and meditated on, and what each person thinks of differs and cannot be told. That is a talisman, not a message.
  Test of the parts as phrases, bottom + top: p = 0.004 on 198 distinct pairs, but p = 0.49 on a second list of 78 read before it was scored; top + bottom
  p = 0.16 and 0.24 (`fuwen_pairs.py`, `fuwen_pairs.txt`, `fuwen_pairs_heldout.txt`, text from Kanripo KR5e0002). Not repeated, so no evidence of phrases.
  Ning Tiannan's MA thesis (Ludong 2016) on how the signs are built was seen only as an abstract; Wang Ming and Wang Yucheng not opened.
- **British Museum bowls BM 91747 and 91749** (and others by the same hand): long texts in an invented alphabet with many repeated signs. Photographs in
  Waller, *BSOAS* 2019 (Cambridge Core S0041977X19000363, open access), seen. Waller takes them for invented, not coded, writing. Nobody claims a cipher, but the
  shared repertoire over several bowls would allow a test. Against a text: one line of 91749 is a single cup-shaped sign repeated about seven times,
  and many signs run into each other, so we could not segment them reliably and made no transcription.
- **Penn Museum CBS 2954**: four circular lines in "a novel alphabet", which Montgomery (*Aramaic Incantation Texts from Nippur*, 1913, p. 14) dismissed as a
  fake. Harviainen compares it with the Stockholm bowl. No photograph found; the museum site refuses our crawler.
- **Tibetan dakini script** (mkha' 'gro brda yig) in treasure texts of the 14th c. and later: by tradition only the revealer can read it. No dated manuscript before 1500 with an
  unread passage was found; web pages only.
- **Man'yoshu no. 9** (莫囂圓隣...): playful spelling, unread. Famous, and from memory only; not checked.

## Excluded

- Read or key known: Tayyibi Ismaili secret script (IIS MS 1499), Siribhoovalaya, Mahanubhava codes, Kutaksara, Tibetan seal alphabets, Lingbao
  celestial script (glossed in the canon), cryptograms (atbash and the like) in ordinary Aramaic bowls (Isbell, *JNES* 33, 1974).
- Key without a message: Wujing zongyao (already `research/wujing1044`).
- Undeciphered scripts or languages, not ciphertext: Sankhalipi, Formal Kharosthi, the Kushan unknown script, Dhofari, Nam.
- Notation: Dunhuang dance and pipa scores.
- Turfan Ch 3716: Chinese colophon with numerals, read as Old Uighur by Yakup.
- False trail: cave17.e-dunhuang.com calls P.t. 1220 and P.t. 154 "suspected encrypted text". These are machine-written notes on bad OCR of Tibetan pages.

## Routes

- Web searches in English, Chinese, Persian, Swedish: Dunhuang, Turfan, Sogdian, Uighur, Tocharian, Khotanese, Tangut, Tibetan, Mongol, Indian and
  Southeast Asian inscriptions, Pahlavi colophons and seals, Arabic and Persian alchemy and magic, Japan, bowls and amulets.
- Catalogue data searched in full for cipher words: Bodleian Tibetan (1,610 XML files), South Asian (3,112) and Senmai (1,217) TEI. Nothing. Fihrist was already swept.
- Texts searched: La Vallee Poussin's Tibetan catalogue, Turfan editions, *Dictionary of Manichaean Texts* III, 53 juan of the Taiping jing, Montgomery 1913,
  Kyoto *Tonko shahon kenkyu nenpo* (volumes 1-5, 8, 9, 11-14; files 6 and 7 did not open, 15 and 16 are not at that address).
- DECODE ("Taiping", "Daozang", "Chinese", "bowl", "Aramaic") and `known.py`: no hits.

## Blocked, and slips

- 429: OpenAlex, zh.wikisource.org. 403: OAPEN, hurqalya.ucmerced.edu, core.ac.uk. Robots refuse us: SOAS, ERA Edinburgh, kanripo.org, Penn Museum, omnia.sas.upenn.edu.
  No connection: ihp.sinica.edu.tw, dspace.ut.ee, dial.uclouvain.be, CNKI, IIS, dh.dha.ac.cn. IDP: Cloudflare.
- Slips: one call to zenodo.org/api, which its robots.txt disallows (sent together with the robots request), and one page of www.sohu.com fetched before the end of its
  robots.txt was read. Neither host was used again. For a short time two loops ran against archive.org at once.

De Gruyter answered with an empty bot check (202), so G. de Callatay and S. Moureau, "In code we trust" (*Asiatische Studien* 75/2, 2021), was not read.

## Left to do

1. Waller 2019 (JNES) for the Stockholm bowl; the museum's inventory number and a colour photograph.
2. BM 91747 and 91749: a sign list by someone used to bowl scripts, then a joint test of sign order.
3. By hand in a browser: IDP, the Penn Museum record for CBS 2954.
4. C. Minkowski, "More Notes on the Cipher in Sanskrit Manuscripts", *Berliner Indologische Studien* 11/12 (1998): not opened.
5. De Callatay and Moureau 2021 on secret alphabets in the *Rutbat al-hakim* (c. 950): check whether any manuscript has an unread coded passage.
Search stopped at 03:37, before the 06:15 limit, because the last rounds of searches gave nothing new.
