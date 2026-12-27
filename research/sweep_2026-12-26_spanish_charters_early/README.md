# Cipher signatures in Visigothic charters before 1100: pilot sweep (26 Dec 2026)

Pilot for the "oldest unread ciphertext" search. Question: do scribes or witnesses of Spanish charters dated before 1100 sign in a
cipher that no edition reads? About 175 images were viewed (limit 200), covering 160 catalogue entries.

## Result

**No unread cipher signature was found, so `candidates.json` is `[]`.** Five charters carry a cipher signature. All five are from Arouca
(Portugal), all five are read with known systems, and the 1867 edition (*Portugaliae Monumenta Historica*, Diplomata et Chartae, "PMH")
already prints all five, as plain text.

| Charter | As written | Reads | System |
|---|---|---|---|
| Arouca (PT/TT/MSMAR) CE1/06, 1 May 1070 | `C ǂ ж ɔ N a ⁝ Γ P N C B ẏ Θ N P ⁝ C ʒ P ẏ Γ C ẏ Θ` | [Sindea] presbiter scripsit | Greek letters |
| Arouca CE1/07, 10 Aug 1077 | `g XL d XXX n XL   n XL t L XXX t` | Godino notuit | vowels as tens |
| Arouca CE1/11, 24 Sept 1083 | `G XL D XXX N L S   PR XX SB XXX T XX R` | Godinus presbiter | vowels as tens |
| Arouca CE1/12, 20 Mar 1085 | `Godin⁹ ⁝ Γ P Ħ C B ẏ Θ Ħ P scripsit` | Godinus presbiter scripsit | clear, with one word in Greek letters |
| Arouca CE1/08, 20 Nov 1078 | `Pelagio peccatori n[XL]` | Pelagio peccatori no(tuit) | vowel as tens, abbreviated |

- 1070: "presbiter scripsit" is certain. The signs of the name each occur once, so the name rests on the printed readings
  (PMH "Sindea", Ribeiro "Sindia"). Viterbo's plate of it (*Elucidário* I, Est. 1 no. 4) was not seen.
- 1085: neither PMH nor Ribeiro's list of cipher signatures says that this word is in Greek letters. That is an observation, not a new
  reading. The later literature (De Luca 2017 above all) was not checked for it.
- PMH prints "scripsit" at the end of the 1083 signature; it was not seen in the cipher signature itself.

### One sign left undetermined

**PT/TT/CSC/1DP01/004, 22 July 974** (Ovecus Garseani gives villa Santa Comba to Lorvão; PMH no. CXIV). To the right of the witness lists is
a drawn rectangle with diagonal strokes and two rows of small letters or signs. The lower row looks roughly like `ð V O C X t O`; the
upper row cannot be made out. PMH prints all the subscriptions and does not mention the sign. The only online image is 1024 x 725 px, and
the sign is about 160 x 70 px in it, too small to transcribe or to test against an alphabet. The same charter has a second framed
sign, a square grid monogram among the witnesses, so this one may well be an ordinary framed signum too.
It is not in `candidates.json` because nothing shows that it is cipher. A larger photograph from the archive would settle it.

### Looked like cipher, but is not

- The small letters in Bishop Petrus's signum (Braga 1074, MAB/M01/10; Coimbra 1090, CSC/1DP01/032) are plain `nec mutetur`. PMH
  prints the 1074 one with a question mark; the 1090 charter has the same words in the same signum and confirms it.
- The boxed sign on Santo Estevo 1561/1 and 1561/2 (921) is a name monogram beside a clear "notuit".

## Alphabets and sources

| File | System | Source |
|---|---|---|
| [`keys/key_neume_alphabet.tsv`](keys/key_neume_alphabet.tsv) | Neume-like signs | Bischoff no. 126; tables in Muñoz 1919 pp. 85-88 and *Paléographie musicale* I p. 38; Galende 2009 |
| [`keys/key_vowels_tens.tsv`](keys/key_vowels_tens.tsv) | Vowels as X, XX, XXX, XL, L | Bischoff no. 132; García Villada 1923 p. 213; Ribeiro |
| [`keys/key_vowels_dots.tsv`](keys/key_vowels_dots.tsv) | Vowels as 1 to 5 dots | Muñoz 1919 p. 87; García Villada 1923 p. 213 |
| [`keys/key_greek_letters.tsv`](keys/key_greek_letters.tsv) | Latin in Greek letters | Read here from the two Arouca charters |
| [`keys/key_other_systems.md`](keys/key_other_systems.md) | Reversal; ornaments that are not cipher | as noted there |

The neume table describes shapes in words from the printed plates. No charter viewed used that alphabet, so it is untested here.

