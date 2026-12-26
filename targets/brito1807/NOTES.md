# Francisco José Maria de Brito, Paris, to António de Araújo de Azevedo, 30 July 1807: how to answer Napoleon's demand on the ports

Status: read, with the decipherment of the time. The key rebuilt from it gives 305 of the 314 cipher words (97.1%) with nothing supplied. Eight of the other nine are slips of the writer and one has a doubtful sign; the decipherment of the time gives all nine.

**This is not an independent solution.** The Portuguese ministry deciphered the letter when it came, and that decipherment is filed with it. New here are the transcription of the signs, the key, the full text with the words the clerk changed, and the translation.

**The letter.** Office no. 10 of Francisco José Maria de Brito, of the Portuguese embassy in Paris, to the minister António de Araújo de Azevedo, later Conde da Barca. Arquivo Distrital de Braga (University of Minho), papers of the Araújo de Azevedo family,
PT/UM-ADB/FAM/FAA-AAA/E/003481, item 1412156: <http://pesquisa.adb.uminho.pt/descriptions/1412156>. Nine images. The opening is in clear; the cipher starts on image 1 and fills most of image 2. Images 4 and 5 are the decipherment, headed "N.º 10", in another hand, with dots where the letter is in clear.
Images 7 and 8 are an enclosure in French, in clear.

## What the letter says

1. The Emperor has made a categorical demand to the Portuguese ambassador. The ambassador told Brito what passed with Hauterive, and the two agreed on a step to take.
2. In cipher: the ambassador has no authority to tell D. Domingos de Sousa Coutinho, the minister in London, but thinks it his duty. Once the Spanish ambassador and the French chargé make the demand in Lisbon it will be public, and the English Factory will call on London for help. D. Domingos should therefore be told at once, so that he can ward off
   any measure against the Portuguese colonies and trade. A message from Paris saves the detour by sea.
3. Brito has offered to carry the despatch to Holland and send it on to London from there. To Talleyrand he will say that he is going to take the waters at Spa.
4. The Abbé Correia has passed the arguments against the demand to influential people; they are enclosed. Brito suspects the "intrigues" of "Barrera" and Izquierdo, and an indiscretion of Talleyrand's wife.

The enclosure ("Documento do Officio N. 10. Rezoens circulantes contra a intimação") argues that to shut the English out of Portugal is the blockade that harms France most: English contraband would supply the Portuguese colonies and amount to opening Brazil to the English, the Portuguese flag would lose its neutrality, and French manufactures would lose the Portuguese market.
It was read on the image and summarised, not transcribed.

## How the cipher works

One sign for one letter, with several signs for the common letters: 89 signs in all. There are no spaces between words and no code words. Three signs are stops. A small figure over a consonant adds the vowel after it: 5 = a, 4 = e, 3 = i, 2 = o, 1 or a tick = u.

One line, worked (P1.01 and the start of P1.02; names of signs as in `key.tsv`):

    LH oo Yc K2^5   o- ! z   d u a   LM y h
    a  i  n  d+a    q  u e   e l e   n  a o      "ainda que ele não"

