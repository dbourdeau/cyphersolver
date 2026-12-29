# Reading the five intercepted messages

[Raw decryption](raw.txt) · [Proposed letter sequence](proposed.txt) · [Every proposed change](edits.csv) · [Key and notes](NOTES.md)

The German below is an **editorial reading** of the eight slices from Frode Weierud, *German Police Doppelkastenschlüssel Messages* (CryptoCellar, 2020, pp. 10–13; NARA RG 457 HCC Boxes 1386 and 202, G.P.D. 665 items 1–5). Spacing, punctuation, modern umlauts, and conventional abbreviations have been added. `Q` is read as *ch* where appropriate, `I` as *J* where appropriate, and `X` mostly as a separator. Final padding is omitted in the prose. The English text summarizes each message. Square brackets flag uncertain readings.

## D33 · Berlin · G.P.D. 665/2 (Weierud 2020, p. 10)

> SS-Hptschaf. Streit, Landau. Probedrucke der Karten, Fotokopie fertig.
> VoMi Berlin.

A short message to Streit in Landau appears to announce readiness of map or card proofs and a photocopy. The word *Karten* has both meanings. The last words `VOMIXBERLIN` are intact. The rank abbreviation and Landau depend on one proposed pair correction.

## D34 · DSO to SQF · G.P.D. 665/3 (Weierud 2020, p. 11)

> HSSuPF [T] Mi. Eins. Sonder-Kdo. Dirlewanger am 25.2.42 in Marsch
> gesetzt. Wird HSSuPF Mi mit Überschreiten der Grenze taktisch u.
> versorgungsmäßig unterstellt.
>
> Zwo. Über Verwendung bitte ich in täglicher Lagemeldung zu berichten.
> Chef d. Stab, gez. Knoblauch.

The detachment was sent on its way on 25 February 1942. The message says that on crossing the border it comes under the *HSSuPF Mitte* for tactical command and supply. Knoblauch requests a daily report on its employment.

The name `DIRLEWANGER`, the entire passage from `MITUEBERSQREITEN` to `UNTERSTELLT`, and the signature `KNOBLAUCH` all appear directly in the raw text. In part `a`, pair 39 reads `AR` from `KF`. Restoring *gesetzt* and *Mi* there would require `SM` from `RE`, a change to both received letters. The `T` in the first address remains unexplained.

A [historical account (p. 11, note 71)](https://www.fv-zentrale-stelle.de/files/opensauce/PDFs/Vortrag_Oskar_Dirlewanger.pdf#page=11) describes the instruction from Knoblauch, the departure date, and the border condition. This served as a historical input to the search for likely phrases; the shorter German text here follows the decrypted signal itself.

## E72 · Brest to Proskurov · G.P.D. 665/4 (Weierud 2020, p. 12)

> Weitergabe durch Fernspruch an Gebietskomm. Kamenez-Podolsk.
> SSuPF teilt mit, dass von dort Mitgabe von je zwo Schutzmännern
> für Arbeitertransporte bis nach Nikolajew beabsichtigt ist. Transporte
> sind von Gebietskomm. zu Gebietskomm. weiterzuleiten. Begleitung
> durch eigene Schutzmänner nur bis nächsten Gebietskomm. Rechtzeitig
> Gen. Komm. Brest benachrichtigen.

The recipient is to relay the message by telephone. Plans to send two policemen with the worker transports all the way to Nikolajew are discussed. The instruction calls for a handover from one district authority to the next, with each escort accompanying the transport only to the next district. Brest is to be notified in good time. The raw `IIE` before `ZWO` is read as *je*: the same sheet writes *Nikolajew* with `II` for *j*. The abbreviated office titles remain abbreviated.

**The two missing ciphertext characters can be inferred from context.** With zero-based offsets, `E72b` has `T.` at 32 and `.M` at 34. The interrupted passages suggest `GEBIETSKOMM`, `WEITERZULEITEN`, and `BEGLEITUNG`. Plaintext pairs `MW` and `EL` at (16, 33) and (34, 51) encrypt to `TX` and `IM`. Both surviving ciphertext letters agree. The missing letters would be `X` and `I`. The original gaps remain unmarked (`?`) in the raw files.

## D67 · Brest to Proskurov · G.P.D. 665/5 (Weierud 2020, p. 13)

> Begleitung. An Gebietskomm. Bar. Der Arbeitertransporte nach Nikolajew
> durch eigene Schutzmänner nur von Gebietskomm. zu Gebietskomm. u. bis
> zur Grenze des Generalbez. gestattet. Sofort Verbindung mit Gen. Komm.
> Shitomir u. benachbarten Gebietskomm. wegen Übernahme der Transporte und
> Beistellung von Schutzmännern aufnehmen. Gen. Komm. Brest. Weitergabe
> durch Fernspruch.

The address to Bar interrupts the opening sentence. The message restricts escorting the transports to the next district and to the general district boundary. It requests immediate contact with Shitomir and neighboring authorities about taking over the transports and providing escorts.

The surviving **`VERBI` / `NDUNG` boundary** is clearest with the recorded alternative in `D67a`. Group 33 is typed `ALAPM`. The scan also gives `ALT 5/2 ALXPM`. Substituting `XP` for `AP` changes the second plaintext letter of that pair from `U` to `E`, turning literal `VURBI` + `NDUNG` into `VERBINDUNG`. Both versions are documented. The transmitted finish `FERNSPRUQM` has an apparent final padding `M`.

## C43 · Rovno to Kiev · G.P.D. 665/1 (Weierud 2020, p. 10)

> [ZUGWMSBERGORRW] meldet [HSSuPF FRLHV]. Pkw Tatra erst 6.3. fertig
> zur Übernahme. Fahre mit Hptm. Mundhenke 7.3. von Brünn über Lublin.

The sender appears to report that a Tatra car will be ready for collection only on 6 March, with travel on 7 March from Brünn via Lublin with Captain Mundhenke. The opening identification is unclear. The rank and surname `HPTMXMUNDHENKE` are present without correction. A surname and rank match appears in an [Oberdonau police directory](https://www.findbuch.at/files/content/adressbuecher/1939_dr_od_ak/11__Oberdonau_Sicherheits-%2C_Justiz-_und_Finanzwesen.pdf#page=1); that alone cannot identify the traveler.

The reading *Pkw Tatra* repairs two received characters. A single substitution `CS → YS` accounts for both the `K` of *Pkw* and the `S` of `SEQS` (*sechs*). Another, `HG → VG`, supplies both the `R` in *Tatra* and a separator after `DREI`. The suggested second `S` of `HSSuPF` would change both ciphertext letters of a pair and is less secure. The printed date is **28/2/43**. The common cipher key is compelling evidence of a link with the other four messages, though the intercept alone does not settle the printed date. There is no plaintext here for the missing second transmission.

## How to audit the readings

The [proposed sequence](proposed.txt) preserves the length and two-line positions of every slice. Of the 552 complete intercepted pairs, 517 are unchanged in this proposal. For 33 pairs the reading would change one ciphertext character, including the recorded `D67a` alternative. Two would change both characters. Two additional pairs fill the `E72b` gaps. A plausible expression does not establish where a mistake occurred in the original transmission, copying, or transcription.

The [change list](edits.csv) keeps the proposed plaintext, received ciphertext, and hypothetical re-encryption side by side. Run `python3 compare_readings.py` from this folder to check those fields. All offsets and pair indices are zero-based. The English and German prose does not participate in the key verification.