- Bischoff 1954, [Übersicht über die nichtdiplomatischen Geheimschriften](https://www.mgh-bibliothek.de/dokumente/b/b023446.pdf)
- Muñoz y Rivero, [Paleografía visigoda](https://archive.org/details/paleografavisi00mu) (1919 printing); García Villada, [Paleografía española](https://archive.org/details/paleografaespa01garcuoft) (1923); [Paléographie musicale I](https://archive.org/details/palographiemusic01macq) (1889)
- Galende Díaz 2009, [article on medieval Spanish cryptography](https://www.ucm.es/data/cont/docs/446-2013-08-22-9%20juanc.pdf); Mendo Carmona 1997, [León](https://ebuah.uah.es/dspace/handle/10017/7524); Castro Correa, [thesis](https://www.tdx.cat/handle/10803/134670); [ELEM 2021](https://revistas.ucm.es/index.php/ELEM/en/article/download/75420/4564456557441/4564456616618); [Maia 2023](https://revistas.usal.es/uno/index.php/Studia_H_Historia_Medieval/article/download/31305/29286)
- J. P. Ribeiro, [Dissertações, T. IV P. I, pp. 105-107](https://archive.org/details/dissertaeschron03unkngoog): list of Portuguese cipher signatures; [PMH, Diplomata et Chartae I](https://archive.org/details/portugaliaemonumentahistoricadipv1) (1867)
- **Not read:** Millares Carlo, *Tratado* (loan copies only); De Luca 2017 (doi 10.1017/S0261127917000018, paywalled), whose Appendix 2 is described as a
  list of the known cryptographic charters. That appendix is the best single check on everything here.

## Flagged charters

Cipher signatures that the literature reports, and already reads:

- **Spain:** Gundisalbus (AHN Clero 884/21, 1082); Ruderigus (León Cathedral 552, 992); Vivi (León 934 and 957, 1034 and 1037); Sonna (Oña, 1045);
  the bishop Pelagius monogram (León, 1081); and the undated examples in Muñoz and García Villada (Petrus, Didacus, Ramirus, Martinus,
  Ciprianus and others). No image of any of these could be reached.
- **Portugal (Ribeiro):** Sindia, Godinho 1077 and 1083 (all seen, above); Godinho, era 1083 (1045), Arouca (not matched to a cipher
  signature on any image seen); Aloito 1008, Moreira (PMH no. CXCVIII, "Aloitus notuit"; not online); Cidi, Livro Preto of Coimbra f. 202v
  (cartulary copy; PMH no. CCLXXV reads it); Ranemiro 1070, Moreira, in signs of the scribe's own (PMH no. 487, "ranimirus presbiter notuit"; not online). After 1100: Pelagio,
  Ramiro, Arias, Fernando, and Pedro (1129, own signs).
- Ranemiro's is the most interesting one left, because its signs are not one of the known systems. It is still read in print.

## Charters seen

"None" means that no cipher signature was seen at about 1,500 px width. The viewing script trimmed the edges of some images; the trimmed
ones were checked again untrimmed. It does not cover the backs, or parts lost or faded.

### Torre do Tombo, Lisbon (Digitarq)

Every item-level record dated 800 to 1099 that the portal lists with images, except one modern map with a wrong date.

| Date in catalogue | Charter | Cipher signature |
|---|---|---|
| 0882-03-27 | [PT/TT/MSPC/01/000001](https://digitarq.arquivos.pt/documentDetails/cbe870fb97bb46f289609a5247304a2e) | Knot and flower ornaments only |
| 0883-12-22 | [PT/TT/MSMAR/CE1/01](https://digitarq.arquivos.pt/documentDetails/ad20349403fb49298ec30b7c16975bbe) | None |
| 0897-02-09 | [PT/TT/MSPP/012/0001/1](https://digitarq.arquivos.pt/documentDetails/05023365b7dd497e8b50b438aec40433) | None |
| 0906-01-13 | [PT/TT/CSC/1DP01/002](https://digitarq.arquivos.pt/documentDetails/8666866ea62749c1a25e2ecc2fa12f09) | None |
| 0907-04-13 | [PT/TT/MSM/A/M01/01](https://digitarq.arquivos.pt/documentDetails/bd91abdd8d454b21bf5df982585716a6) | None |
| 0925-02-12 | [PT/TT/MSMAR/CE1/02](https://digitarq.arquivos.pt/documentDetails/e30c9c96e3354bfa8d23a7f9e6ce54f8) | None |
| 0943-10-18 | [PT/TT/MSMAR/CE1/03](https://digitarq.arquivos.pt/documentDetails/397137f447194b419a40cd120ebe4c2a) | None |
| 0950-08-03 | [PT/TT/CSMOG/DP01/01](https://digitarq.arquivos.pt/documentDetails/ea4b54287b9541fcab03bbf80d84b647) | Later copy |
| 0951-09-07 | [PT/TT/MSMAR/CE1/04](https://digitarq.arquivos.pt/documentDetails/05a309560f604f3bb7a60f1112c48944) | Later copy |
| 0953-03-26 | [PT/TT/CSMOG/DP01/02](https://digitarq.arquivos.pt/documentDetails/8fb195d1f0af4ee0a89ea0da52149a01) | None |
| 0973-03-22 | [PT/TT/MSML/CE01/8](https://digitarq.arquivos.pt/documentDetails/c3c4869d7a314c2f8d98779f4d8e8e7a) | None |
| 0974-05-12 | [PT/TT/CSC/1DP01/003](https://digitarq.arquivos.pt/documentDetails/c85b83c0dca74285ba5f51c95de458fa) | None |
| 0974-07-22 | [PT/TT/CSC/1DP01/004](https://digitarq.arquivos.pt/documentDetails/02fea0a00ad94d50ae46e2dd44888281) | **Undetermined:** framed sign with two rows of small letters; see below |
| 0976-01-01 | [PT/TT/MSMC/1](https://digitarq.arquivos.pt/documentDetails/dd6732833c87470c9c2ec65d0f6ec92c) | None |
| 0976-03-01 | [PT/TT/MSML/CE01/9](https://digitarq.arquivos.pt/documentDetails/994e1c8bdc564202b651f728b52f0588) | None |
| 0976-03-15 | [PT/TT/MSML/CE01/10](https://digitarq.arquivos.pt/documentDetails/9f9ab825e6674b30a9931795aca89601) | None |
| 0977-04-22 | [PT/TT/CSC/1DP01/005](https://digitarq.arquivos.pt/documentDetails/2d417357f3a143eba11cc438166c0480) | None |
| 0980-11-12 | [PT/TT/MSML/CE01/11](https://digitarq.arquivos.pt/documentDetails/8302757e9f5140d3b07fbd346acce8a9) | None |
| 0981-12-22 | [PT/TT/MSML/CE01/12](https://digitarq.arquivos.pt/documentDetails/7ab69dec43254856973b9a2a23e32386) | None |
| 0985-07-16 | [PT/TT/MSPC/01/000003](https://digitarq.arquivos.pt/documentDetails/8bec272d8f83418281f97de7bdbfcedf) | None |
| 0985-07-22 | [PT/TT/CSC/1DP01/006](https://digitarq.arquivos.pt/documentDetails/4e73821514854708a5b09a389ae3c3c9) | None |
| 0989-03-21 | [PT/TT/MSMAR/CE1/05](https://digitarq.arquivos.pt/documentDetails/5136f7eea5b9444bbf6e782f693628ff) | None |
| 0995-01-01 | [PT/TT/MSJBP/004/0001/02](https://digitarq.arquivos.pt/documentDetails/ee496f478b5d49dc988e7e4a9ab8d8ba) | None |
| 0998-03-15 | [PT/TT/MSML/CE01/13](https://digitarq.arquivos.pt/documentDetails/b60f5fb596524d74a0cf62d3bf05ca4c) | None |
| 0998-03-21 | [PT/TT/MSML/CE01/14](https://digitarq.arquivos.pt/documentDetails/ef718f740b8c426dac5c2842042473b5) | None |
| 1006-05-18 | [PT/TT/CSC/1DP01/007](https://digitarq.arquivos.pt/documentDetails/6b1906a8e16d43088df2e5e581e82eff) | None |
| 1008-03-03 | [PT/TT/CSC/1DP01/008](https://digitarq.arquivos.pt/documentDetails/81d1e3ae975f4d0db8d35a5d1f58c215) | None |
| 1008-08-25 | [PT/TT/CSC/1DP01/009](https://digitarq.arquivos.pt/documentDetails/7fd8ed3ac11d45699a1fa2c5fe86fd15) | None |
| 1013-12-05 | [PT/TT/CSC/1DP01/010](https://digitarq.arquivos.pt/documentDetails/e4b5ee2fbdc74b938260a27bef4e3cbe) | None |
| 1016-01-13 | [PT/TT/MSCC/A/M251/000027](https://digitarq.arquivos.pt/documentDetails/43bc41be74e64b17b01eb0d10924aab2) | None |
| 1016-12-01 | [PT/TT/MSML/CE01/15](https://digitarq.arquivos.pt/documentDetails/a8f2abd8bf35493aab5fe13863aec50d) | None |
| 1018-01-01 | [PT/TT/CSC/1DP01/011](https://digitarq.arquivos.pt/documentDetails/d831157ea8bf4b3a9db4dd7403b64c15) | None |
| 1045-10-18 | [PT/TT/MSJBP/004/0001/08](https://digitarq.arquivos.pt/documentDetails/cc3f82dc896345b49096ae333a48dd99) | None |
| 1045-10-18 | [PT/TT/MSJBP/004/0001/14](https://digitarq.arquivos.pt/documentDetails/279cea17ca974453b0344b49b2d713f1) | None |
| 1047-01-01 | [PT/TT/MSJBP/004/0001/10](https://digitarq.arquivos.pt/documentDetails/7a223ca875e44228ada48c882815fed2) | None |
| 1049-10-16 | [PT/TT/MSPC/01/000004](https://digitarq.arquivos.pt/documentDetails/c9824786339d41e7a0bc3d77f1c4a61b) | None |
| 1052-11-01 | [PT/TT/MSM/A/M03/02](https://digitarq.arquivos.pt/documentDetails/1d11f0c67e3e4a20bbc91a689ddab2cb) | None |
| 1053-01-01 | [PT/TT/MSPS/005/0001/000001](https://digitarq.arquivos.pt/documentDetails/e27d9dd16b99492e873173a3787647c4) | None |
| 1056-11-01 | [PT/TT/MSM/A/M03/06](https://digitarq.arquivos.pt/documentDetails/e62ae2ff952c42458f1a105e7b83cf2a) | None seen; no scribe or witness list on the face |
| 1063-03-10 | [PT/TT/CSC/1DP01/012](https://digitarq.arquivos.pt/documentDetails/92d7824b5f06402eb64543e95d958a9a) | Later copy |
| 1064-07-01 | [PT/TT/MSML/CE01/18](https://digitarq.arquivos.pt/documentDetails/713fca715f4249deb85329fe932985ce) | None |
| 1066-01-01 | [PT/TT/MSJBP/004/0001/23](https://digitarq.arquivos.pt/documentDetails/f68ac35bf796470184585036d288d495) | None |
| 1070-01-01 | [PT/TT/MSJBP/004/0001/29](https://digitarq.arquivos.pt/documentDetails/6aa9048f93cf4dc088a5946c02a10c05) | None |
| 1070-05-01 | [PT/TT/MSMAR/CE1/06](https://digitarq.arquivos.pt/documentDetails/06b8fb3f194c472fb923991667057aba) | **Cipher:** "[Sindea] presbiter scripsit" in Greek letters. Read in PMH no. 490 |
| 1072-10-06 | [PT/TT/MSM/A/M03/42](https://digitarq.arquivos.pt/documentDetails/a0c2dd625bde45a3b4b18f18d541c783) | Only an 18th-century transcript is among the images viewed |
| 1074-01-01 | [PT/TT/MAB/M01/10](https://digitarq.arquivos.pt/documentDetails/88e71262483d4995a935729f0b8d6ac9) | Plain: "nec mutetur" in the bishop's signum |
| 1074-11-10 | [PT/TT/MSPC/01/000007](https://digitarq.arquivos.pt/documentDetails/fd2642a0306c49c1adfbe803a7e08194) | None |
| 1076-11-17 | [PT/TT/MSML/CE01/19](https://digitarq.arquivos.pt/documentDetails/c0b44b3f8b494e7497b2b082a28a8e8f) | Later copy |
| 1077-02-26 | [PT/TT/MSPC/01/000005](https://digitarq.arquivos.pt/documentDetails/9f0e10c9bfed41c49fadf49a0a94f73d) | None |
| 1077-08-10 | [PT/TT/MSMAR/CE1/07](https://digitarq.arquivos.pt/documentDetails/daa1e08020a3463d80da782330d46cc7) | **Cipher:** "Godino notuit", vowels as tens. Read in PMH |
| 1077-11-10 | [PT/TT/MSPC/01/000006](https://digitarq.arquivos.pt/documentDetails/da21472438014ee09c2df42b4d709663) | None |
| 1078-01-01 | [PT/TT/MSPP/012/0001/23](https://digitarq.arquivos.pt/documentDetails/17bc821e862940f4a9df1054d221e3b5) | None |
| 1078-11-20 | [PT/TT/MSMAR/CE1/08](https://digitarq.arquivos.pt/documentDetails/1f7ea12cb91646ab89ad6457bfdb2a64) | **Cipher, one word:** "Pelagio peccatori n[XL]", short for notuit |
| 1080-11-01 | [PT/TT/CSC/1DP01/013](https://digitarq.arquivos.pt/documentDetails/28c18b000bfd48f3802656244ee6f75f) | None |
| 1081-02-22 | [PT/TT/MSCC/A/M251/000003](https://digitarq.arquivos.pt/documentDetails/7a3b68deb5514f5f84df4fa97b0268a7) | None |
| 1082-04-24 | [PT/TT/MSMAR/CE1/09](https://digitarq.arquivos.pt/documentDetails/b0c4b6a683484c0baf5bfac66cd81772) | None |
| 1083-03-12 | [PT/TT/MSMAR/CE1/10](https://digitarq.arquivos.pt/documentDetails/25d39e35c9d741f0b0c36ba5a63c4a16) | None |
| 1083-07-25 | [PT/TT/CSC/1DP01/014](https://digitarq.arquivos.pt/documentDetails/21d6c35b009a432f8a3c96018454054e) | None |
| 1083-09-24 | [PT/TT/MSMAR/CE1/11](https://digitarq.arquivos.pt/documentDetails/1bd65a69e6e1477883d71536fd5e3ccd) | **Cipher:** "Godinus presbiter", vowels as tens. Read in PMH |
| 1083-12-02 | [PT/TT/CSC/1DP01/015](https://digitarq.arquivos.pt/documentDetails/0dccfb77cda146fa97a7c8e55f0ff086) | None |
| 1083-12-17 | [PT/TT/CSC/1DP01/016](https://digitarq.arquivos.pt/documentDetails/20178bba833443cea37ea9bd6183d0be) | None |
| 1085-03-20 | [PT/TT/MSMAR/CE1/12](https://digitarq.arquivos.pt/documentDetails/87108fc7716f4286952e9aaf7e35fd2b) | **Cipher:** "presbiter" in Greek letters inside "Godinus presbiter scripsit". Read in PMH |
| 1085-05-15 | [PT/TT/CSC/1DP01/017](https://digitarq.arquivos.pt/documentDetails/950e63bb0d814e589462e4a39e7675cb) | None |
| 1085-05-29 | [PT/TT/CSC/1DP01/018](https://digitarq.arquivos.pt/documentDetails/b6371971fe494aec92d2c20ba2bfdf50) | None |
| 1085-09-01 | [PT/TT/CSC/1DP01/019](https://digitarq.arquivos.pt/documentDetails/3d7a3b7d3f56485090e873e4e77e4df8) | None |
| 1085-12-12 | [PT/TT/MSMAR/CE1/13](https://digitarq.arquivos.pt/documentDetails/f3861983e57e4523be190062106078f3) | None |
| 1086-04-10 | [PT/TT/CSC/1DP01/021](https://digitarq.arquivos.pt/documentDetails/7b1a02cfea764190920386b6b9ea1bf2) | None |
| 1086-04-13 | [PT/TT/CSC/1DP01/020](https://digitarq.arquivos.pt/documentDetails/bce40db4f75140fdb55b41386f442e05) | None |
| 1086-05-03 | [PT/TT/MSMAR/CE1/14](https://digitarq.arquivos.pt/documentDetails/cf276796330544489f733ab5dd303293) | None |
| 1086-05-16 | [PT/TT/MSML/CE01/21](https://digitarq.arquivos.pt/documentDetails/6f201de5490a4775a5d0c860fa870af7) | None |
| 1086-06-13 | [PT/TT/MSMAR/CE1/15](https://digitarq.arquivos.pt/documentDetails/6fdcb137d0914000bf7477e544f2659b) | None |
| 1086-07-12 | [PT/TT/CSC/1DP01/022](https://digitarq.arquivos.pt/documentDetails/67370ca553114865aa881fcb9f8c92be) | None |
| 1087-04-24 | [PT/TT/CSC/1DP01/023](https://digitarq.arquivos.pt/documentDetails/d30d679da92f47c4a5ef710fcea6b7f1) | None |
| 1087-04-25 | [PT/TT/CSC/1DP01/024](https://digitarq.arquivos.pt/documentDetails/838e100a3c9f4b5380eb30b5ba022d09) | None |
| 1087-05-01 | [PT/TT/CSC/1DP01/025](https://digitarq.arquivos.pt/documentDetails/f5540d45a09e4293b4be68b3d3f5df0f) | Later copy (foral) |
| 1087-07-10 | [PT/TT/MSMAR/CE1/16](https://digitarq.arquivos.pt/documentDetails/db2785c077dd4a6895584cdd33912664) | None |
| 1087-12-22 | [PT/TT/CSC/1DP01/026](https://digitarq.arquivos.pt/documentDetails/cde77c2ffeee43b08ac3e651c99f3166) | None seen; 2 of 4 images viewed |
| 1088-01-01 | [PT/TT/MSJBP/004/0003/29](https://digitarq.arquivos.pt/documentDetails/3b54c0ccccab4cbc8a48b4b644cbaed8) | None |
| 1088-01-03 | [PT/TT/CSC/1DP01/027](https://digitarq.arquivos.pt/documentDetails/2734178cb2ea4997aba9d340c2d19c0a) | None |
| 1088-02-11 | [PT/TT/CSC/1DP01/028](https://digitarq.arquivos.pt/documentDetails/285b8bf8f8f8446ea64465f94de11e98) | None |
| 1088-04-01 | [PT/TT/CSC/1DP01/030](https://digitarq.arquivos.pt/documentDetails/fafd286595d34f7084bbb98422584b53) | None |
| 1088-04-23 | [PT/TT/CSC/1DP01/029](https://digitarq.arquivos.pt/documentDetails/37d9d8240c094f5482591183d87a094c) | Framed signum with letters (monogram or ornament) |
| 1088-07-01 | [PT/TT/MSMAR/CE1/17](https://digitarq.arquivos.pt/documentDetails/3776012145aa4e918d40c59cc89a4ffc) | None seen; the corner with the scribe's name is lost |
| 1088-09-01 | [PT/TT/CSC/1DP01/031](https://digitarq.arquivos.pt/documentDetails/e33463f2bdde4d2eb4223b2db73e4c5a) | None |
| 1090-05-26 | [PT/TT/CSC/1DP01/032](https://digitarq.arquivos.pt/documentDetails/c927cffaba6e4f90b68a98c59755118c) | Plain: "nec mutetur" in the same signum |
| 1091-01-02 | [PT/TT/MSMAR/CE1/18](https://digitarq.arquivos.pt/documentDetails/0ec7cb0c429a4cfa8988a6bafbbe3a13) | None |
| 1091-07-26 | [PT/TT/CSC/1DP01/033](https://digitarq.arquivos.pt/documentDetails/0e0d4e4d4f1d4e419d39735f664592e3) | None |
| 1091-08-02 | [PT/TT/CSC/1DP01/034](https://digitarq.arquivos.pt/documentDetails/d8ab79f1737e4fc4a24807abb2ba6b9a) | None |
| 1092-01-01 | [PT/TT/MSML/CE01/23](https://digitarq.arquivos.pt/documentDetails/985ad24315a04185b5364da1f5aaf134) | None |
| 1092-01-21 | [PT/TT/CSMOG/DP01/04](https://digitarq.arquivos.pt/documentDetails/231d50d681474da7be19f93949370898) | None |
| 1092-02-24 | [PT/TT/MSMAR/CE1/19](https://digitarq.arquivos.pt/documentDetails/dfd5525a7509495b957c4884212b2064) | None |
| 1092-04-01 | [PT/TT/CSC/1DP01/036](https://digitarq.arquivos.pt/documentDetails/65f64325970640a28e4f9783d75c213e) | None |
| 1092-12-19 | [PT/TT/CSC/1DP01/037](https://digitarq.arquivos.pt/documentDetails/7b1e8ea56a2342359bb595a63fb945f5) | None |
| 1093-02-27 | [PT/TT/CSC/1DP01/038](https://digitarq.arquivos.pt/documentDetails/610322ca0ac6460bbb619e7d36eac7b1) | None |
| 1094-03-23 | [PT/TT/CSC/1DP01/039](https://digitarq.arquivos.pt/documentDetails/318fb0a462c2454180c907b870ea984d) | None |
| 1094-04-30 | [PT/TT/CSC/1DP01/040](https://digitarq.arquivos.pt/documentDetails/df1e4ecad6b74f1da6aed2cefc55d905) | None |
| 1094-08-01 | [PT/TT/CSC/1DP01/041](https://digitarq.arquivos.pt/documentDetails/bc0165528fd646999b3baab51cf9c43c) | None |
| 1094-08-10 | [PT/TT/MSMAR/CE1/20](https://digitarq.arquivos.pt/documentDetails/ceb5adb1d1844c50bc2719a10e823d09) | None |
| 1094-08-10 | [PT/TT/MSMAR/CE1/21](https://digitarq.arquivos.pt/documentDetails/aab4299539f94214882acc438802318c) | None |
| 1095-03-03 | [PT/TT/CSC/1DP01/042](https://digitarq.arquivos.pt/documentDetails/b02ad8efb66d42d9a6c9807e48e8a621) | None |
| 1095-11-13 | [PT/TT/CSC/1DP01/043](https://digitarq.arquivos.pt/documentDetails/747ef5adcd4042b0b8531d935503a10d) | None |
| 1095-11-13 | [PT/TT/CSC/1DP01/044](https://digitarq.arquivos.pt/documentDetails/26accbf66be145c7a4dad9429da1f495) | None |
| 1095-12-16 | [PT/TT/MSML/CE01/24](https://digitarq.arquivos.pt/documentDetails/86f7ade218544fc0b3056008590a5b34) | None |
| 1096-02-14 | [PT/TT/CSC/1DP01/046](https://digitarq.arquivos.pt/documentDetails/51cd7a93ccbc424b9621a21249ae9d98) | None |
| 1096-02-14 | [PT/TT/CSC/1DP01/045](https://digitarq.arquivos.pt/documentDetails/a36a92b9360e4c58b154f32cc06d61e3) | None |
| 1096-02-15 | [PT/TT/MSML/CE01/26](https://digitarq.arquivos.pt/documentDetails/2ad8810c8d8e41f1958d181b22811520) | None |
| 1096-02-22 | [PT/TT/MSMAR/CE1/23](https://digitarq.arquivos.pt/documentDetails/85879a3f693d41e59c8c3a8a7dc3e554) | None |
| 1096-02-22 | [PT/TT/MSMAR/CE1/22](https://digitarq.arquivos.pt/documentDetails/7cabf7c50624442a811fb64d3937b7c8) | None |
| 1096-10-03 | [PT/TT/CSC/1DP01/047](https://digitarq.arquivos.pt/documentDetails/5399d32dfacd48abbcbb573577982c1f) | None |
| 1096-11-01 | [PT/TT/MSML/CE01/27](https://digitarq.arquivos.pt/documentDetails/336941df583448d0924fd2beea7f5025) | None |
| 1097-03-01 | [PT/TT/MSML/CE01/28](https://digitarq.arquivos.pt/documentDetails/5b1e4205853748908bc06de362d953c6) | None |
| 1097-04-29 | [PT/TT/CSC/1DP01/048](https://digitarq.arquivos.pt/documentDetails/2fc4e2df7bfa461eb6f164441dc1d159) | None |
| 1097-04-30 | [PT/TT/CSC/1DP01/049](https://digitarq.arquivos.pt/documentDetails/631fe480460a445c8679cc0d39db6d67) | None |
| 1097-05-03 | [PT/TT/CSC/1DP01/050](https://digitarq.arquivos.pt/documentDetails/378428d209d44786be85f90b9f4e4e57) | None |
| 1097-05-31 | [PT/TT/CSC/1DP01/051](https://digitarq.arquivos.pt/documentDetails/62d3e89159d94daa8aba7ab71eb1f802) | None |
| 1098-01-10 | [PT/TT/CSC/1DP01/052](https://digitarq.arquivos.pt/documentDetails/3cc6bef0d136437d83a9fa630b3d4043) | None |
| 1098-03-01 | [PT/TT/MSML/CE01/29](https://digitarq.arquivos.pt/documentDetails/a114565a1b7b49ebb8a3b0fbd4aacee7) | Later or falsified copy |
| 1098-07-22 | [PT/TT/MSMAR/CE1/25](https://digitarq.arquivos.pt/documentDetails/74715a19c5644efb9ad49867083423cc) | None |
| 1098-08-15 | [PT/TT/CSC/1DP01/053](https://digitarq.arquivos.pt/documentDetails/0aaa46e8f2ec43e9befc94afdc3dc9d8) | None |
| 1098-12-15 | [PT/TT/MSMAR/CE1/26](https://digitarq.arquivos.pt/documentDetails/046dfaccc67d48788b59eeb6fcd2260c) | None |
| 1098-12-24 | [PT/TT/MSML/CE01/30](https://digitarq.arquivos.pt/documentDetails/65ad8ff5b0054f46adb8c392a06d6c9e) | None |
| 1099-01-04 | [PT/TT/CSC/1DP01/054](https://digitarq.arquivos.pt/documentDetails/0e84249c9b49487ea675547fbc1a28c9) | None |
| 1099-02-14 | [PT/TT/CSMOG/DP01/05](https://digitarq.arquivos.pt/documentDetails/07b8166815ab4acda1103b9b14f284f8) | None |
| 1099-03-19 | [PT/TT/CSC/1DP01/055](https://digitarq.arquivos.pt/documentDetails/e2ed8bbd35b3461489265b738ad6b453) | Later copy |
| 1099-05-18 | [PT/TT/MSMAR/CE1/27](https://digitarq.arquivos.pt/documentDetails/c4cf5500c21d4cf3bf30855758fbe3a2) | None |
| 1099-11-23 | [PT/TT/MSPC/01/000008](https://digitarq.arquivos.pt/documentDetails/374d828e6eab47a3b7d3324717acf0f3) | Plain; the script is later than Visigothic and the era on the face looks 12th-century |

Also seen, from the Moreira bundle PT/TT/MSM/A/M01 (nos. 2 to 39, 230 images, no item dates; no. 1 has its own record above): nos. 29, 30, 31 and 38 (no. 38 is
PMH's charter of June 995), all without cipher, and the backs of 36 to 39. Nos. 2 to 28, 32 to 37 and 39 were not viewed on the written side.

### Archivo Histórico Nacional, Madrid (Monasterium.net, collection ES-AHN)

| Date | Charter | Cipher signature |
|---|---|---|
| 1093-06-06 | AHN, Clero, carp. 1564/13 (Ribeira) | Copy of 1514 |
| 1025-08-31 | AHN, Clero, carp. 1509/1 (Oseira) | None |
| 1034 | AHN, Clero, carp. 1508/2 (Oseira) | None |
| 1068 | AHN, Clero, carp. 1508/3 (Oseira) | None |
| 1074 | AHN, Clero, carp. 1508/4 (Oseira) | None |
| 1083 | AHN, Clero, carp. 1508/8 (Oseira) | None |
| 1091 | AHN, Clero, carp. 1508/9 (Oseira) | None |
| 1093 | AHN, Clero, carp. 1508/10 (Oseira) | None |
| 1094 | AHN, Clero, carp. 1508/11 (Oseira) | None seen; faded |
| 1098-01-01 | AHN, Clero, carp. 1508/15 (Oseira) | None |
| 1098-04-24 | AHN, Clero, carp. 1508/14 (Oseira) | None |
| 1082 | AHN, Clero, carp. 1508/5 (Dozón) | None |
| 1084 | AHN, Clero, carp. 1508/6 (Dozón) | None |
| 1085 | AHN, Clero, carp. 1508/7 (Dozón) | None |
| 1097-02-21 | AHN, Clero, carp. 1508/1 (Dozón) | None |
| 1097-08-18 | AHN, Clero, carp. 1508/13 (Dozón) | None |
| 1097-08-18 | AHN, Clero, carp. 1508/12 (Dozón) | None |
| 1075 | AHN, Clero, carp. 1784/1 (Carboeiro) | None |
| 1096 | AHN, Clero, carp. 1784/2 (Carboeiro) | None |
| 1007-04-23 | AHN, Clero, carp. 1565/6 (San Pedro de Rocas) | None seen; very stained, and the image file is cut off below |
| 1007-04-23 | AHN, Clero, carp. 1565/7 and 1565/8 (San Pedro de Rocas) | Later copies (quires); first image of each only |
| 963 | AHN, Clero, carp. 1437/1 (Melón) | None |
| 1003 | AHN, Clero, carp. 1437/2 (Melón) | None |
| 1097 | AHN, Clero, carp. 1437/3 (Melón) | None |
| 921-10-12 | AHN, Clero, carp. 1561/2 (Santo Estevo) | Boxed name monogram with a clear "notuit"; not cipher |
| 921-10-12 | AHN, Clero, carp. 1561/1 (Santo Estevo) | Same monogram; not cipher |
| 1097 | AHN, Clero, carp. 1561/4 (Santo Estevo) | Papal letter |
| 951 | AHN, Clero, carp. 1430/16 (Celanova) | None |
| 1043 | AHN, Clero, carp. 1430/17 (Celanova) | None |
| 886 | AHN, Clero, carp. 1786/12 (Lérez) | None |

## Blocked

- **PARES:** 403 to a script and 429 to the first page opened in Chrome. Closed for the session and not retried. This blocks nearly all of the flagged
  Spanish charters.
- **León Cathedral:** no online images of the charters found.
- **web.archive.org** index was offline, so the old saber.es facsimiles were not explored.

## Left

1. Moreira bundle 1: 34 written sides, 10th century as far as the numbering shows, unflagged. Bundle 2, where the 1008 charter should be, has no images online.
2. Two bundles listed without a date or images: PT/TT/MSPP/012/0001 and PT/TT/MSJBP/004/0001.
3. AHN 1561/3 (San Clodio, 1096): listed on Monasterium, images not fetched.
4. Catalan corpora (CODOLCAT and the *Catalunya Carolíngia*) and the Galician and Leonese university repositories were not swept.

## Is a full sweep worth doing?

**Proposal: no, not as an unflagged sweep.** Five cipher signatures turned up in about 160 charters, all in one monastery. Those seen, and nearly
all those reported in charters before 1100, are a name with *notuit*, *scripsit* or a title, in a system known since the 18th or 19th
century, and they are read in print. A longer or unread text is unlikely to come from this kind of source.

**Proposal: a short follow-up, only on named items:** (a) De Luca's Appendix 2 through a library, compared with the lists above; (b) a
larger image of the 974 charter; (c) Ranemiro 1070 from the archive, for the alphabet; (d) the flagged AHN charters when PARES answers.

## Method

`scripts/`: `ttlist.py` lists the Digitarq records, `ttface.py` fetches the written side (one request every 2 to 3 seconds), `mo.py` does the same for
Monasterium, `moreira_list.py` and `moreira_get.py` handle the Moreira bundle, `prep.py` and `crop.py` make the 1,500 px views and
crops, and `cropcheck.py` finds images that `prep.py` trimmed.
They expect a scratch folder as the working directory. No image is in git.
