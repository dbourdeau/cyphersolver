# ortega1876: telegram of Coronel Pablo P. Ortega, Saltillo, 7 September 1876

Status: **read in part**. 12 cipher words: 8 straight from the key, 4 holes (*pueden*, *conseguirse*, *aunque*, *puedo*: each has one or more wrong or missing signs on the form, and there is no clear copy). 66.7% of the cipher words. **From the image alone: the same, 8 of 12**; no sign that counts here is of doubtful shape.

The key is no longer only from this text: Ortega's telegram of 30 August 1876, with its clear copy of the time, confirms every value the reading uses (below). That does not mend the four words, because their signs are wrong, not doubtful. As far as we know nobody read this telegram before us.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [decode.py](decode.py) · [sources](sources.tsv) · Hernández's telegrams of the same weeks, in another key: [hernandez1876](../hernandez1876/NOTES.md)

## The telegram

AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/10843, [PDF p. 26](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10843.pdf#page=26), on Memórica México: a form of the telegraph office in the Palacio Nacional, Mexico City, "Depositado en Saltillo el 7 de Setiembre de 1876", received at 2.05 p.m., addressed to the Minister of War, signed in clear "C. Corl. Pablo P. Ortega = Saltillo". The whole text is in cipher, a run of single letters without word breaks, with the Spanish question marks written in clear. Below it, Escobedo's reply in clear: "México Setbre 7/76. Si dan las mulas en los seis cientos pesos, puede V. tomarlas. Escobedo."

## What it says

"The mules can be had for six hundred pesos, though they want seven hundred. May I take them?" The four words in italics below are supplied from the sense and the reply: *Pueden conseguirse* las mulas en seiscientos pesos, *aunque* quieren setecientos. ¿*Puedo* tomarlas?

## What was happening

From the documents: Ortega telegraphed from Saltillo (Coahuila) to the Minister of War, Escobedo, as "Corl." (coronel). On 30 August 1876 he had telegraphed (exp. 11631, pp. 61-63) that Juan Francisco had come in with 30 horses and gone out to reinforce Agüero, that the townsmen had guarded the town on foot and on horseback overnight, that a band (*gavilla*) of Farías had been pursued to Arteaga without success, and, in cipher, that he was without resources or money, owed three hundred pesos, had the telegraph line cut, and did not know what to do with the garrison unless the minister helped him; Escobedo answered on 31 August that funds would be sent by draft. The telegram of 7 September asks leave to buy mules at 600 pesos.

Our inference, not from these files: 1876 is the year of the revolt of Tuxtepec against President Lerdo de Tejada, in whose government Escobedo was Minister of War, and the north-east was one of its theatres (general knowledge, not checked against a source here).

## How the cipher works

Simple substitution by reciprocal pairs: the letters of each pair stand for each other (a and b, c and r, d and l, e and g, i and j, m and p, n and h, o and v, s and ll, t and ñ, u and x), and q stands for itself. The letters are written one by one without word breaks.

Worked line: `m g ll v ll`: m = p, g = e, ll = s, v = o, ll = s, so *pesos*.

Reciprocal alphabets were in use in the same files in 1876: [bandala1876](../bandala1876/NOTES.md) (Querétaro, 3 Nov 1876, read by warrofua) has eleven pairs, but only a/b is shared with Ortega's; Hernández's key ([hernandez1876](../hernandez1876/NOTES.md)) is another set of pairs.

## The key, and where it comes from

The pairs were first recovered on 26 Dec 2026 from this telegram alone: *las, mulas, en, seiscientos, pesos, quieren, setecientos, tomarlas* come out of eleven pairs and q. They are confirmed independently by Ortega's telegram of 30 August 1876 (exp. 11631, PDF pp. 61-62; cipher from the middle of p. 61 to p. 62), whose clear copy of the time is on p. 63: "Sin recursos y sin dinero. Debo trescientos pesos. Comunicación telegráfica interrumpida. Si V. no me auxilia no sé qué hacer con la guarnición pues no tengo quien me preste." Its cipher, set against that copy, gives these words exactly with the same pairs: *sin* (twice), *dinero*, *Debo*, *pesos*, *no*, and *ausilia* (so spelled), and *que* with the clerk's q-shaped g for e. These cover a, b, c, d, e, i, l, m, n, o, p, r, s, u; t is the first sign of *trescientos* (written ñ). [key.tsv](key.tsv) names the words for each value. The 30 August telegram is badly received (c written for r or e, n for ñ, f for i, h for c and other faults in many of its words), so it is used here as key evidence only and is not transcribed in this folder (Remaining gaps).

`docs/_validate.py` (es-modern): 52 read signs, 43 letters: **too short** for the test. Pairs file: [validation.tsv](validation.tsv) (signs of the four holes left unread).

## The four holes

| Word | Signs | Key output | What the image shows |
|---|---|---|---|
| pueden | Ll x g l g h | sueden | the first sign is a clear capital Ll (a capital L and an l, as the clerk writes Ll at the start of a word); p needs m |
| conseguirse | r v c ll e x f c ll g | corsgu?rse | n is written c (needs h); the g of *e g* (needs g e) is missing; i is written f (needs j). f has no value in the key |
| aunque | b x c q x g | aurque | n is written c, firm; needs h |
| puedo | P x g l v | muedo | the first sign is the clerk's capital P (the same shape as the P of "Pablo P." in the signature); p needs m |

Each sign is firm on the image; none is a doubtful shape, so the project's context rule does not apply and the words stay holes. Two patterns point to the line, not to the key, but they do not mend the words: c for the h of n (twice here) and f for the j of i (once here, and in *trescientos* in the 30 August telegram). A hypothesis of ours: in American Morse, the code of the Mexican lines in 1876 as far as we know, h is four dots and c two dots, a space and a dot, so a badly spaced h is read c; j is dash-dot-dash-dot and f dot-dash-dot. Escobedo's reply repeats *las mulas en ... seiscientos pesos ... tomarlas*, all of which the key already gives; it does not repeat the four holes, and it is the minister's own wording, not a copy, so it does not give them.

## Transcription doubts

The telegram was copied twice: by the agent that decoded it (26 Dec 2026), and blind by a second agent from the image alone before any decoding, with every shape the image allows (output kept in our project files). The blind copy lists g or q for the first sign of *aunque*'s q and for the first sign of *quieren* (q in both; the word *que* elsewhere in Ortega's telegrams has the same q), and notes that the second sign of line 4 (x of *aunque*) is written over another letter. Neither changes a count. This folder was checked against the image at 2,200 pixels and enlarged crops on 27 Dec 2026.

