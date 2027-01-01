# Juan de Eraso to Philip IV, Genoa, 18 January 1643 (catalogue 755, item EST,LEG,3598,44)

Status: read in part (Brice Dudout; Remaining gaps and Escalation written 5 Nov 2026 from these notes; recounted 5 Nov 2026 under the strict 95% rule: 119 of 137 words read = 86.9%, 115 certain + 4 probable; 16 restored from the sense no longer count as read, 98.5% with them; 2 unresolved).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Write-up prepared for:
https://bdudout.github.io/europe-chiffree/en/documents.html#genes-1643

## Document

Archivo General de Simancas, Estado, legajo 3598, no. 44 (EST,LEG,3598,44; PARES 3555178), image 1. The plain-text original (no. 42, ff. 151–152) is not online: the PARES record for no. 42 shows the images of no. 41 by mistake.
18 January 1643; signed duplicate (“Dupp.do”). Genoa → Madrid.
Sender: Juan de Eraso, Spanish ambassador at Genoa. Recipient: Philip IV.
PARES record and images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3555178. Images are not reproduced here.

January 1643: Tortona has just been retaken, the war with France weighs on the Milanese, and Madrid is pressing the Italian princes bound to Spain to send troops. The ambassador at Genoa, Juan de Eraso, has forwarded the King’s letter to Grand Duke Ferdinand II de’ Medici. The answer comes back: the Grand Duke refers the matter to his resident in Madrid. Eraso tells the King, in cipher, that this is a way of playing for time.

## Scope within entry 755

The 1638 letters are in targets/genes1638. Of the ten cipher items of 1643-1651, nine have their contemporary plain text
in the same bundle (3598,15/14 and 41/40; 3600,43/45, 166/165, 182/181, 199/200 (word-by-word descifrado); 3602,56/55;
3637,33/12 and 39/14): existing decipherments. **3598,44 is the only one whose plain text is not online**: its original
(3598,42, ff. 151-152) exists, but the PARES record for no. 42 carries the images of no. 41. That is the reading contributed here.
The 1645 letters use the Rome 1644-45 family of keys; 1647 and 1650-51 are other systems.

## System

the 1643 cipher of the Genoa embassy (a different table from that of 1638): syllabic series of five numbers (27 fa, 32 ta, 37 as, 42 na, 47 ja, 52 al, 57 da, 62 an), disguised bigrams (ax = la, at = sa, ha = ma, am = ya), trigrams (sal = ra, gan = ca, tes = ve, las = tra), single letters (ℓ = a, c = n, v = e) and code (270 = Vuestra Majestad, 223 = república, 180 = Francia).

## Key and validation

`key_K4b.tsv`. Learned on the pairs 3598,38/37 and 41/40 (cipher / plain original) by an EM alignment seeded with a partial
key, frozen (SHA-256) before each test. First held-out test 3598,15 vs 14: 0.816 of characters / 0.750 of words, below the
criterion fixed in advance (>= 0.85 / >= 0.75); reported. Main test, designated before either piece was seen:
3598,291 p. 1 (`validation/291_cipher.txt`, 22 lines, frozen before the plain original was opened) against 3598,290
(`validation/290_plain.txt`): **0.881 of characters, 0.834 of words**; 200 permuted-value control keys: 99th percentile
0.298 / 0.121. Criterion met.

## Reading

First published decipherment, to our knowledge (the contemporary plain text is not digitised; no edition found). Rule applied: Daniel Bourdeau’s, 95% of the words read from the sense. Cipher part: 137 words; certain 115 (83.9%), probable {x} 4 (2.9%), restored from the sense [x] 16 (11.7%), unresolved ‹…› 2 (1.5%); read from the sense: 135/137 = 98.5%.

Files: `transcription.txt`, `decryption.txt` (each line and its token values), `reading.md` (Spanish), `translation.md` (English).

## Notes

