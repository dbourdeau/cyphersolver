# 0913 read with key v8: the Constable to Villahermosa, Madrid, 13 September 1673 (Mss/2408 f. 50r-v)

Recount of 22 Dec 2026, later (eighth round): judged again word by word against **key v9** (`verification/key_v9.tsv`, passed held-out C12: char 0.9071 against a best control of 0.2194) with `scripts/judge.py`, whichever way each word moved; departure marks whose words key v9 gives were removed, words it does not give were marked. Notes that cite key v8 are from the key v8 reading.

Recount of 22 Dec 2026 (eighth Villahermosa round, lead agent Claude Opus 5.5): this file is the 21 Dec key v7 reading, judged
again word by word against **key v8** (`verification/key_v8.tsv`, passed held-out C11: char 0.8688 against a best control of
0.2027) with `scripts/judge.py`: a word is plain only where the key v8 values of its groups spell it (spelling normalised as stated
in that script); every other word carries «...»[...] and counts as a hole, and departure marks whose words key v8 now gives were
removed. A few unread places that key v8 now reads were re-read by hand (listed in NOTES.md). Notes citing key v7 are from the
21 Dec reading and give the key v8 value beside it where the two differ.

Re-judged with key v7 (21 Dec 2026, sixth Villahermosa round, lead agent Claude Opus 5.5; PROTOCOL_C9.md). Key v7 passed held-out C9 (char 0.8910, best control 0.2245). Only the groups whose value differs between key v5 and key v7 were re-judged (that decode is removed; key v9's is `decryption/0913_keyv9.txt`): 69 = ul gives "ultima" (was unread); 63 = cho gives "despachos" (was a departure); 87 = hola gives "Holanda" by sense (still a departure); 28 = ui makes "una" a departure (it was plain with key v5). Net +1 word; the key v7 count replaces the key v5 count (it is not lower). Everything else is the key v5 reading below, including the third blind calls applied on 21 Dec 2026.

The key v5 reading follows:


Re-judged with key v5 (21 Dec 2026, third Villahermosa round, lead agent Claude Opus 5.5; PROTOCOL_C7.md). Key v5 (`verification/key_v5.tsv`) passed held-out C7 (char 0.8180, best control 0.2018). Only the groups whose value differs between key v3 and key v5 were re-judged (`decryption/0913_keyv5.txt`); every other word is the key v3 reading unchanged. Gains: Haya (a ya -> ha ya), rompimiento (ci -> m), una (ui -> u), han (nz -> n), ha ordenado (a -> ha). Losses: ax = lo in key v5 (la in v3) makes four "la/las" departures; code 24 null in key v5 makes "unos" a departure. Not changed: «tan» (55L l1), which key v5 would fold into "oponen" (the word total is not changed by a re-judgement).

Second draft reading by an AI agent (Claude Opus 5.5), 6 Dec 2026; no person has checked it. It replaces the reading with key v2 (`0913_reading.md`, kept as the record of 3 Dec) for counting. Input: the same blind transcriptions and settled text as on 3 Dec (`transcription/0913_cipher_settled.tsv`, pivot reader A; `transcription/raw/0913_cipher_RB.tsv`), decoded with key v3 unchanged (`verification/key_v3.tsv`; built from 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673; passed its frozen held-out test C3 on the postscript of 25 Oct 1673, 0.8671 against a best control of 0.2931) into `decryption/0913_keyv3.txt`; per-group table `0913_aligned_keyv3.tsv`. No translation of the time was seen: every word below rests on key v3. Applying the key unchanged is a decode, not a test.

| groups | in key v3 (settled) | not in key v3 | strict words | words with a departure | unread stretches |
|---|---|---|---|---|---|
| 282 | 272 (0.96) | 10 | see `scripts/count_reading.py` | | |

Conventions as in `0913_reading.md`: plain words = settled groups with key values unchanged, joined into words by the reader; «word»[...] = word with a departure (`disp`: readers differ, a = reader A, b = reader B, which was chosen; `emend`: a key value changed, with the reason; `supplied`: a value for a code not in the key, from context); `[?: ...]` = unread. The word "tres", written out, is a code word read as "Consejo" in the key (its value is "seio", the end of "Consejo", in the training alignment).

## Text

{clear, 54R l1-8: Con toda estimacion me dexa la carta de V.E. de 23 de Ag.to ... con sumo agradecimiento al favor que V.E. me haze.}


Note of 21 Dec 2026 (sixth Villahermosa round, lead agent Claude Opus 5.5): reader disputes re-settled by a fresh third blind call (reader T, a helper AI agent, fifth round; rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when it equals one of the two readings). Where it settled a place to the reading a word was built from, and the dispute was the word's only departure, the word is now plain (`reading/third_calls_2026-12-21.tsv`).

**54R l9** [?: opening sign, then so quei re a ue r] buelto al Haya el dipu-

**54R l10** tado [?: ue u ue r ni n g c] «Don»[supplied: d] Manuel de

**54R l11** «Lira»[emend: li pa; pa for ra] a «la»[emend: ax = lo in key v5] ultima conclusion de-

**54R l12** l tratado de union y rompimiento

**54R l13** con «Holanda»[emend: 87 = hola in key v8 (holandeses in training); Holanda by sense] y que dentro de [?: z] dias entrare-

**54R l14** mos en una guerra que conoce V.E. es «voluntaria»[?: bo olu n ta + un a]

**54R l15** y no de «necessidad»[emend: no group of this line gives it in key v8; necessidad by sense] «puedo»[emend: pu e o; disp 58/38, b do] decir

**54R l16** a V.E. que [?: que a · ec not in key · r] se vieron en el Consejo

**54R l17** «unos»[supplied: u; code 24 null in key v5] despachos tocantes a este pu-

**54R l18** nto [?: ui en] disparatados de todas ma-

**54R l19** neras por «las»[emend: ax = lo in key v5] respuestas que fuere-

**54R l20** n de aca si el «Consejo»[supplied: tres] de «Monterrey»[emend: no group of this line gives it in key v8; Monterrey by sense] «las»[emend: ax = lo in key v5] co-

**54R l21** municare a V.E. [?: ue p ue ra ue e u] an mal [?: ec not in key] «reci-»[supplied: ci; re lost to the code ec]

**54R l22** vidos «an»[emend: 55 = ha 5 = n in key v8; an by sense] sido y quan mal entendida-

**54R l23** s tiene el «Consejo»[supplied: seio] «las»[emend: ax = lo in key v5] ordenes que le han

**55L l1** «ido»[?: hi do] pues se opone «tan»[?: nz] enteramente a

**55L l2** «todo»[emend: do; t lost] «lo»[emend: 38 = do ar = la in key v8; lo by sense] que «de alla»[?: de a s] se le ha ordenado [?: #4bar not in key] {clear: Espero que V.E. me continuará lo demas ...}

## Sense (draft)
The Constable writes that the deputy (?) has gone back to The Hague (?), [...] Don Manuel de Lira, for the final conclusion of the treaty of union and rupture with [...], and that within [...] days "we shall enter a war which, as Your Excellency knows, is voluntary and not of necessity" (?); that dispatches touching this point, wholly ill-judged, were seen in the Council, through the answers that went from here; if Monterrey's Council passes them to Villahermosa, he will see how badly they were received and how badly the Council takes the orders given to it, since it is so wholly opposed to all that has been ordered from there. Firm words: Don Manuel de Lira, tratado de union, rompimiento, entraremos en una guerra, despachos, disparatados, respuestas, Consejo de Monterrey, ordenes, se opone enteramente.
