# Lane print: ciphertexts reported in books and journals printed before 1950

21 Dec 2026. Result: 10 ready (3 with the ciphertext printed, 7 known from an editor's note), 19 held, 0 pending.

## Routes

| Route | Use | robots.txt, 21 Dec 2026 |
|---|---|---|
| archive.org full-text search, metadata, plain-text OCR, page images | main route | allows the paths used (blocks only `/control/` and `/report/`) |
| ia601608.us.archive.org, be-api.us.archive.org | page lookup | no robots.txt (404) |
| www.google.com `/books/feeds/volumes` | 335 phrase queries, one per 2.5 s | **disallows `/books/`** |
| books.google.com text output | one try, 403 | disallows; stopped, not retried |

The Google feed was stopped when the robots rule came in. Daniel then decided that robots.txt does not stop the sweep, and one more
feed query was run. The records first found there were checked in archive.org copies: Brasset 1650, Maury 1800, Bettini 1469 and
Nevers 1594. `pending_route.json` is now empty.

University of Pennsylvania hosts (Colenda, OPenn, digitalrepository) reset every connection, from curl, the browser pane and WebFetch.
No robots.txt could be read there.

## Terms run

Phrase searches: 33 on archive.org in the first list, 96 of 173 in the second, 335 on Google Books. Main families:

- English: "lines of cypher", "in undeciphered cipher", "not decyphered", "no key", "cipher omitted".
- French: "chiffre non déchiffré", "nous n'avons pas la clef", "n'avons pu déchiffrer", "chiffres dont la clef manque".
- German: "Chiffren ohne Auflösung", "nicht aufgelöste Chiffre", "Schlüssel fehlt", "nicht zu entziffern".
- Italian: "cifra non decifrata", "senza decifrato", "manca la decifrazione", "brano in cifra", "poscritto in cifra", "righe in cifra".
- Spanish: "cifra sin traducir", "sin descifrar", "párrafo en cifra".
- Russian: "шифр не разобран".

**Hit counts per term are not reproduced here.** They are in the run logs in the session scratchpad (f1, f3, g1, g2), which will not
last. The archive.org search was slow in the evening; three Spanish queries returned errors.

OCR texts: 692 of the 1,029 volumes listed were downloaded and searched by pattern (unread phrase near a cipher word, and runs of
numbers): Nuntiaturberichte, Oxenstierna, Politische Correspondenz, Russian SIRIO, Vorontsov, Kurakin, Christian IV, Danske Magazin,
Granvelle, Monumenta Hungariae, Acta Tomiciana, Acta historica Poloniae, Lanz, Staatspapiere and others. The pattern search depends on
OCR quality, and Fraktur volumes are poorly covered. A volume without a hit is not proved empty.

## Ready

| Item | Evidence |
|---|---|
| Gustav II Adolf to Oxenstierna, 23 July 1632 | whole ciphertext printed, pages viewed; keys already in the repo fit in a trial |
| Aerssen to Valcke, 11 May 1601 | ciphertext printed, pages viewed; partly translated, so a crib exists |
| Bauman to Meerson, February 1902 | three short groups printed, pages viewed |
| Hans Rudolf to Duke Johann Friedrich, 1549 and 1551 | two letters as one entry; editor lacks the key |
| Brasset to Brienne, 4 August 1650 | about 25 lines of cipher left out by Waddington |
| Finocchietti to Montealegre, 16 March 1740 | no decipherment, by Schipa's note |
| Gustav II Adolf to Magdeburg, 24 April 1631 | gaps left undeciphered |
| Frederick II to Zieten, 14 July 1758 | closing passage unread |
| Maury to Di Pietro, 23 September 1800 | four lines unread |
| Bettini to the duke of Milan, 6 July 1469 | a few lines unexplained |

Weak points: for the seven "not online" records no manuscript was seen and the cipher length is an editor's word. Present shelfmarks
are unchecked for most, and whether the Naples file of 1740 survived the war is unknown.

## Held, and why it matters

- **Best lead: University of Pennsylvania Ms. Codex 536** (Cardinal Francesco Maria de' Medici to Montauti, 1688-99). Ridolfi in 1928 says
  many letters have long cipher passages with no decipherment. It needs one look at the images. `targets/montauti1692` has a key.
- Nevers, 15 May 1594: the edition says the key is lacking, but the BnF catalogue of fr. 3626 lists a decipherment at f. 53.
- Most of the others (Google snippets, the Castiglione letters) lack dates, names or a statement that they are unread.

## Left out

- Already in the catalogue or leads: Bornstedt 1743 (8970), Rákóczi 1659 (4023), the Farnese papers in Cauchie (1111-1125), the archive of Lope
  de Soria (BRAH 98), the Clarendon calendar, Rudolf August to Plön (lead 4008).
- Read by the editors: Leopold I's rescripts to Pötting, 1669-73.
- Solved at sight, not an entry: two number groups in a travel journal of 12 November 1796 (Barbey, *Félix Desportes*, p. 327), A=1 with no J:
  "des gouttes" and "delaplanche".
- Single names or codes only: Wartenberg, Irmer, Bezold, Retz.
- BnF fr. 3029 and 3092: not searched for, not entered.

## Left to do

- The remaining 77 phrases of the second list (Portuguese, English variants, Hungarian, Polish, Czech, Scandinavian, Dutch) and most of 26 Russian ones (started, stopped at wrap-up, results not read).
- 337 listed volumes not downloaded. HMC reports outside the coverage list, CODOIN, Archivo Histórico Español, Rijks Geschiedkundige
  Publicatiën and Archives Orange-Nassau were not searched volume by volume. Groen van Prinsterer's 1650 volume should be checked for Brasset.
- Not tried: Gallica texts, HathiTrust, Persée, DigiZeitschriften, BHO, dLib, Wikisource.
