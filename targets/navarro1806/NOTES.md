# Rodrigo Navarro de Andrade, St Petersburg, to António de Araújo de Azevedo, 23/11 December 1806: a letter of the King of Spain found at Charlottenburg

Status: read. The key gives 229 of the 233 cipher words (98.3%) with every sign sure on the image; the other four have a doubtful sign and their sense is plain. The key was found from the
cipher alone. The minister's answer to this paragraph, which survives in the same collection, was opened afterwards and agrees with the reading.

**The letter.** Rodrigo Navarro de Andrade was the Portuguese chargé d'affaires in St Petersburg (1804 to 1811). His office no. 113 to the foreign minister, António de Araújo de Azevedo, later Conde da Barca, is in the
Arquivo Distrital de Braga (University of Minho), papers of the Araújo de Azevedo family, PT/UM-ADB/FAM/FAA-AAA/E/003169, item 1411838: <http://pesquisa.adb.uminho.pt/descriptions/1411838>. Three images; the cipher is on
image 2, 23 lines on the left page and 17 on the right. The rest is in clear. The clear summary filed with the letter (image 3) stops at the sentence about Lesseps and has dashes for the cipher.

**What the enciphered part says.**

1. The French consul general Lesseps asked the foreign minister, Baron Budberg, whether Russia would not make some proposals to Napoleon to avoid a bloody war, and offered to carry them. Budberg answered that as things stood his good wishes would be of little or no use.
2. A trustworthy person told Navarro that among the papers forgotten at the palace of Charlottenburg there was a letter from the King of Spain to the King of Prussia, promising to declare himself against France as soon as Prussia opened hostilities.
   That explains the recent Spanish armaments, Navarro writes, and he fears that Portugal will be drawn into the consequences.
3. The Russian court has heard that Madrid wants peace with England and has told its minister in London to smooth the way, hoping that Spain will then turn against France. It expects Portugal to follow Spain. If they raise it with him, he will answer
   by his instructions: the Prince Regent wishes to stay neutral.

The letter does not say who found the papers. Whether such a letter of Charles IV existed is not shown by this one: Navarro reports what he was told.

## The minister's answer

FAA-AAA/E/003166 (item 1411835) holds extracts of five dispatches from Araújo to Navarro. The third, dated 9 March 1807, answers "§ 4.º do N.º 113", the paragraph read here. It was read on the image by an AI agent, once, **after the key was fixed**, and changed nothing in it:

> Em quanto ao q. o § 4.º do N.º 113 v.m.ce me diz q. lhe segurara huma pessoa de credito, he certo q. Espanha fez á Inglaterra a abertura p.a a paz com ella, e declaração contra a França; mas por merecer pouca confiança o Ministerio Espanhol
> aquella propozição foi julgada cavilloza e repelida, e nós tivemos justos motivos para recear hum ataque da parte de Espanha, tanto mais que Izquierdo não só em Pariz, mas em Holanda e Berlim falou, e pertendeu obrar neste sentido. [...]
> Faz V.m.ce m.to bem em se singir as suas instrucçoes sobre a nossa neutralid.e, e assim o fará p.a o futuro [...]

In English: "As to what you tell me in § 4 of no. 113 that a person of credit had assured you, it is certain that Spain made England the opening for peace with her, and a declaration against France; but as the Spanish ministry deserved little trust, that proposal
was judged captious and rejected, and we had good reason to fear an attack from Spain, the more so as Izquierdo spoke and tried to act in this sense not only in Paris but in Holland and Berlin. [...] You do very well to keep to your instructions on our neutrality, and
will do so in future."

The "person of credit", the peace with England, the declaration against France and the instructions on neutrality are all in the cipher and nowhere in the clear part.

## The system

One sign for one letter, with several signs for the common letters (homophones), 69 signs in all. There is no word division. Two signs, a small T and a small T upside down, are stops. i and j have signs of their own. No code words and no nulls.

    a  gb g dia z u         b  r                    c  pin sig              d  cd ps 2b R
    e  ud x Ps sd q         f  tt                   g  xx th B box          h  X G
    i  b h4 C               j  n tr0                l  ap sl                m  oe e
    n  s ep y par           o  tl ph d ps2          p  Bs co up             q  5 E
    r  xj 4 od t            s  zh f k 6             t  N tri 3              u  dd M H i ddag
    v  j a sv               x  7 zh2                stop  pT T

**What it is not.** A table in the same collection, headed "Cifra com Navarro, Branco, e Brito" (FAA-AAA/E/003165), names Navarro, and has the same plan: letters, and signs for stops. It is another key: psi, the section sign, the small beta and the long 3, which are
common here, are not in it. The printed-out rules for a cipher of the Paris embassy of November 1807 (E/003827) describe a plan of the same kind (five signs for each letter, no word division). Both were seen before the work began. No value was taken from either;
that common letters would have several signs, and that some signs might be stops, was expected anyway.

## How it was found

1. **Transcription.** The signs were defined by shape on a sheet of 65 tiles. Two AI agents transcribed the page, the second without sight of the first copy: 16 differences in 1,213 entries (signs and points), most of them only a "?". All were settled on the image by shape, and the file
   was hashed, before anything was solved (sha256 `4e20728192a0498274ecf6b0530b5bff7223f1214c554d8bccebd8787917300c`, local only). A triangle without inner bar and a z-headed 3 were kept apart as signs of their own; they turned out to be j and x.