The written rules for a cipher of the Paris embassy of November 1807 in the same papers (FAA-AAA/E/003827, <http://pesquisa.adb.uminho.pt/descriptions/1412815>) use the same figures for the vowels. Brice Dudout listed that key in issue #3966 on 25 December 2026. The table headed "Cifra com Navarro, Branco, e Brito" (FAA-AAA/E/003165, <http://pesquisa.adb.uminho.pt/descriptions/1411834>) names Brito but is another key.
Two more ciphers of the same ministry have folders of their own: [`ega1805`](../ega1805/) (Madrid, 1805) and `navarro1806` (St Petersburg, 1806). The three keys differ.

## What was happening

After Tilsit Napoleon turned to Portugal, the last open door of British trade on the continent. On 19 July 1807 he ordered that Portugal be told to close its ports to British ships by 1 September; the French and Spanish representatives handed over the demand in Lisbon on 12 August
([Invasion of Portugal (1807)](https://en.wikipedia.org/wiki/Invasion_of_Portugal_(1807))). This letter was written between the two dates. It shows the embassy in Paris planning to warn London before the demand was made in Lisbon. The French and Spanish envoys left, Junot marched in, and the court sailed for Brazil on 29 November 1807.

The ambassador is not named. He is D. Lourenço de Lima: the Conde da Ega, writing on 13 July 1807, calls him "meu colega D. Lourenço de Lima" (FAA-AAA/E/003328, <http://pesquisa.adb.uminho.pt/descriptions/1412003>, in clear). "Barrera" (the clerk has "Barrère") is probably Bertrand Barère, and Izquierdo is Godoy's agent in Paris; both are our identifications.
"Antes de ele chegar" at the end does not say who "he" is; Talleyrand is our guess. Whether Brito went to Holland was not looked into.

## How the key was made and tested

1. Two AI agents transcribed the signs, the second without sight of the first copy: 98.1% the same. The differences were settled on the image by shape, before decoding.
2. The decipherment was laid against the signs and each sign given its letter.
3. **Held-out test** (`heldout.py`; pass mark written first). A program made its own table from the first two pages and their decipherment and applied it to the third page: 0.946 of the letters agree with the clerk's text (pass mark 0.88). A thousand tables with the values shuffled reach 0.336 on average and 0.386 at best.
   At the first run, with the clerk's text typed slightly differently, the figure was 0.944. The same agent had read the whole letter before the test was written, so the test is of the key, not of the reader.
4. `words.tsv` gives every word with its signs and says whether the key alone gives it. The word division is ours. Nine of the 305 words need a sign that occurs only once, whose value comes from that one place.

## Where the key corrects the clerk

| place | cipher | clerk |
|---|---|---|
| P1.06 | *julga* do seu dever: the ambassador thinks it his duty | *julgo*: "I think it", which gives the thought to Brito |
| P2.26 | para *este* fim | para *esse* fim |
| P3.13 | *Barrera* | Barrère |
| P3.25 | antes de *ele* chegar | antes delle chegar |

The rest is spelling (*rezoens*, *Brezil*, *embaixador de Hespanha*, single l in *ele*). The first is the only one that changes the sense.

## Transcription doubts

| word | what the signs give | remark |
|---|---|---|
| Souza | *iouza* | slip of the writer: the sign for i instead of s |
| serviço | *fervico* | slip: f for s |
| encarregado | *eocarregado* | slip: o for n |
| recorrerão | *recrrerao* | o left out |
| proposta | *propota* | s left out |
| ministerio | *minisserio* | s for t |
| se | *ae* | slip: a for s |
| Londres | *loodres* | slip: o for n |
| aquele | *aq?ele* | the sign after q (P2.11, first) is over-inked or corrected and looks more like the arrow for z than the stroke for u |

One sign under an ink blot and one struck out by the writer are left out of the transcription; no letter is missing at either place. In each of the slips the sign on the page is clear; in *eocarregado* and *loodres* the angle that stands for n is turned the other way, which makes it o. The nine words are not counted.

The same in the house form; the image checks are the contributor's, the review did not open the images:

- sign after q in *aquele* (P2.11) - read: the stroke for u, doubtful; checked: image, decode, transcription (the contributor's two copies); over-inked or corrected, looks more like the arrow for z
- the eight slips in the table - read: as the signs stand; checked: image, decode, transcription (the contributor's two copies); clear on the page, wrong for the word

## Who read it before

The clerks of the ministry in 1807, whose decipherment is with the letter. No print or modern reading was found in a search of the web for the letter, its people and its phrases. Not seen: A. Fugier, *Napoléon et l'Espagne* II (1930), and the older histories of Portuguese diplomacy, which are the likeliest places. Nothing on it was in this repository on 25 December 2026.

## Other letters in this cipher

None found. Brito's other letters of 1807 in the collection (E/003473 to E/003485) were looked at on the images: all in clear. The embassy's own papers are in the Torre do Tombo, Lisbon, and were not seen; this key should open what is in the same cipher.

## Checks

An AI agent that had not worked on the letter was given the transcription and the key, wrote its own decoder and divided the words itself before it saw ours: 305 of 314, with the same nine failures. It compared all 1,366 signs with the images and found no difference, and checked the decipherment, the table above and the translation. No person has checked the signs yet.

## Remaining gaps

- **Nine words are not given by the signs as they stand.** Eight are slips of the writer and cannot be closed; the decipherment of the time gives them all. The ninth, *aquele*, has a sign that is over-inked or corrected; only the sheet itself could show what is under the ink. Outside blocker: physical access.

## Files

`transcription.txt`; `key.tsv`; `decode.py` (writes `decryption.txt`, counts from `words.tsv`); `reading.md`; `translation.md`; `contemporary.txt` (the decipherment of 1807); `heldout.py`; `replay.py` (for `docs/_replay.py`). No images are included; they are open on the archive's site.
