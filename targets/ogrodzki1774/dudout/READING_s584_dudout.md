# s584 (ZbPop 84 scan 584, letter No 1, Warsaw 8 Oct 1774, Ogrodzki to Psarski): a reading with word division and an English translation

Brice Dudout, working with Claude (Anthropic), 7 Dec 2026. AI work; no person has checked it against the image.

Built on Malcolm McBratney's work in this folder: his Spa key (`../key/key_spa_v5.tsv`, which takes in three values from our
cross-check of 4 Dec), his transcription `../transcription/r5/tx_s584_v2.txt`, his decoder `../scripts/decode.py`, and his
blind passes and judges (R4, near-miss, freshB). The NOTES say what was still owed for page B: "No reading with word division and
no translation of page B exists, so no word count was made". This file gives that reading, its translation and a count by words.

- Transcription: `tx_s584_dudout.txt` (lines 1-17). It is tx_s584_v2 with 11 groups changed after a fresh look at the image, each
  listed in its header; 10 of the 11 agree with the 2-of-4 consensus of `../freshB_6Dec2026/score/s1_convert/tx_s584.txt`.
  Line 1 (not a test line) is added because the sentence begins there.
- Decode: `python ../scripts/decode.py ../key/key_spa_v5.tsv tx_s584_dudout.txt --dash ignore`. Key v5 unchanged; no value is
  added. Line-initial dashes are read as line marks (the frozen "cut" rule would cut 687 swoy to "woy", 155 le to "e",
  345 si to "i", 698 WPan to "Pan" at line starts where the whole value is needed).
- Marks: plain = sure; `{word}` = probable (one group a likely clerk slip, or a value that needs one more letter);
  `[word]` = restored (letters supplied); `‹codes›` = unresolved, codes given as written.

## Reading (Polish, French passage in italics), by cipher line