2. **First search.** A program gave each sign a letter and improved the key by simulated annealing on five-letter statistics of Portuguese of the time (1.2 million letters, mainly Accursio das Neves's history of the French invasion, 1810-11). The first run of four starts gave a readable text.
   The test written beforehand asked for five agreeing starts out of twenty. At the first settings only two of twenty reached the best key, so **that condition was missed at first**; with a slower search, set afterwards, all do.
3. **One sign was two.** In the first text the ball sign stood for e and for l. The 37 places were cut out, shuffled and given to the second reader, who knew nothing of the text, to sort by shape: 21 with a single foot, 16 with a double foot, one of these with an open ring.
   All 21 are e, 15 are l, and the one with the ring is v. A third agent sorted the 36 with a filled ball again: 36 of 36 the same.
4. **Final search**, on the corrected transcription, with nothing but the cipher and the statistics (`solve.py`):

| test | result |
|---|---|
| 40 random starts on the whole text | all 40 end at the same score, -0.756 a letter; the best key has the value of `key.tsv` for 1,183 of 1,205 signs |
| the same on 20 copies with the signs shuffled | best -1.249, mean -1.260, standard deviation 0.006 |
| key from the left page alone, used on the right page | 476 of 485 signs as in `key.tsv` (98.1%), 5 of the rest being stops |
| key from the right page alone, used on the left page | 690 of 720 (95.8%); 16 of the rest do not occur on the right page |

5. **Values set by hand** (22 signs of the text): the two stop signs (16 places), for which the program has no value, and five rare signs, each fixed by the word it stands in: *up* = p (Lesseps, aproveitarião), *box* = g (guerra), *i* = u (segurou), *sv* = v (veja), *t* = r (occorrer).
   The program writes i for j. They are marked C and J in `key.tsv`.

## The words not counted (4 of 233)

| word | line | sign | what the image shows |
|---|---|---|---|
| *Budberg* | L02 | r (b) | the arch is rounder than in the other r signs |
| *Catolica* | L15 | gb (a) | written over at the edge of the page |
| *quanto* | R06 | s (n) | small strokes across the top, perhaps a correction |
| *Regente* | R16 | q (e) and ep (n) | the tail of the first runs into the watermark and the line below; the second is retouched |

Seven more words need a sign that occurs once: *guerra*, *segurou*, *qual*, *explica*, *veja*, *pode*, *occorrer*. The signs are clear and no other letter gives a word. Without them the count is 222 of 233 (95.3%). With the doubtful signs accepted it is 233 of 233.

**Independent count.** An AI agent that had not built the key was given the transcription, the key and the text, wrote its own decoder and found no difference. It read all 233 words, named the same words at risk, compared all 1,205 signs with the image, five lines of them at full enlargement
(154 of 154), and translated the text on its own. It asked for one more sign to be marked doubtful (the *ep* of *Regente*), which was done. No person has checked the signs yet.

Spellings that stand in the cipher: s for z (*faser*, *prasa*, *pas*), c for s (*comecace*, *declararce*), *proguntou*, *boms*, single l (*ele*, *aquele*).

## Who read it before

The ministry in Lisbon deciphered it at the time: the minister's answer of 9 March 1807 repeats its contents. No decipherment or clear copy was found. A search of the web for the letter, the people and the Charlottenburg story found no print of it (the search was
short, and the literature on Godoy's policy in 1806 was not read through). Nothing on it was in this repository on 25 December 2026.

## Other letters in this cipher

None found. The other records under Navarro's name in the collection were looked at on the images: E/001838, 001842, 001843, 001844, I/001839 and I/001841 are his later letters (1810, 1816, 1817), and E/003166, 003167, 003168 and 004944 are the minister's dispatches or drafts; all are in clear.
The other dispatches of the legation are in the Torre do Tombo, Lisbon (Ministério dos Negócios Estrangeiros, Legação de Portugal na Rússia), not scanned. This key should open them if they are in the same cipher.

## Transcription doubts

- the *b* sign (r) of *Budberg* (L02) - read: r (b); checked: image, decode, transcription (two AI transcriptions); the arch is rounder; not counted
- last sign of *Catolica* (L15) - read: gb (a); checked: image, decode, transcription; written over at the edge; not counted
- the *n* of *quanto* (R06) - read: s (n); checked: image, decode, transcription; small strokes across the top; not counted
- *Regente* (R16), q and ep - read: e and n; checked: image, decode, transcription; watermark and retouching; not counted

## Remaining gaps

- **Four words with a doubtful sign** (*Budberg*, *Catolica*, *quanto*, *Regente*) - blocker: needs-physical-access; the open scan has a watermark and is about 2,800 pixels wide. The sheet itself, or a scan without watermark, would settle them. Outside blocker: physical access.

## Escalation

- [x] siblings: the other records under Navarro's name in the collection looked at; all in clear
- [x] clear-pages: the minister's answer of 9 March 1807 (E/003166) agrees; no clear copy found
- [x] known-keys: the table "Cifra com Navarro, Branco, e Brito" (E/003165) is another key
- [x] print: a short web search; no print found
- [x] key-rebuild: from the signs alone (solve.py), 40 of 40 starts
- [x] retry: every sign compared with the image again by an independent AI agent

## Files

`transcription.txt`; `key.tsv`; `decode.py` (writes `decryption.txt`); `words.tsv` and `count.py`; `reading.md`; `translation.md`; `solve.py` and `solve.c` (key from the cipher alone, with controls); `replay.py` (for `docs/_replay.py`). No images are included; they are open on the archive's site.
