# Marquês de Sande's papers, ANTT Luís de Miranda Pereira liv. 1: cipher A, three letters from Holland, winter 1657-58

Status: read (1 Jan 2027, Andrew Beling with AI agents). Every line of cipher A has two separate transcriptions.
**1,782 of its 1,901 words are read (93.7%)**; 1,710 (90.0%) from the image alone; 1,700 (89.4%) with the first key only. The
published state before, counted the same way: 1,534 (80.7%). The writer is probably Jeronimo Nunes da
Costa, Portuguese agent in Amsterdam, writing to Francisco de Melo in London (section "1 January 2027"). The sections after that
one are the earlier record and are left as they were.

Cipher B of the same volume (Rome, 1664) has another key and is now a target of its own, `targets/sande1664/` (one folder for each key).
This folder holds cipher A alone. WAINUT found both ciphers.

First contributed by WAINUT (27 Oct 2026): key recovered from the ciphertext alone, and the first 45 or so lines transcribed and read.
Andrew Beling with AI agents transcribed the rest (Nov 2026) and had every line read twice (Jan 2027). Cipher B: see `targets/sande1664/`.
Page: `docs/sande1660.html` (1 Jan 2027).

Catalogue 390. Contributed by WAINUT (https://github.com/WAINUTAI). The work was done with AI language-model agents.
The transcription was made from the DigitArq scans by a vision-capable language model. A second agent re-read the
key passages on the scans, transcribed a page the first reader had not seen and decrypted it with its own code.

## 1 January 2027: cipher A read twice, counted, and its writer

**What was done.** Three AI readers, who saw strips of the scans and no key, decoding or earlier transcription, read the 168
single-reader lines and the older ones of the same pages again. Their files were hashed before any comparison. m0271 and m0266 already had second
readings (Nov and Dec 2026). Every difference was looked at on the scan. `full/` holds both readings, the settled
text, the word division and the script that counts. Independent AI check; no person has compared the readings with the scans.

**The binding.** The left edge of scan m0267 shows the hidden ends of the m0266 lines, and that of m0273 those of m0272.
Most line ends the 2026 transcription gave as unread come from there. 44 counted words use such a strip. The last sign or two is often
still in the fold; those words are holes.

**The count** (`python3 full/count.py`; a word with a supplied, slipped or unread letter, or an open code, is not read):

| | words | read | image alone | first key only |
|---|---|---|---|---|
| Letter 1, m0265-m0267 | 794 | 736 (92.7%) | 696 | 701 |
| Letter 2, m0269 and its margin line | 299 | 287 (96.0%) | 275 | 277 |
| Letter 3, m0271-m0273 | 808 | 759 (93.9%) | 739 | 722 |
| All | 1,901 | **1,782 (93.7%)** | 1,710 (90.0%) | 1,700 (89.4%) |

"Image alone" leaves out 72 words in which the image allowed a few shapes and the sentence chose one. "First key only" leaves out every value added to
WAINUT's key. An AI agent that had not built the count, but had made one of the second readings, went through all words; it rejected 13
and restored 3. A second agent, new to the work, then copied 40 lines blind (1,236 of 1,260 signs the same at first choice, 10 more by a listed
alternative, the other 14 all at hidden line ends) and wrote its own count, which gave the same totals; its three corrections (m0266.08-09 "o
senhor de Thou", m0266.10 "notisia", m0269.17-18 "ofereseu fransa") are in the figures above. Leaving out every sign on which our two
readers first differed, it found 1,635 words (86.0%) before those corrections. The key replay (`replay.py`, `full/reading_as_written.txt`) then took out
four words whose ending the reading supplies: m0266.30 "entende[m]", m0267.19 "apagar[a]", m0273.02 "deste[s]", m0273.10 "ajudar[em]" (1,786 before). It
reproduces the other 1,782 words exactly, and every difference is marked.

**Statistical check** (`docs/_validate.py`, 1 Jan 2027, pairs from `mk_validation.py`): verdict **weak**. 7,095 signs score -2.317 per letter on pt-modern;
200 random keys have mean -6.220 (sd 0.823), best -3.998; six keys fitted to shuffled text, best -3.344. The text beats every control, but lies 4.7 sd above the random
keys where a pass needs 5. `docs/_reading_verdict.py` therefore says "not established", for that reason alone. The result is given as it came out; no setting was changed.
The likely reason is the spelling: the model is made from books of 1800-1920, and the writer spells "fransa", "noso". The same text in the modern spelling of
`reading.md` (with the letters we supplied) scores about -1.89 on the same model, which would be 5.3 sd above these random keys. That was a side test, not the check, and it does not change the verdict.

**Key.** Eight more homophones (31 o, 38 m, 46 e, 48 u, 49 i, 39 d, 42 h, 47 a) and nine code groups: 132 embaixador, 72 Majestade, 102
Brasil, 115 paz, 137 ministros, 117 guerra, 122 armada, 131 naus, 73 Franca. 61-66 and 69 are empty signs; they stand inside
words. The homophones were written down by 20 Dec 2026, before the January readings, but from the same pages: **there is no clean
test of them on text that did not suggest them.** The second agent's chance test: of 29 words
that hold a new letter and no code, 14 occur elsewhere in the text written with old letters only; with the eight values shuffled the mean is
3.6. 39, 42 and 47 get little or no support from it. The code values rest on context; gender and number fix the class of word, and for
72, 115, 117 and 122 only the sentence picks within it. Two are supported from outside: the Brazil fleet met by
the Dutch ("a frota do [102]") and the lands claimed in Brazil ("terras do [102]") are in the sources below.
117 is *guerra*, not *Inglaterra* as proposed in Nov 2026: "esta [117] nao he a fauor de castela", "continuasao da [117]", "que nao conuem a [117]".
341, 123, 138, 98, 70, 78 and 164 are not codes but misread or undotted letters.

**Date.** The margin of m0269 says in clear "30: Nov[embr]o 1657"; the 7 is now plain on the strip of that leaf on m0268. Printed letters agree:
Thurloe, *State Papers* VI, pp. 613-626, has The Hague letters of 23 Nov 1657 on the commissioners back from Portugal and their wish for a
standing fleet off its coast, and de Thou to Bordeaux of the same day on the Portuguese business. Letter 1 says that the commissioners' arrival
set the Dutch against Portugal and that de Thou wrote to Bordeaux "this post". Letters 1 and 3 have no date of their own; late
November 1657 to the winter of 1657-58 fits (inference). Letter 1 has the commissioners just back and the Dutch fleet still on the Portuguese coast. In letter 3 the
Brazil fleet has been met, and the Dutch fleet is expected home within days and must be kept from going back "in the spring". Both still ask for an
envoy from Lisbon, so they are earlier than Teles de Faro's talks at The Hague, which began at the end of July 1658 (Haas, BMGN 99, 1984).
On m0268-m0269 one can only say that the margin line stands beside letter 2.

**Writer: probably Jeronimo Nunes da Costa (Moseh Curiel), Portuguese agent in Amsterdam.** No signature; the grounds are:
1. m0266.37-40 asks that letters to him be addressed to "Fransis[c]o e Emanrel Dias Jorge que sao meus cunhados", and m0269.32 sends the addressee to a
   "Jacob Abas". The Abas of Hamburg, Gluckstadt and Amsterdam were the family called Dias Jorge (H. den Boer, on Samuel Abas), and a page on
   the Curiel family (<https://www.dutchjewry.org/genealogy/abas/564.shtml>) gives Nunes da Costa a wife Ribca Abas.
2. Francisco de Melo, sent to London in 1657, was told to correspond with him (J. Israel, BMGN 98, 1983, pp. 167-190, at p. 176).
3. Israel, p. 177: on the outbreak of war de Witt had him watched and part of his mail intercepted (de Witt to Obdam, 16 Nov 1657). The
   letters say their writer is held suspect and his mail opened.
4. The leaf bound just before (m0264) ends a clear letter signed with his name ("Jmo Nunes da Costa"), Amsterdam, 22 Nov 1658.
Against or open:
- Israel also has him travel to The Hague and to town magistrates for peace and work closely with de Thou, as the writer does, but dates this to the summer of 1658, not to 1657. So
  it shows the same man at the same work later; it is no proof for 1657. It does not date the letters either: letter 2 has its own date, and for
  letters 1 and 3 the events above point to the winter before. If one leaned on Israel's date alone, they could be put as late as the
  first half of 1658.
- The family page contradicts itself: it has two women called Ribca, one of them "died 1654", and the accounts of the wife's parents differ. It is not
  a primary source. The brothers Francisco and Manuel Dias Jorge have not been found by name.
- The few clear words of the cipher letters are too short to prove the hand.
- Diogo Lopes de Ulhoa is less likely: his report of 25 Dec 1658 (BNP Mss. 27, n. 204) spells in a quite different way.

**Addressee.** Francisco de Melo e Torres, ambassador in London (inference): his papers, "essa republica", the Protector and
Bordeaux "nessa corte".

## Transcription doubts

Every line was read twice; the words below are those in which the image allows a few shapes and the sentence chose. They are counted as read, and left out of
the image-alone figure. Number marked `"` = the doubtful sign.

- 18" (m0265.01, "grande") - read: grande; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.01, "ao") - read: ao; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.08, "desta") - read: desta; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 18" (m0265.09, "no") - read: no; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 1" (m0265.12, "e") - read: e; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 1" (m0265.18, "aseitasem") - read: aseitasem; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 19" (m0265.18, "tanto") - read: tanto; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 38" (m0265.21, "Muitos") - read: Muitos; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.23, "a") - read: a; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.25, "factiueis") - read: factiueis; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.28, "banda") - read: banda; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 41" (m0265.35, "cartas") - read: cartas; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.36, "aueriguadamente") - read: aueriguadamente; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0265.37, "pode") - read: pode; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 41" (m0265.38, "estado") - read: estado; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 4" (m0265.40, "que") - read: que; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 11" (m0265.42, "poderes") - read: poderes; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0265.43, "a") - read: a; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0265.43, "estes") - read: estes; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 49" (m0266.02, "Iso") - read: Iso; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 7" (m0266.03, "em") - read: em; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 13" (m0266.03, "sua") - read: sua; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0266.04, "coreo") - read: coreo; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 132" (m0266.05, "[132]") - read: [132]; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 11",3" (m0266.06, "particulares") - read: particulares; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0266.07, "com") - read: com; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 13",20" (m0266.08, "senhor") - read: senhor; checked: image, decode, transcription; first sign 13 or 11 in the fold, last 20 or 24; "o sen|hor de tou"
- 2" (m0266.16, "pouo") - read: pouo; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 20" (m0266.22, "pareser") - read: pareser; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 137" (m0266.22, "[137]") - read: [137]; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0266.24, "da") - read: da; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0266.25, "pode") - read: pode; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 15" (m0266.26, "prejudicar") - read: prejudicar; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 21" (m0266.28, "recolherao") - read: recolherao; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 13" (m0266.39, "meus") - read: meus; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 21" (m0266.41, "exelensia") - read: exelensia; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 13" (m0267.03, "fasa") - read: fasa; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 16" (m0267.06, "que") - read: que; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 18" (m0267.07, "senhor") - read: senhor; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 66" (m0267.18, "na_o") - read: na_o; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 8",3" (m0269.01, "agora") - read: agora; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 6" (m0269.01, "de") - read: de; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 14",3",20" (m0269.01, "harlem") - read: harlem; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 12",64" (m0269.02, "f_Ui") - read: f_Ui; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 10" (m0269.02, "personajem") - read: personajem; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0269.13, "asim") - read: asim; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0269.15, "ese") - read: ese; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0269.24, "serto") - read: serto; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0269.29, "a") - read: a; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0269.35, "encaminhar") - read: encaminhar; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 19" (m0269.36, "atreuimento") - read: atreuimento; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 4" (m0269.39, "duarte") - read: duarte; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0271.01, "a") - read: a; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0271.01, "uosa") - read: uosa; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 9" (m0271.01, "sobre") - read: sobre; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 7" (m0271.03, "em") - read: em; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2",3" (m0271.05, "pesoa") - read: pesoa; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0271.08, "frota") - read: frota; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0271.21, "ninguem") - read: ninguem; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 38" (m0271.21, "Me") - read: Me; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0272.04, "nao") - read: nao; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0272.07, "pesoa") - read: pesoa; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 19" (m0272.13, "ate") - read: ate; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0272.13, "do") - read: do; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 13" (m0272.18, "deus") - read: deus; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 3" (m0272.19, "as") - read: as; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 2" (m0272.21, "todos") - read: todos; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27",62" (m0272.23, "se_mpre") - read: se_mpre; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 27" (m0272.34, "que") - read: que; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 1" (m0272.35, "escreuerem") - read: escreuerem; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 42" (m0273.09, "cHega") - read: cHega; checked: image, decode, transcription; two readings, shape chosen by the sentence
- 21" (m0273.29, "exelensia") - read: exelensia; checked: image, decode, transcription; two readings, shape chosen by the sentence