## Checks

```
python targets/ortega1876/decode.py --check     # decryption.txt is the key output; the 4 differences are as declared
python docs/_replay.py ortega1876 --check       # 12 words: 8 exact, 4 marked; reproduces
python docs/_validate.py ortega1876             # too short
```

## Who read it first

Us (Andrew Beling, with AI agents), 26-27 Dec 2026. This repository's hunt of 23 Dec 2026 lists Ortega's telegrams of August-October 1876 in exp. 11631 (pp. 61-62, 100, 103-105) with the clear copy on p. 63 among the held items ("Pablo P. Ortega, Saltillo, August-October 1876": `research/hunt_2026-12-23/mexico/held.json`), and names an Ortega key among the 1876 keys it found; it does not mention this telegram in exp. 10843 and did not write out the key or a reading. Nothing else on it was found in this repository (gh search code and pull requests for Ortega, Saltillo, 10843, 11631, Escobedo, 27 Dec 2026; the catalogue has no entry).

## Remaining gaps

- **pueden, conseguirse, aunque, puedo**: wrong or missing signs on the form, received in Mexico. No clear copy is in exp. 10843. Ortega's copy as sent (his copybook at Saltillo) or a decipherment in another file of the Ministry would settle them. Blocker: needs a record not online.
- **Ortega's other telegrams in this key** (exp. 11631: 30 August, pp. 61-62, with its clear copy p. 63; 20 October, p. 100, which opens with *Charles*; 21 October, pp. 103 and 104, two copies of one telegram; 21 October, p. 105): not in this folder. They are on Memórica, downloaded, and workable by us; they belong with this folder and should be added before it is posted.

## Escalation

Siblings: done for the key (the 30 August telegram and its clear copy confirm it). Clear pages: Escobedo's reply checked; it does not give the four words. Known keys: bandala1876 and hernandez1876 are other pairs. Print: none known. Still to do: transcribe the four other Ortega telegrams of exp. 11631 into this folder.

## Credits

Found, transcribed, key recovered and confirmed, and read in part by Andrew Beling, with AI agents (Claude Opus 5.5 agents of 26-27 Dec 2026: the AHSEDENA search, the blind copy, this folder). The hunt of 23 Dec 2026 in this repository listed the Ortega telegrams of exp. 11631 and their clear copy first. No person has checked the images or the reading.