- The Grand Duke’s letter. The next item in the bundle (3598,43, PARES 3555166) is the “copy” announced here: Ferdinand II’s letter to Eraso in Italian, Florence, 1 January 1643. He refers to the good offices of his ambassador and recalls that he must provide for “la conservatione de’ miei stati”.
- [carta] (pis) and [Milán] (ble). These two groups were missing from the training key. They occur in the validation letter 3598,291, whose plain copy 3598,290 reads “por cartas del marqués de Velada” and “en el Estado de Milán”.
- {Duque} (130). “Gran” is spelled out (1 salc = g-ran); code 130 follows it and precedes “de Toscana” three times. The title imposes “Duque”, but the code is attested nowhere else, so we mark it as probable.
- [para que] (hec, three times). This code group introduces three subjunctive clauses: “… acudiese”, “… trate de esta materia”, “… llegue”. Only “para que” fits all three.
- [con que] (213), [órdenes] (tun), [España] (166), [respuesta] (224), [cuenta] (214). These are word codes with no other attestation, restored from the syntax and from the formulas of the correspondence: “dar cuenta a V. M.”, “aguardar respuesta”, “remitir el negocio a España”. For 166, “Madrid” or “la corte” would give the same sense.
- [gozará]. The key gives g-u-o-ca-ra letter by letter; this is the verb that “del beneficio del tiempo” calls for.
- ‹149› and ‹210›. Codes not attested elsewhere. 149 comes before “residente” (a title or rank of the resident). 210 stands between “llegue” and “antes este aviso” (perhaps “a manos de V. M.”). We leave them unresolved.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit/detail.py` re-applied `key_K4b.tsv` to `transcription.txt` and compared the letters with
`reading.md`: 13 of 98 compared words held a letter the key does not give and no bracket. The 14 lines were then
compared by hand, token by token. Causes:

- Key value shorter than the word printed (key file incomplete). 200 is `gen` in K4b and the reading prints "gente"
  twice (L04, L07) with no "te" token after it. The held-out pair in this folder settles it: in
  `validation/291_cipher.txt` 200 stands opposite "mucha gente en aquel sitio" and "de mucha mas gente de la que se"
  of `validation/290_plain.txt`. 258 is `tiempos` in K4b and the reading prints "del tiempo" (L11); in the same pair
  258 stands opposite "defender mas tiempo la placa" (it also stands once opposite "el enemigo", which is 158
  elsewhere in that letter: a doubt of that transcription, not followed).
- Unmarked emendations, 2 words. L06 `58 ha c 52 22` gives "de ma n al r"; the reading prints "de mandar" (52 = al read
  as 57 = da). L12 `38 33 lic` gives "es te gocio" (K4b: lic = gocio); the reading prints "este negocio". Nothing in
  this folder gives lic = negocio, so it is not added to a key. Neither word is bracketed in `reading.md`, and both are
  among the 115 words counted as certain.
- Normalisation, stated in `reading.md` ("Spelling normalised"): 270 = vuestramagestad is printed "V. M." (3 times);
  b/v follow modern spelling (key "es c ri vi" printed "escribí", "re se r ba n do se" printed "reservándose", "ba"
  printed "va"; for `tes` and `tas` the key itself lists both values).
- Clear text: the opening and the closing of `reading.md` (in italics) are in clear in the manuscript and not in
  `transcription.txt`.
- Tokenisation, in the audit and in `decryption.txt` alike: a code with no value in the key is cut into shorter
  tokens that have one, so `decryption.txt` prints "g fo" for 130, "y g ‹3›" for 213, "g ji" for 149, "g un" for 166,
  "r ‹4›" for 224, "y g ‹4›" for 214, "y g ‹0›" for 210, "g ‹0›" for 10 and letters for pis, ble, tun, against its
  own header ("‹x› = token without a value"). `decryption.txt` was not changed. All these groups are bracketed or
  marked in `reading.md`.

Changed: `key_K4c.tsv` added (K4b with 200 = gente, 258 = tiempo|tiempos, and pis = carta, ble = milan, 158 = enemigo,
169 = exercito, 231 = razon, 198 = general, each with the line of the 291/290 pair it comes from in its source column)
and listed in `profile.json` `outcome.key_file` after `key_K4b.tsv`. K4b is left as tested; K4c is not a tested key,
since it draws on the pair K4b was scored on. pis and ble were already attributed to that pair in the Notes above,
although `reading.md` brackets them as restored from the sense.

After, with K4c: 12 of 108 words depart. What is left is "V. M." for the code word, "mandar", and the b/v spellings;
"negocio" falls outside the stretches the script compares. Not checked: the transcription against the image, so
whether 52 in L06 is a misread 57 is not known.

Marked on 16 Nov 2026. `reading.md`: 2 places bracketed, no letter changed: "man[da]r" (L06) and "[ne]gocio" (L12).
The Conventions line now also says that 270 is printed "V. M.", that b and v follow modern spelling whatever the key
gives, and what the two new brackets are. Left unmarked: "gente" (twice) and "tiempo", which `key_K4c.tsv` gives.
The word count of the Reading section above (115 certain, 16 restored) counts as certain two words that are now
bracketed; it was not redone here. `v2_score.py` hole rate of the text without its heading and Conventions
line: 0.094 before, 0.105 after (whole file 0.093 and 0.092, the longer Conventions line adding words). `decryption.txt`
was not touched.

## Remaining gaps

- Codes 149 (before "residente") and 210 (between "llegue" and "antes este aviso") - blocker: open-codes; each occurs once, attested nowhere else
- The 16 words restored from the sense (con que 213, órdenes tun, España 166, respuesta 224, cuenta 214, ...) are checked by syntax only - blocker: needs-physical-access; the plain original 3598,42 (ff. 151-152) exists in the archive but the PARES record for no. 42 shows the images of no. 41, so only the archive can supply it

## Escalation

- [x] siblings: the bundle EST,LEG,3598 was opened; the next item 3598,43 is the Grand Duke's letter announced here, and nine of the ten cipher items of 1643-1651 have their contemporary plain text in the same bundle; 3598,44 is the only one without
- [x] clear-pages: the plain original 3598,42 is the clear copy; it is not online (PARES shows no. 41's images for it)
- [x] known-keys: the 1638 Genoa letters (targets/genes1638) use a different table, and the 1645 letters the Rome 1644-45 family; the 1643 table K4b was learned on pairs 3598,38/37 and 41/40
- [x] print: no edition of this letter was found (NOTES: first published decipherment, to our knowledge); which editions were searched is not recorded
- [x] key-rebuild: K4b learned by EM alignment of cipher/plain pairs, frozen by SHA-256, and tested on 3598,15/14 (below the criterion) and 3598,291/290 (met)
- [n/a] retry: no retry with an extended key is recorded in the NOTES; K4b was frozen before the tests and is not extended since, and the two unresolved codes occur once each