Unread or blotted signs keep `?` in `full/transcription_full.txt`; the words with them are in `full/word_table.tsv` (43).
A doubt of sense, not of signs: "aseitarao a mediasao" (m0269.17) can be a past (they accepted) or a future (they will accept); the spelling is the same.

## 1. The volume

- **Source.** ANTT, Luís de Miranda Pereira, liv. 1 (PT/TT/LMP/0001), DigitArq
  [7d037cd7783448dfb5fa761cf9301aa5](https://digitarq.arquivos.pt/documentDetails/7d037cd7783448dfb5fa761cf9301aa5),
  592 scans (m0001-m0592). The scans are not in git; scan numbers below are DigitArq's file numbers.
- A factitious codex of Francisco de Melo e Torres, later marquês de Sande: the 1661 marriage treaty, Charles II's
  letters, Council of State papers, Lübeck/Hamburg letters and French marriage articles (m0450-0520), mostly in clear
  (Portuguese, French, English, Latin).
- All 592 scans were viewed as thumbnail sheets. Cipher stands in three places:

| Scans | What | State |
|---|---|---|
| m0265-m0273 | **Cipher A.** Numerical cipher letters in Portuguese to "Vossa Excelência". | Key recovered; about 45 lines transcribed and read in part |
| m0059-m0063 (probably also m0055-56, m0065, m0069-75, m0098, m0113, m0116-117) | **Cipher B.** Portuguese letters with numerical passages; m0063 is dated "Roma em 21 de Janeiro de 1664". Glosses of the time over some groups. | Located and described; not solved |
| m0170 (scanned upside down) | Numbers with some clear words; the tokens (9xx, 325, 330, 405 ...) match cipher B. | Located only |

m0580 ("a Lisbonne le 29 de Septembre 1660") is French clear text in a phonetic spelling ("Reglaman", "ceppandan"),
not a cipher.

## 2. Cipher A: the pages

The first survey took m0265-m0273 as one nine-page letter. A closer look at the page layout (read once, not checked by
a second reader) shows at least three units:

- **m0265-m0267**: a letter that opens "Com grande desgosto fico ao presente" with no heading and ends half-way down
  m0267 with a dash (raw decode "… hemqueocorre —").
- **m0268**: blank, except one line along the top edge, near the binding: in clear "[…]x° 30: Nov° 165[?]" (the start
  is lost in the gutter; the last digit could be 7 or 2, and 7 would fit the content), then in cipher **"Vossa [62] Excelência não firme [61] suas
  cartas"** ("Your Excellency should not sign your letters"). This may explain why none of the cipher letters is
  signed. Which unit the line belongs to is not settled.
- **m0269**: one page. It ends with "… em sua mão, e o mesmo para Duarte da Silva" in cipher and "Ds gde" (Deus
  guarde) in clear. Duarte da Silva may be the Portuguese merchant-banker of that name; not checked. About
  two-thirds down the page a few words stand in clear after the cipher group 15.4.9.27.20.19.3 ("cuberta"):
  "de Fran[cis]co Mendes en Casado" (read once, at review; not transcribed or interpreted). m0270 is a blank verso.
- **m0271-m0273**: a letter ending "Deus [62] guarde a Vossa Excelência [62]", with no signature and no date.
  m0274 is a blank verso.

## 3. Cipher A: the system and the key

A simple substitution with a few homophones. Numbers 1-41 stand for letters; the writer leaves gaps between words.
Numbers of 60 and up are code groups. The full table is in `key.txt`:

| a | b | c | d | e | f | g | h | i | j | l | m | n | o | p | q | r | s | t | u/v | x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3, 24 | 9 | 15 | 6 | 1, 27 | 12 | 8 | 14 | 5 | 10 | 21, 36 | 7 | 18 | 2 | 11 | 16 | 20, 30 | 13, 41 | 19 | 4 | 22 |

- Glyph note: the "e" sign 27 is written as a 2 followed by a reversed hook; the hook alone is 7 (m).
- 16 alone is "que" (q). The writer spells c and z as s ("fransa", "rela sao", "faser").
- Code groups seen in the transcribed lines: 61 (4 times), 62 (6), 63 (2), 64 (2), 65, 79, 102, 128, 132 (4), 341.
  None has a value.
- **How it was found.** From the ciphertext alone. Word gaps are kept, so frequent short words (16.4.27, 6.27,
  11.2.20) could be taken as que, de, por, and the values built out from there. No gloss, clear copy or key sheet was
  used. The round-1 values "17", "28" and "29" were misreadings (section 4), so the table has no unassigned
  letter signs in the transcribed lines.
- **The test that matters.** The second reader transcribed m0269 lines 3-12, which the first reader had never seen,
  and decrypted them with an independent implementation of the key. They come out as fluent Portuguese with no
  tuning ("… nagem confidente noso o qal teue grande discurso comigo e concluimos …").

## 4. Transcription and corrections

`transcription.txt` holds the transcribed lines: m0265 lines 1-18, m0266 lines 2-5, the m0268 line, m0269 from the end
of line 2 to line 12 plus its last line, and the last 12 lines of m0273. That is about 45 of roughly 290 cipher lines,
1,338 tokens. **It is not a full transcription.**

Corrections to the first reading, all made on the scan (the second reader's, unless marked):

1. m0265.07: the first group is **19.4, not 13.4**: "Monsiur de **Tu**", that is Jacques-Auguste **de Thou**, French
   ambassador at The Hague in 1657-62. 13 has a two-bowl "3"; 19 ends in a reversed hook.
2. m0265.08: "29" is **2.9** (o, b) with the dot left out: "obrigado". So 29 is not a cipher sign.
3. m0265.07: "28" is **20** with a looped 0: "embaixador".
4. m0265.09: "17" is most likely **12**: "afecto". m0265.03: "6.5.3.3" is most likely **6.5.8.3**: "diga".
5. m0265.09: "19.3.27" is **19.3.21**, "tal" (preparation check; the same sign as 21 in 1.21.36 on that line).
6. m0265.10: "13.3.2" before 2.4.5 is **18.3.2**, "não" (preparation check; the same 18 as in 18.3.13 on that line).
7. m0269.end: the second group, left as [?] in the preparation check, is **1.2.7.27.13.7.2**, "e o mesmo" (read at
   review, at 2x zoom): "em sua mão, e o mesmo para Duarte da Silva".
   With 5 and 6 the sentence reads "porque tal afecto no mo[d]o com que ele fala nas cousas do nosso reino não o vi".

Doubtful, not changed: "crocadas" (m0265.03) may be "trocadas" (19 for 15); "pesaados" (m0265.13) may be 18.14 for
13.24, giving "empenhados"; the blotted 62 in m0269.05 "e[62]stão".

## 5. The reading

Line by line in `decryption.txt` (output of `python decrypt.py`), as sentences in `reading.md`, in English in
`translation.md`. The opening (m0265):

> Com grande desgosto fico ao presente, porque chego da Haia, e nela [62] vi [341] cousas são [?trocadas], que […]
> sei o que diga. Com a chegada dos [128], que tem feito relação […], estão todos tão acesos contra Portugal que não é
> crível. [63] [65] A Monsieur de Thou, embaixador de França, vi todos os dias desta semana, e lhe estou muito
> obrigado …

> I am at present in great displeasure, because I have come from The Hague … With the arrival of the [128], who have
> made a report […], they are all so inflamed against Portugal that it is not to be believed. [63] [65] Monsieur de
> Thou, ambassador of France, I have seen every day this week, and I am much obliged to him …

m0269 (the page the first reader never saw):

> [Hum perso]nagem confidente nosso, o qual teve grande discurso comigo, e concluímos que [?estão] os [79] arrepesos
> [?do] em que se meterão. Mas por reputação é necessário que mostrem o contrário, e é infalível que se continuará
> com todo o rigor se não houver temperamento. O [132] de França faz grandes deveres para achar expediente …

> A personage, our confidant, had a long talk with me, and we concluded that the [79] [?are] repentant [?of] what
> they have got into. But for reputation's sake they must show the contrary, and it is certain that it will be
> carried on with all rigour if there is no accommodation. The [132] of France makes great efforts to find an
> expedient …

The close (m0273):

> … E torno a dizer que nada pode moderar esta fúria que ouvir alguma pessoa por parte de Sua M[ajestade] a tratar
> de composição. Deus a [62] e guarde a Vossa Excelência [62].

> … And I say again that nothing can moderate this fury except hearing some person on His Majesty's behalf come to
> treat of a settlement. God [62] keep Your Excellency [62].

m0265.02 15.14.27.8.2 decodes "chego", first person present: the writer has come (back) from The Hague and writes
from elsewhere (the clear letter just before, m0264, is from Amsterdam). The first reading modernised it to
"chegou" ("word came from The Hague"); corrected at the merge review (27 Oct 2026).

"pode moderar" joins m0273.e08 "podemo" and e09 "derar" across the line end; the first reading had "podemos de[r]ar".
"Sua M[ajestade]" is "sua mo" in the cipher (also "a suamo" in e01); it could also be read "seu amo" (his master).

**What it says.** A Portuguese agent in the Dutch Republic writes to a minister ("Vossa Excelência"). The Dutch are
inflamed against Portugal. The French ambassador at The Hague, de Thou, is friendly, and France is working for a
mediation: Comminges, the French envoy in Lisbon, has pressed for it, and the said [132] (de Thou) writes to Bordeaux,
the French ambassador in London. A confidant says the Dutch regret what they have got into but must keep up the war
for reputation. The writer asks for advice and says that only an envoy from the King, sent to treat of a settlement,
can calm this fury.

**Date and people (inference, not proven).** De Thou at The Hague (1657-62), Comminges in Lisbon and Bordeaux in
London, with the Dutch "inflamed against Portugal", fit the Dutch-Portuguese war of 1657-61. The m0268 line
(30 Nov 165?) does not settle it: its last digit could be 7 or 2. The writer is not identified. The catalogue entry names Diogo Lopes de Ulhoa at The Hague
writing to Rui Teles de Meneses in Paris; that lead, and Francisco de Melo (whose papers these are) as the addressee,
are both untested. The letter just before (m0264, clear, "Anterdã 22 nov", signed "Criado de V. Ex.ª") comes from the
same milieu; no link is shown.

**Measured.** In the transcribed lines 1,313 of 1,338 tokens get a value (23 code-group tokens and 2 blotted signs
open). `reading.md` has a hole rate of 0.127 on `research/reading_audit/v2_score.py` (read_share 0.873).
`docs/_check_reading.py` gives a low clean share (0.423), because the open code groups, the names (Thou, Comminges,
Bordeaux) and words outside the period Portuguese word list (acesos, empenhados, arrepesos …) count as holes in short
sentences.

## 6. Code groups

- **132 = embaixador** is proposed, not proven: "o [132] de França faz grandes deveres" (m0269.10); "Monsiur de
  Cominges [132] [64] de França" (m0265.16); "o dito [132] escreveu este correio muito largo a Monsiur de Bordeus"
  (m0266.04, de Thou writing to Bordeaux). On m0266.05 a blotted group after "Bordeus" (13[blot], perhaps 132) is
  followed by "de fr…", which would fit; it is not transcribed.
- **62** stands after a clause end in m0266.04, but also inside "vosa 62 exelesia" (m0268), mid-phrase in m0265.02
  and in the close "Deus a 62 e guarde". It may be a null or separator rather than a full stop. Not settled.
- **61** and **64** behave like short words or punctuation ("não firme [61] suas cartas").
- 63, 65, 79, 102, 128 and 341 are open.

## 7. Controls

`python decrypt.py --controls` counts the decrypted words found in a fixed list of about 50 common Portuguese words
(set before decoding), on the corrected transcription (300 words), 2,000 trials each:

| Text | Real key | Letter values permuted, mean / max | Groups shuffled, real key, mean / max |
|---|---|---|---|
| transcription.txt (300 words) | **115** | 5.0 / 27 | 17.6 / 29 |

The second reader's run on its own m0269 transcription alone (52 words) gave 17 for the real key, against 1.3 / 7 and
2.7 / 7.

## 8. Cipher B (Rome, 1664)

Moved to `targets/sande1664/` on 1 Jan 2027, with its runs, table and script.

## 9. Prior work

- No gloss, clear copy or key sheet for cipher A was found in the codex.
- The catalogue entry was scored from the archive description only ("no decipherment noted").
- Repository history (400 commits on main, 27 Oct 2026): nothing on 390, LMP/0001 or Sande's LMP papers. The nearest
  target is `targets/miranda1660/` (catalogue 389): the conde de Miranda's Hague-London letters to Francisco de Melo of
  1659-61 and the two keys in MMCG 3L, not digitised. If cipher A turned out to share a key with 3L, that would bear on
  catalogue 389.
- One web search (27 Oct 2026) on "Luís de Miranda Pereira", Sande and cifra found no edition or decipherment.
- Not checked: E. Prestage, *As relações diplomáticas de Portugal com a França, Inglaterra e Holanda de 1640 a 1668*
  (Coimbra 1928), and the published Sande correspondence. **No earlier solution was found, but the search was not
  exhaustive.**

## Cipher A transcribed in full; two held-out tests; cipher B key from its glosses (Andrew Beling, 11-12 Nov 2026, `beling/`)

Contributed by Andrew Beling with AI agents. Details in `beling/README.md`; each test was written down first
(`beling/PREREG.md`, `beling/PREREG_round2.md`).

- Cipher A has 250 cipher lines (m0265 43, m0266 42, m0267 22, m0268 1, m0269 39, m0271 37, m0272 37, m0273 29),
  not ~290. All are now transcribed: 7,630 tokens; 0.966 take a letter from key.txt, 134 are code groups, 40 are
  numbers below 60 the key lacks, 82 unread.
- m0271 (round 1): one reader who knew the key table; pre-registered test 0.782 against 0.739 on the build lines
  (threshold 0.628), 200 shuffled keys best 0.366, margin 0.416. Pass. A blind second reading (AI agent; no key, no
  first reading) agrees on 1,202 of 1,225 tokens (0.981); the 21 differences were looked at on the image: 6 settled
  there, 11 by context, 4 open; the first reading had one clear error (61 for 6.1).
- Round 2 (`beling/PREREG_round2.md`, written before any transcription): the 168 lines never transcribed, each page
  by a separate AI agent given only its scan (no key table, no decryption). Pre-registered score 0.709 on 96 lines
  against threshold 0.628; shuffled best 0.392; margin 0.317. Pass. The pre-registered exclusion rule left out 72
  lines for sharing common phrases with the build lines (only one, m0269.12, is a physical overlap); a post-hoc
  score on all 167 new lines is 0.728, margin 0.341 (not pre-registered).
- 31 = o is a homophone missing from key.txt (8 places, 4 pages); 38 = m probably (6 places, one reader each on the
  new pages). 23, 26, 28, 17, 34 are misreadings of keyed numbers. key.txt not changed.
- Code groups with more than one fitting place: 132 embaixador (11), 72 Majestade after "Sua" (13; group 72 or
  "7.2" not settled), 79 the Dutch / the States (9), 102 Brasil (3), 115 paz (3), 137 ministros (3); fair: 117
  Inglaterra, 122 armada, 131 naus; 73 a country (France or England). 61, 62, 69 are separators or nulls.
- The m0268 line ("Vossa Excelência não firme suas cartas", "30 Nov 165?") is a marginal note on m0269; the
  m0268 scan shows the edge of that leaf.
- Reading [inference]: an agent near The Hague, held suspect by the States, writes to a minister in England
  ("essa república", the Protector, Bordeaux); Francisco de Melo in London fits. A Dutch armada on the Portuguese
  coast and France's offer of mediation point to autumn-winter 1657. He reports that the Dutch "têm cifras que
  andam decifrando". Names: Francisco Mendes, Jacob Aba[?], António Correia Br[avo?], Duarte da Silva.
- Cipher B: every run on m0063 read with its gloss. It is a homophonic letter substitution, not syllabic: 26
  groups for 18 letters, 9xx end marks, no conflicts. Leave-one-out 47/47 known groups right; six glossed runs on
  m0062, read afterwards, 48 of 53 groups known and all 48 agree with the glosses. Other cipher B pages not
  transcribed.
- `beling/key/key.txt` and `beling/key/transcription_build.txt` are unchanged copies of `key.txt` and
  `transcription.txt`, and `beling/lexicon/pt.json.gz` of `lang/lexicons/pt.json.gz`, frozen by sha256 for the tests.

## Integration check (12 Nov 2026)

- Re-run: hash lists (`frozen_inputs.sha256`, `frozen_inputs_round2.sha256`, `prereg_round2_written.sha256`) all check;
  `test_m0271.py`, `test_round2.py`, `posthoc_round2.py`, `decode_all.py`, `cipherB_glosses.py` and `collate_m0271.py`
  give the committed outputs: m0271 0.7824 against 0.6284 (margin 0.4162), round 2 on 96 lines 0.709 (margin 0.317, bar
  0.30), post hoc on 167 lines 0.728 (margin 0.341), 1,202 of 1,225 tokens identical between the two m0271 readings,
  cipher B 48 of 53 groups on m0062. The round-2 exclusion rule is a flaw its author states; 0.317 is the
  pre-registered result and is only just above the bar.
- Own decoder written from `key.txt`: `m0272.txt` reads as Portuguese ("cousa de grande ... isto digo a vossa
  excelencia"). DigitArq m0272 fetched (sha256 equals `beling/images.txt`); lines 2-5, about 150 numbers, compared with
  the transcription: all agree, one doubtful reading (28*) is marked as doubtful.
- The test score is the share of letters inside Portuguese words of three or more letters (a language score), not a
  read share. Strict recount: 7,374 tokens take a letter, at least 127 of them doubtful (counted as holes): 0.950; the
  contributor's 0.966 counts every token that takes a letter. Neither is a measure of words read as sense, so the class
  stays read in part.
- Order of events (round-2 pages transcribed by agents given only the scan, files hashed before the scoring script)
  is by the contributor's record.
- No page yet: the key (ciphertext-only) holds on three held-out passes and part of the text reads, but the open items
  (second reading of the six round-2 pages, the doubtful signs, the m0271 disagreements) are not-attempted, not
  blocked from outside, so this is not a stopping point (CLAUDE.md). A page is warranted once they are done.
- Overlap: ANTT LMP liv. 1 appears only here (`vilaflor1663` is liv. 2); catalogue 385 (Teles de Faro) stays the
  sibling to test.

## Remaining gaps

- Cipher A, 43 words with an unread sign: 33 in the fold of m0266 and m0272, the others under blots (m0265.03, .05, m0271.04, .21, m0272.21) or at a worn edge - blocker: needs-physical-access. The facing-page strips have been used. A photograph with the gutter opened would settle most.
- Cipher A, 44 words the writer misspelled in cipher ("exelesia", "prtector", "druo") and 15 that make no sense as written - blocker: illegible (they are plain on the image; only a clear copy or Melo's own decipherment could show what was meant).
- Cipher A, code groups 79 (the Dutch or their States, 9 places), 128 (4; "commissioners" fits three), 134 and 95 (once each), and the single numbers 17, 23, 25, 26, 28, 32 - blocker: no-key-material. No key sheet is known; one could be in Melo's papers (MMCG, CPN), not digitised.
- Cipher A, proof of the writer and the dates of letters 1 and 3 - blocker: needs-physical-access. Melo's London registers and Nunes da Costa's other letters to him are at the Torre do Tombo, not digitised.

## Escalation

- [x] siblings: all of cipher A is read; catalogue 385 (Teles de Faro to Francisco
  de Melo, 1658-59, MMCG 1E) and 389 / MMCG 3L (Miranda's keys) are not digitised
- [x] clear-pages: the clear letters around m0264 were looked at; none is shown to be a clear copy
- [x] known-keys: not needed for cipher A, whose key is complete but for codes; no comparison made with the repository's Portuguese keys (joao1642) or the 3L keys (not imaged); cipher A
  did not need them
- [x] print: Thurloe VI, Israel (1983) and Haas (BMGN 99, 1984) read for November 1657, 1 Jan 2027: no printed text of these letters; Prestage (1928) not seen
- [x] key-rebuild: the letter table is complete for the transcribed lines; the code groups are open
- [x] retry: all cipher A lines transcribed and decoded (`beling/`, Nov 2026); code groups revisited (6 good, 3 fair)
- [x] second-reader: every line read twice, 1 Jan 2027 (`full/`)

## Files

- `full/`: all 250 lines settled from two readings, word division, count and the second readings (1 Jan 2027)
- `beling/`: the November 2026 work
- `transcription.txt`: the first 45 or so lines (Oct 2026), with who read what and the corrections
- `decrypt.py`: decryption and controls (standard library); `python decrypt.py`, `python decrypt.py --controls`
- `decryption.txt`: output of `python decrypt.py`
- `reading.md`: cipher A whole, as Portuguese sentences, holes marked
- `translation.md`: English translation, same holes
- `key.txt`: letters, added homophones, code groups, empty signs

## Review (27 Oct 2026, merge of PR #124)

- key.txt re-implemented independently: all 46 transcribed lines decode, every sign below 60 has a value, output
  identical to decryption.txt but for "q"/"que" on a lone 16 (three m0269 lines).
- Ciphertext-only anneal on the transcription with `lang` `pt-modern` (order 5), values free: 2 of 3 runs converge
  to 24 of the 26 values; the other two (10 = i for j, 22 = m for x) are spelling preferences of the model
  ("embaixador" 1.7.9.3.5.22.3 needs x). The "key recovered from ciphertext-only" claim stands.
- Reading graded by the reviewer: passages 1, 3-6 A; passage 2 (m0266.02-05) B. The grade covers only the ~45
  transcribed lines.
- Not checked by anyone yet: Prestage (1928) and the printed Sande correspondence; first_break = true is provisional.

## 14 Nov 2026 full-texts audit

Document B (cipher B, Rome 1664) had no entry in `outcome.texts`. What exists was already in `beling/`: the cipher runs of m0063 and the glossed runs of m0062 (`beling/cipherB/m0063_runs.txt`, `m0062_runs.txt`) and the gloss table with its checks and decodes (`beling/results/cipherB_m0063.txt`). They are now listed, state `not prose`: short glossed words and phrases, no connected text. No file changed, no count changed; the untranscribed cipher B pages stay under Remaining gaps (not-attempted).
