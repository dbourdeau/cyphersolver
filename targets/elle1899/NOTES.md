# Le Journal, notices headed "Elle", "6.", "13." and "24.", April to July 1899

Status: read, 31 December 2026: 80 of 82 words are read (65 straight from the key, 15 with a slip of the press in a clear word); the other 2 are a proposal and a probable name.

Seven notices in the *Petite correspondance* of *Le Journal* (Paris), 12 April to 26 July 1899. Four are headed "Elle"; the three of July are headed "6.", "13." and "24.". All seven use one key, and three of the "Elle" notices and one of July close or nearly close with *baisers fous* or *rend fou*, so they are probably one correspondence. That is an inference: only the key is certain.

## Source

BnF, *Le Journal*, `cipher.txt` gives the ark, the view and the transcription of each notice. They were found in the OCR of the Hugging Face dataset PleIAs/French-PD-Newspapers and then read from the BnF page images. No person has checked the transcription.

## The cipher

A shift of six places in an alphabet of 25 letters without w: a is written g, b h, ... s z, t a, ... z f (`key.tsv`). Words are kept apart, accents dropped, and numbers left as figures.

The method is a known one on the project: issue #4932 (bryceadams) reads other *Le Journal* series in 25-letter shifts, among them one with this same shift under another heading. The seven notices here are not in it.

## Text

| Date | Reading |
|---|---|
| 12 April | Serai [vendredi] [dix] heures et [trois] heures devant [magasins] Printemps. |
| 3 May | Pensée [posséder] [bientôt] mignonne adorée pendant cinq heures rend fou. |
| 6 May | [Oublié] écrire. [Apporterai] gros journal pas sage. Baisers fous. |
| 24 May | Tâche [coucher] campagne dimanche 28. Irai dix heures soir. Baisers [fous]. Écris Carcassonne. |
| 8 July | Reçu lettre. Serai quinze au 20 Limoges. Organiserons Vichy. Baisers fous. |
| 19 July | Reçu [lettre]. Petit [colonel] sera dimanche Limoges. [Écris] ami mange 3 [amis]. |
| 26 July | Merci lettre {si} adorée. Écris encore. Rien changé. {Loul} [écrira] Vichy et mangera jolie mardi matin et soir. Prévenez 3 amis. |

`fraction_read` counts only the 65 words that come straight from the key: 65 of 82 (79 %).

Marks: [ ] = clear word with a slip of the press; { } = proposed. The punctuation is partly mine. English in `translation_en.txt`; the print, the key's output and the reading of every word are side by side in `decode.txt`.

The slips are letters that look alike in handwriting (o and k, d and a, u and n, v and i). In `gwuyaoygc` (6 May) the printed w, a letter the alphabet does not have, is a handwritten *vv*, the double p of *apporterai*.

## Why the reading is right

- `scripts/check.py` tries every shift of the 25- and the 26-letter alphabet. This key turns 49 of the 72 words of four letters or more into French words. The next best is the same shift in 26 letters (7 words); all the others give 0.
- "Dimanche 28" in the notice of 24 May 1899: 28 May 1899 was a Sunday.

## Remaining gaps

- `ro` (26 July) gives *li*; {si} fits the sense but needs a z misread as r.
- `rubr` (26 July) gives *Loul*, probably a name or a pet name.
- The end of the 19 July notice and the middle of the 26 July one are clear word by word, but their sense is not ("ami mange 3 amis", "mangera jolie").
- The writer and the addressee are unknown.
- Only March to October 1899 was searched, by OCR; a badly garbled notice could have been missed.

## Escalation

- Search *Le Journal* before March and after October 1899 for the same key (`hgozkyz` = baisers, `nkbykz` = heures).
- A person should check the transcription against the scans.

An AI agent (Claude) did this work for the contributor; no person has checked it.