L01 {Durand} rad będąc okazyi oświadczenia WPanu
L02 swoiey przyiaźni, nie może dać lepszego iey dowodu, y
L03 przyiemnieyszym uczynić mięszkanie w Paryżu, jak za-
L04 lecając go Hrabi de ‹1035›; *et pouuant compter que ce
L05 Ministre fera de uotre personne tout {le} [cas pos-]
L06 -sible*. Chciał wiedzieć Durand, jeżeli WPan nie masz jakiego
L07 sekretnego zlecenia do Dworu Jego; a jako iest dobrym
L08 WPana przyjacielem, Hrabia de Vergennes zaś jemu życzliwym, {tak} spodziewać się
L09 ‹620c 388›, że da szczere dla WPana przed nim świadectwo, myśl-
L10 -ąc, że możesz nay lepiey informować onego o prawdziwym ‹684 1010›
L11 wszystkich rzeczy w Polszcze. Jest w Paryżu monsieur
L12 Monet, który tu był w domu Xięcia Woiewody Rus-
L13 -kiego, a podobno czas bezkrólewia przysłany do posła ‹1019 79 109›
L14 de Paulmy; ten miał od Króla Jego Mości zlecone interessa
L15 y List kredencyalny do Xięcia {d'Aiguillon},
L16 po oddaleniu którego, lubo nie akkredytowany {do} Hrabia de Vergennes, jednak
L17 {kontynuuie} korrespondencyą; z nim się WPan poznay, aby mu {pokazał} … (continued on the next page)

## Translation

Durand, glad of the occasion to show you his friendship, can give no better proof of it, nor make your stay in Paris more
pleasant, than by recommending you to Count de ‹1035›; *and you may count on this Minister showing your person
every [possible regard]* ("faire cas de": to esteem). Durand wanted to know whether you have any secret commission to his Court; and as he is a good
friend of yours, and Count de Vergennes well disposed to him, so ‹620c 388› hope that he will give a sincere testimony for you
before him, thinking that you can best inform him of the true ‹684 1010: state?› of all things in Poland. There is in Paris a
Monsieur Monet, who was here in the house of the Prince Palatine of Ruthenia, and who, it seems, at the time of the interregnum
was sent to the ‹1019 79 109: French?› envoy de Paulmy; he had from His Majesty the King the business in hand and a letter of
credence to the Duke d'Aiguillon; since whose removal, although not accredited to Count de Vergennes, he nevertheless continues
the correspondence. Make his acquaintance, so that he may show him … 

Persons: Durand, French minister at St Petersburg 1772-75; Vergennes, French foreign minister from July 1774; d'Aiguillon, his
predecessor (dismissed June 1774); Paulmy, French ambassador in Warsaw 1760-64; the Prince Palatine of Ruthenia is August
Aleksander Czartoryski; the interregnum is 1763-64; Monet is the King's cabinet secretary (ZbPop 454: "MM. Monet et Glayre").
The dates fit a letter of 8 Oct 1774.

## Words not sure, and why

| line | word | mark | why |
|---|---|---|---|
| L01 | Durand | probable | 77 du, 319 ra, 124 ię, 68 d: 124 is clearly written; 174 n is needed. The name is written in full at L06 (77 319 173 69). |
| L04 | ‹1035› | unresolved | 1035 Prusacy, clearly written; a count's name is needed (Vergennes is 1056). |
| L05 | le | probable | 151 l alone. |
| L05-06 | cas possible | restored | 51 ca, then 139 iz, 111 h, 138 iw (no sense), then 345 si, 38 b, 155 le. "le cas possible" is the French idiom; "cas" and "possible" count as restored. |
| L08 | tak | probable | 689 Także cut by a = "Takż"; "jako ... tak" is the sentence frame. |
| L09 | ‹620c 388› | unresolved | 620 holds a 2 (a null by rule 1), but carries a c; 388 zy. A verb such as "można" is expected; neither group gives it. |
| L10 | ‹684 1010› | unresolved | 684 starać; 1σ1σ = 1010 Gdańsk, 1018 Litwa or none. "stanie" (state) is expected. |
| L13 | ‹1019 79 109› | unresolved | 1019 Moskwa (clearly written, as Malcolm checked), 79 e, 109 gu. Paulmy was the French envoy, so "francuskiego" is expected (1009 Francuski + e + 108 go would give it); two slips would be needed, so not counted. |
| L15 | d'Aiguillon | probable | 69 d, 7 a, 109 gu, 100 g, 363 u, 130 il, 151 l, 185 o, 173 n: "d'Agu-guillon"; with 119 i for 109 it is d'Aiguillon. |
| L16 | do | probable | 70 da is written; 76 do is expected ("akkredytowany do Hrabi"). |
| L17 | kontynuuie | probable | 543c is clearly written (a plain 4) and gives "iakim kolw"; 583 koniec cut by c gives "kon", then 360 ty, 183 nu, 361 u, 123 ie. |
| L17 | pokazał | probable | 311 po, 143 ka, 381 za, 151 l; the first figure of 381 may be a 2 (a null). The word may run on to the next page. |

Line-initial dashes, the 11 nulls (22, 12, 220, 32, 42, 21; 620c is listed above) and the punctuation codes 833 ";" and 834 "."
are not words.

## Count (by words, the README read bar)

| part | words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|---|
| L02-L17 (page B as judged) | 143 | 131 | 6 | 2 | 4 | 0.916 |
| L01-L17 (whole cipher of the page) | 149 | 136 | 7 | 2 | 4 | 0.913 |

Sure + probable: 137/143 = 0.958 (page B). Counting: each plain word once; "Hrabia de Vergennes" (code 1056) counts as three
words; each `‹…›` counts as one word. The counter is `count_words.py` (below).

By words, page B is therefore read in part: 131 of 143 sure, under 95 %. The blind judge's 337/352 = 95.74 % (freshB) is a share of
groups and stays as recorded; this count does not replace it. The sense is continuous from L01 to L17 with four holes.

`python3 count_words.py` on `count_s584_text.txt` (output `count_words_out.txt`).
