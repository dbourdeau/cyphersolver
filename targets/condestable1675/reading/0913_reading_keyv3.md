# 0913 with key v3: the Constable to Villahermosa, Madrid, 13 September 1673 (Mss/2408 f. 50r-v, images 54 right, 55 left)

Second draft reading by an AI agent (Claude Opus 5.5), 6 Dec 2026; no person has checked it. It replaces the reading with key v2 (`0913_reading.md`, kept as the record of 3 Dec) for counting. Input: the same blind transcriptions and settled text as on 3 Dec (`transcription/0913_cipher_settled.tsv`, pivot reader A; `transcription/raw/0913_cipher_RB.tsv`), decoded with key v3 unchanged (`verification/key_v3.tsv`; built from 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673; passed its frozen held-out test C3 on the postscript of 25 Oct 1673, 0.8671 against a best control of 0.2931) into `decryption/0913_keyv3.txt`; per-group table `0913_aligned_keyv3.tsv`. No translation of the time was seen: every word below rests on key v3. Applying the key unchanged is a decode, not a test.

| groups | in key v3 (settled) | not in key v3 | strict words | words with a departure | unread stretches |
|---|---|---|---|---|---|
| 282 | 272 (0.96) | 10 | see `scripts/count_reading.py` | | |

Conventions as in `0913_reading.md`: plain words = settled groups with key values unchanged, joined into words by the reader; «word»[...] = word with a departure (`disp`: readers differ, a = reader A, b = reader B, which was chosen; `emend`: a key value changed, with the reason; `supplied`: a value for a code not in the key, from context); `[?: ...]` = unread. The word "tres", written out, is a code word read as "Consejo" in the key (its value is "seio", the end of "Consejo", in the training alignment).

## Text

{clear, 54R l1-8: Con toda estimacion me dexa la carta de V.E. de 23 de Ag.to ... con sumo agradecimiento al favor que V.E. me haze.}

**54R l9** [?: opening sign, then so quei re a ue r] «buelto»[?] al «Haya»[?: a ya] el dipu-

**54R l10** tado [?: ue u ue r ni n g c] «Don»[supplied: d] Manuel de

**54R l11** «Lira»[emend: li pa; pa for ra] a la [?: 69 not in key] «tima»[?: "ultima"] «conclusion»[disp: chose b (id = si); a ld not in key] de-

**54R l12** l tratado de union y «rompimiento»[emend: ro ci pi mi en to; ci for m]

**54R l13** con [?: 87 not in key] y que «dentro»[disp: chose b (11 = t); a 14 = y] de [?: z] dias entrare-

**54R l14** mos en «una»[emend: ui na; ui for u] «guerra»[?: erra; 84 = erra in key v3] que conoce V.E. es «voluntaria»[?: bo olu n ta + un a]

**54R l15** y no de «necessidad»[disp: chose b (id = si); a ld not in key] «puedo»[emend: pu e o; disp 58/38, b do] decir

**54R l16** a V.E. que [?: que a · ec not in key · r] se vieron en el «Consejo»[supplied: co n se io]

**54R l17** unos «despachos»[emend: s pa oasu s; oasu an alignment artefact for code 63] tocantes a este pu-

**54R l18** nto [?: ui en] disparatados de todas ma-

**54R l19** neras por las respuestas que fuere-

**54R l20** n de aca «si»[disp: chose b (id = si); a ld not in key] el «Consejo»[supplied: tres] de Monterrey las co-

**54R l21** municare a V.E. [?: ue p ue ra ue e u] «an»[?] mal [?: ec not in key] «reci-»[supplied: ci; re lost to the code ec]

**54R l22** «vidos»[?: ui do s] «an sido»[disp: chose b (id = si); a ld not in key] y «quan»[?: q u a n] mal entendida-

**54R l23** s tiene el «Consejo»[supplied: seio] las ordenes que le «an»[?: a nz]

**55L l1** «ido»[?: hi do] pues se opone «tan»[?: nz] enteramente a

**55L l2** «todo»[emend: do; t lost] lo que «de alla»[?: de a s] se le «ha ordenado»[emend: a o r de na do] [?: #4bar not in key] {clear: Espero que V.E. me continuará lo demas ...}

## Sense (draft)
The Constable writes that the deputy (?) has gone back to The Hague (?), [...] Don Manuel de Lira, for the final conclusion of the treaty of union and rupture with [...], and that within [...] days "we shall enter a war which, as Your Excellency knows, is voluntary and not of necessity" (?); that dispatches touching this point, wholly ill-judged, were seen in the Council, through the answers that went from here; if Monterrey's Council passes them to Villahermosa, he will see how badly they were received and how badly the Council takes the orders given to it, since it is so wholly opposed to all that has been ordered from there. Firm words: Don Manuel de Lira, tratado de union, rompimiento, entraremos en una guerra, despachos, disparatados, respuestas, Consejo de Monterrey, ordenes, se opone enteramente.
