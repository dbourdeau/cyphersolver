# marie1550: three letters to Simon Renard, 1550 (Besançon, Ms Granvelle 71)

**Already solved at the time, and in a published cipher.** Each of the three letters carries a decipherment on the page. The cipher is the Imperial cipher of Jean de Saint-Mauris, published by Pierrot, Desenclos, Gaudry and Zimmermann (HistoCrypt 2023). What is new here is the sign transcriptions, the match with that cipher, and two corrections to the catalogue (entries 11558 and 11559).

| Letter | Folios | Cipher | Decipherment on the page |
|---|---|---|---|
| Mary of Hungary to Renard, 30 March 1550 | 97r-98r | 30 lines, French | margin, with a hole |
| Mary of Hungary to Renard, 22 April 1550 (11558) | 102v-103r | 9 lines, French | foot of f. 103r, later hand |
| Maximilian and Maria to Renard, Valladolid, 4 August 1550 (11559) | 124r | 4 lines, Spanish | margin |

The catalogue followed the printed inventory, which mentions no decipherment for 11558 or 11559. Both have one.

## The test, as it was run

The protocol was hashed before any sign was transcribed (`test/PROTOCOL.md`, `test/frozen_sha256.txt`).

1. `key.tsv` was built from the letter of 30 March and its marginal decipherment only, and frozen.
2. The letter of 22 April was transcribed and decoded with that key before the note at its foot was opened.
3. The decode was compared with the note, once.

| Held-out letter of 22 April, frozen key | Similarity to the note | Best of 2,000 shuffled keys |
|---|---|---|
| Reader A, whole note | 0.915 | |
| Reader A, without *faire l'essay. Mais* | 0.954 | 0.326 |
| Reader B (blind, 9 lines), whole note | 0.934 | 0.315 |

The bar was 0.85, so the test passes on the whole note. The second row should not be used alone: reader A had missed a cipher line (102v.5, beside the ink stain), and those words were set aside only after the note was open. Reader B, a separate agent that saw no key values and no note, found the line: it reads *faire l'assai mais*. On the eight lines both read, 143 of 150 signs are the same.

**Letter of 4 August: test failed.** The frozen key gives 0.807 against the marginal decipherment, under the bar of 0.85 (best shuffled key 0.391). Nineteen sign types in it were not in the frozen key. In addition reader A had seen the marginal text before transcribing, so this was not a blind test. With the published values added it reaches 0.949; that is a fit, not a test.

## The cipher

One sign for a letter, and one sign for a consonant followed by a vowel: no mark = e, dot below = a, dot above = i, line below = o, dot at left = u. Double consonants have their own sign. There are nulls.

`key.tsv` was derived without the published table, which was found afterwards. The structure is the same, and the signs compared by eye agree. `key_additions.tsv` gives the values used for signs missing from the frozen key, with the source of each: the published table, its mark rule, or the marginal text. Labels in `key.tsv` describe shapes; they are not the authors' names for the signs.

## Where the cipher and the decipherments differ

- 22 April: the cipher has *decha*, *l'assai*, *requiz*, *grant*, *aultre*; the note has *deça*, *l'essay*, *requis*, *grand*, *autre*.
- 30 March: the cipher supplies the words lost in the hole of the margin, *entre France et (Angle)terre, mais nous n'avons encores eu la*.
- 4 August: the cipher repeats *que* after *dezia*; the margin does not.

## What is not settled

- 22 April, 102v.2: a scrap of paper covers the end of *envoi[ez]*.
- 4 August, 124r.2: the sign after the second *que* has no value (the margin has *se*), and the next is read *ge* by both readers where the margin needs *ha*.
- 4 August: the two transcriptions use different labels for several signs of this hand and were not reconciled sign by sign.
- 30 March: one transcription only, made with the marginal text in view.
- The transcriptions were made by AI agents. No person has checked them.

## Prior work

- C. Pierrot, C. Desenclos, P. Gaudry, P. Zimmermann, "Deciphering Charles Quint (A diplomatic letter from 1547)", HistoCrypt 2023, doi:10.3384/ecp195704: the key (fig. 3), rebuilt with letters of Ms Granvelle 70. They cite earlier reconstructions by Stix (1934-1936) and Tomokiyo (2022).
- S. Tomokiyo, "Three Ciphers Used in Correspondence between Granvelle and Simon Renard" (Cryptiana, 21 March 2026), after E. Pich-Ponce (2023): Mary used this first cipher and also a third one, that of `charlesv1554`. These three letters are in the first.
- DECODE, public list searched without login on 23 December 2026: no record under Besançon, Granvelle, "Mary of Hungary" or "Marie de Hongrie". The one Renard record is R9959 (Simancas, 1554, Non-decrypted). R1185 (Madrid, BNE MSS/7913/127, 1548, status Decrypted) is a letter of Jean de Saint-Mauris, and is another letter.
- In print: not settled. According to the catalogue entry, Weiss III prints letters from Mary to Renard of February and March 1550 and not that of 22 April. We did not find a scan of Weiss III, so the letter of 30 March may be in print. The *Calendar of State Papers, Spain*, X could not be opened (server error).

## Images

Bibliothèque municipale de Besançon, Ms Granvelle 71, ark r5k4p9st70xj on memoirevive.besancon.fr, views 196-198, 206, 207 and 241, downloaded on 4 November 2026. On 23 December 2026 the site answered with an anti-robot page; nothing was requested after that and its terms of use could not be read. No image is reproduced here.
