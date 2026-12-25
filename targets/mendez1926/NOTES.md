# mendez1926: Justo Méndez (El Paso) to Guillermo Rosas, July 1926: names in exchanged letters

Status: read in part. 6 of 7 cipher words come out of the key letter for letter (85.7%); the other is a slip of the writer, and its word is plain from the sense.
Key state: recovered. Letters exchanged in pairs: A-M, E-R, I-L, O-N, D-K, S-U, T-X; every other letter stands for itself.

CEHM-Carso (Centro de Estudios de Historia de México Carso, Mexico City), Fondo DCXXI, the papers of General Félix Díaz. 3 letters, in clear Spanish except for some names and words, which are enciphered by exchanging letters in pairs.

[Key](key.tsv) · [the cipher words, as written](transcription.txt) · [every word with its decode](words.tsv) · [readings and English](texts/) · [script](scripts/build.py)

| Letter | Date | From, to | Cipher words | Exact | State |
|---|---|---|---|---|---|
| [DCXXI.13.1244.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/13/1244/2/DCXXI.13.1244.2.0001.jpg) | 9 July 1926 | Justo Méndez, El Paso, Texas, to Guillermo Rosas Jr., Hotel Stowell, Los Angeles | 3 | 2 | read in part |
| [DCXXI.13.1245.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/13/1245/2/DCXXI.13.1245.2.0001.jpg) | 14 July 1926 | Justo Méndez, El Paso, Texas, to Guillermo Rosas Jr., Hotel Stowell, Los Angeles | 2 | 2 | read |
| [DCXXI.13.1249.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/13/1249/2/DCXXI.13.1249.2.0001.jpg) | 23 July 1926 | Justo Méndez, El Paso, Texas, to Guillermo Rosas Jr., Hotel Stowell, Los Angeles | 2 | 2 | read |

The count: a cipher word counts as exact when the pairs turn the letters on the sheet into the word (accents and case aside). `python scripts/build.py` writes `texts/decryption.tsv` and prints the counts. In the reading files ⟦ ⟧ marks a cipher word, `[?word]` a hole.

## Key
Every cipher letter of the seven words decodes under the seven pairs; CMEMVRN recurs four times as the same name; one slip (Grmi, R left as it is).

Seven pairs read from names the letters make probable: Caraveo, named in clear in the letter of 9 July and in a note at the foot of the letter of 23 July, and Estrada, named in clear on the same page as Ruxemkm. No gloss or key of the time.

## What the letters say
- **DCXXI.13.1244.2, 9 July 1926.** Eloísa Caraveo, the General's sister, died in Chihuahua on the 7th, so the business in hand is put off to the middle of next week. Méndez asks whether Rosas would not do better to come, to catch the first chance when the man comes to Juárez. The supporters of General Enrique Estrada are making a noise and say that General Díaz and Estrada have joined; the Department of Justice seems to know what the Estrada side is doing.
- **DCXXI.13.1245.2, 14 July 1926.** "Our friend" will be in Chihuahua by the 15th at the latest; they are trying to get in touch with him and learn whether he will come to Juárez as he promised. The cuttings sent show why General Caraveo was away. Don José Elías, well connected in Chihuahua and "very much a friend of the man we need" (Caraveo), will call on Rosas; Lozano is anxious for a result.
- **DCXXI.13.1249.2, 23 July 1926.** Things in Mexico get worse each day, and Caraveo, even if he wanted to, will not be able to leave Chihuahua later on; Méndez begs Rosas to come, so that the man can come to Juárez on some pretext before 1 August. Aguilar brought a message from Juárez: the Governor and the municipal presidents of Chihuahua and Juárez are to be removed. Méndez adds that some chiefs seem ready to break with the Centre, so Rosas should come so as not to let Caraveo commit himself to them. A note at the foot names "Samuel Caraveo", the brother mentioned in the message.

## Transcription doubts
One reader (an agent of the same model) transcribed the cipher words from the scans. Every doubtful letter and every word the key does not give letter for letter:
- `Grmi` (DCXXI.13.1244.2, p2, l.12) - read: Grmi = geal, for Gral.; checked: image, decode; the letters are clear on the sheet; handwritten, underlined; slip: R left as it is (= e): GEAL

## Remaining gaps
- Grmi (DCXXI.13.1244.2), a slip of the writer - blocker: no-key-material; The letters are clear on the sheet; R is left as it is, so the key gives GEAL; the word is Gral. from the sense (Gral. Díaz).
- a held-out test of the key - blocker: too-short; Seven cipher words in three letters; every pair was needed to read them.

## Escalation
- [x] siblings: the three letters of Justo Méndez that the hunt found are all used; DCXXI.13.1251.1, a letter to General Marcelo Caraveo of the same weeks (named by the hunt), was not opened for this write-up
- [x] clear-pages: every page of the three letters looked at; the clear text names Caraveo and Estrada
- [x] known-keys: the pairs of duhart1921, duhart1926, pacheco1926, the Laredo letters (laredo1926) and Uriburu (uriburu1925) do not fit
- [x] print: this repository (targets, catalogue, leads, research/latam_mexico/cehm_hits.json) and the local harvest of DECODE's public list: nothing
- [n/a] key-rebuild: every letter that occurs has a value
- [x] retry: the one slip looked at again on the scan; the letter is an r
- [n/a] physical: the scans are legible

## Prior work
Checked on 25 Dec 2026: this repository (targets, catalogue.json, research/leads.json, and research/latam_mexico/cehm_hits.json, the list of CEHM records of the sweep of 28 Oct 2026, which has none of these letters), the existing Félix Díaz targets (duhart1921, duhart1926, pacheco1926, pacheco1927, servin1923, perez1923, mariscal1922, seavell1923 and the others in DCXXI: no target has these letters or this key), and the local harvest of DECODE's public list (no DCXXI or CEHM record). Not checked: a web search, published histories of the felicista exile in the United States, and the El Colegio de México and INAH holdings (outside the access allowed for this work). No claim of priority beyond that.

The letters were found and first read in the hunt of 24 Dec 2026, lane `mexico6` (`research/hunt_2026-12-24/mexico6/held.json`, in the hunt's checkout; not on main when this was written). That record gave the seven pairs and six of the seven words.

## Limits
- No person has checked the transcription or the reading. All readers are agents of the same model.
- Only the cipher words are transcribed, with a few clear words around them; the rest of each letter is in clear and is summarised, not transcribed.
- The identifications of the people named come from the letters and their glosses; they were not checked in other sources.

## Images
CEHM's public viewer (visor.cehm.org.mx), no login. The scans carry the stamp "Centro de Estudios de Historia de México, Fundación Carlos Slim" and the site says "Todos los derechos reservados"; no terms of use were found. The scans are linked, not copied.
