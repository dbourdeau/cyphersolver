# farnese1580: Alexander Farnese to Philip II, Mons, 7 June 1580

> Moved on 31 December 2026 from `targets/farnese1580` into `targets/genova1580/farnese1580` (one key, one entry). The entry in force, with its profile and page, is [`targets/genova1580`](../NOTES.md). The profile of this folder as it stood is kept as `profile_before_merge.json`.

Status: **read** (860 of 898 cipher words, 95.8%, strict count)
Key state: known (Cp.30), with new code words; five codes open

Catalogue 745, one of its 30 letters. Simancas, Archivo General, EST,LEG,1416,225, [PARES 3579214](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3579214). Images 3-5 are the cipher (82 lines), 6 the ending in clear, 8 the back. The back says "Descifrosse": the letter was deciphered in 1580, but that text has not been found.

Method: read with known key.

## The key

Philip II's cipher Cp.30, after Devos and Tomokiyo, as in targets/genova1580/key_frozen.tsv. A number or letter is the consonant, the mark after it the vowel, the mark above it the last consonant. key.tsv lists every written form with its value and where the value comes from. The contributor's copy writes one letter g for three signs of the cipher, 9 (a), q (que) and g. The review parted them by their value.

New here are the code words. With a cross: 6 pero, 7 persona, 11 plaça, 12 plática, 21 porque, 38 prudencia, 41 cual, 44 cuando, 58 remedio, 70 rey, 87 señor, 95 soldado, 113 también, 117 término, 118 tiempo, 133 verdad. Without: 52 antes, 66 aun, 82 campaña, 98 caballo. They come from the sense, and their numbers run in alphabetical order, together with 123 trato and 145 V.Md., which were known, and 45 cantidad (we found no record of where this value comes from). In letters: lo cosa, pa designio, ra diligencia, re dinero, r' Dios, ta duque, ful francés, ril infantería, zel infante, ham manera, hom marqués, som merced. These have no order to support them. **Changed on 31 December 2026:** `ril` is *gente*, not *infantería* (Carlos Ortega, issue #5632; test by Brice Dudout, PR #5655). *gente* is given for `ril` by the decipherments of the time of other letters in this cipher (targets/genova1580/mendoza1581; issue #5632), and it fits the alphabetical order of the code words, which *infantería* does not. It stands three times here (3.22, 4.18, 4.21), and both words fit the sentences. key.tsv, decryption.txt, reading.md, translation.md and words.tsv are changed; the count stays 860 of 898. `som` = *merced* is also doubtful: elsewhere `som` is *ninguno* and *merced* is `Jom`, so the sign at 4.02 and 5.11 may be a `Jom` miscopied. The image has to be looked at, so *merced* is not changed. The table of 1577 also has `pum` *municiones* and `sum` *novedad*, two of the codes that are open here; not tried.

The key of targets/genova1580/alcanices1580 is Cp.30 too, as the contributor now says.

## Count

860 of 898 cipher words are sure (95.8%). The 38 holes: 18 slips, 13 doubtful words, and 7 not understood. `python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- The frozen table of genova1580, in our own script, over all groups: the same syllables as the contributor's.
- The code words of the numbers: in alphabetical order, with the ones known before.
- Kervyn de Lettenhove, *Les Huguenots et les Gueux* VI (1885), pp. 30-32 (archive.org): the same plot, from Farnese's letters of 13 and 14 June and 3 July 1580. This letter is not cited there.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the photographs; the contributor's test with shuffled keys; the ending in clear. No person has checked the reading.

## Transcription doubts

- signs with ? in transcription.txt (3.15, 3.19, 3.24, 4.22, 4.30, 4.32, 5.04) - read: as copied; checked: image (contributor, two readers), decode
- 9, q, G - read: by value; checked: image (contributor writes g for all), decode

## Remaining gaps

- 18 words with a slip of the encipherer, such as podos for todos - blocker: illegible; the cipher has another letter than the word; the words are clear from the sentence
- 13 words with a doubtful sign, or with a code word that rests on this one place - blocker: needs-physical-access; a sharper image, or the decipherment of 1580, would settle them
- 7 words: the codes quum, pum, sum, zol and dil, and the words cree and go - blocker: open-codes; each code stands once, and none is in the published table

## Escalation

- [x] siblings: genova1580 and alcanices1580 use the same cipher. The other letters of catalogue 745 were not tried here.
- [x] clear-pages: the ending is in clear and does not repeat the cipher part.
- [x] known-keys: Cp.30 settles the letter.
- [x] print: Kervyn de Lettenhove tells the plot; no edition of the letter was found. Lefèvre, Van der Essen and Griffiths not checked.
- [x] key-rebuild: the new code words are in key.tsv.
- [x] retry: the contributor went over the differences of his two copies on the image.

## Credit

Carlos Ortega (coforfe), with Claude: copy, use of the key, code words, reading and translation (issue #5445, https://github.com/coforfe/carta-farnesio-1580, texts CC BY 4.0). The table: J. P. Devos and S. Tomokiyo (Cryptiana). First use of Cp.30 here: Brice Dudout (genova1580). Strict count and check of the key: the review (AI agent).
