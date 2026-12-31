# Five code words of the Genoa 1577 table: `pam`, `som`, `fom`, `Tam`, `ril` (31 December 2026)

An addendum to issue [#5632](https://github.com/dbourdeau/cyphersolver/issues/5632) and pull request #5613. The proposals and the alphabetical order of the code words are by coforfe (#5492, #5498, #5632). `donjuan/key_frozen.json` and all other hashed files stay as they are: no key, count or status changes.

## Result

| Sign | Frozen table | Proposed | Readers with a blank (usable: for / against / split) | Verdict of the rule |
|---|---|---|---|---|
| `pam`, `pam+` | nuestro, nuestra | mucho, mucha | 10: 8 / 0 / 2 | SUPPORTED, one open counter-example |
| `som`, `som+` | luego | ninguno, ninguna | 4: 4 / 0 / 0 | SUPPORTED; three other words in clear text, see below |
| `fom` | none | luego | 8: 7 / 0 / 1 | SUPPORTED; the clear-text places are reported, not in our files |
| `ril` | none | gente | 6: 6 / 0 / 0 | SUPPORTED |
| `Tam`, `Tam+` | none | nuestro, nuestra | 2: 2 / 0 / 0 | OPEN: two places, the rule asks for three |

Of the eight places *for* `pam`, four have the ending -a: `pam+` = mucha stands on 1414,101 (line 2.26), 1414,67 (twice) and 1416,219 (image 5).

## Update, 31 December 2026 (coforfe, #5632, after this test)

coforfe opened the images again, knowing the proposed values (so not a blind check):

- 1410,134 image 2 line 5: the sign is `pam+`, and the decipherment 1410,136 has *mucha*, not *mitad*. The counter-example below goes away.
- 1410,134 image 3: the sign is `som+`, with the cross, opposite *ninguna*.
- 1410,77 image 3 lines 2 and 18: `zom`, *para*, both times, not `som`.
- 1410,134 image 1 line 1: `Jom`, *merced*, not `som`. The second `Jom` was not looked at.
- `xil` and `ril` in 1410,77 are two different signs. Why both stand for *gente* is still open.

The table above and the hashed files keep the result as it was before this update.

## Where the frozen values came from

- `pam`: our table of 28 October 2026 had mucha, from 1416,17 against its decipherment 1416,16 ("mucha quantidad"); our copy of those cipher lines was not kept. On 14 November we changed it to nuestro, from 1410,77 against 1410,111.
- Our own copy of 1410,77 shows that this cannot hold for one sign. On line 10 it writes `pam+` twice, and the decipherment has *muchas* villas for the first and *nuestra* suerte for the second. So the copy merges two signs, or the sign has two values. coforfe, on the image, reads `Pam+` and `Tam+`.
- `som` = luego comes from one place, 1410,77 line 23. coforfe reads `fom` there.
- `som` = ninguna was already in our table of 1410,134 against 1410,136 on 28 October 2026 ("pesadumbre ninguna"), and was not compared with the other table. On 24 December the reader of 1416,218 page 1 also wrote *ninguno* for `som`, against the code list.

## What speaks against, and what is not settled

- **`pam` opposite "mitad".** 1410,134 image 2 line 5, against 1410,136: "haziendas la *mitad* que han robado a V.Md." This fits neither mucho nor nuestro. *Mitad* would also stand in the right alphabetical place (mismo, mitad, mucho). A misread sign, a second value or a slip of the clerk are all possible. The image has to be looked at.
- **`som` opposite "para"**, twice in 1410,77 image 3 (lines 2 and 18). Probably `zom`, *para* in the published table. Nobody has checked it on the image.
- **`Tam`**: the decipherment has nuestro or nuestra at four places of 1410,77 where our copy has `pam`. That the sign there is a T is coforfe's reading of the image; we have not seen it again.
- **`xil`** stands opposite *gente* three times in 1410,77 image 3, and `ril` once in image 1. One sign or two: open.
- **`targets/farnese1580`** (Cp.30, the same cipher) has `ril` = infantería and `som` = merced, both from the sentence. At its three `ril` places both words fit, and our readers did not settle them (one *gente*, one *cannot tell* at two places, both *cannot tell* at the third). For *merced*, 1410,134 has `Jom` twice opposite 1410,136, so `som` there may be `Jom`; not checked.

## Files

- `PROTOCOL.md`, hashed with the inputs in `PROTOCOL-HASH.txt` before the readers answered.
- `clear_places.tsv`: the places with a decipherment of the time, the contrary ones included.
- `items.tsv`, `blind_items.md`, `order.tsv`: the 48 places without one, and the shuffled blanks.
- `answers_A.tsv`, `answers_B.tsv`, `RESULT.txt`: the two readers and the only count. `python3 blank.py score answers_A.tsv answers_B.tsv` prints it again.
- `values.tsv`: the values with their verdicts. No program loads it.

## Limits

The author of the protocol had seen the places before writing it. The contexts are Claude models' copies, and many come from readings that already used the proposed words. The two readers are the same model. They say which word the sentence asks for, not which letter is on the paper. No image was opened for this work and no person has checked it. 1410,77, 1410,134 and 1413,9 are quoted from working copies that are not in the repository.
