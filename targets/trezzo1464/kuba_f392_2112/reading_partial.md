# Partial reading of BnF italien 1590, f. 392 (8 Sept 1464)

Status: **decoded, not read** (partial clauses and fragments only; `outcome.class` remains `"not read"`).

Source of this reading: the deterministic replay in `decryption.txt` (`key_cremona_1464.tsv` + `c392_v2.txt`), allowing only the polyphony already attested in `../key_full_v1.json` (`p`: t/r/p; `pz`: t/s; `q`: ed/e/an; `o~`: e/i/n; `h`: qu/non). **No word below was supplied or adjusted from Emilia Di Maio's regesto.**

Clear header (f. 392): `Signore.`
Clear footer (f. 392): `dat(um) ut in l(itte)ris. 8 Sept. / Idem servus Antonius`

## Line-by-line partial reading

| Line | Raw deterministic replay (`decryption.txt`) summary & key-supported Italian | Status |
|---|---|---|
| 392.01 | `... <Lo~> <fo> ... al d[uc]a de amal[fi]` (`4f` = `uc` tentative) | fragment |
| 392.02 | `... <Lo> ... [r]estit[u]... c[a]s[t]el[lo] s[an]ct[an]g[el]o ... <fo> -tamente per` | fragment |
| 392.03 | `-atamente ... <Lo> ... adicto <Lo> ... onestamente ...` | fragment |
| 392.04 | `... a restitucione ... in che se veda et inten[da] ... adictos` | partial clause |
| 392.05 | `[pet]itione del ... e che <r^a> ... veda qual[i] como [ha]nno effecto ...` (two scribal strikeouts in line) | partial clause |
| 392.06 | `[d]omande che la Maesta sua gli afare la Maesta sua [ha] g[r]a[n]de desiderio essere ... <4p>` | mostly clear |
| 392.07 | `...icata como la electione de questo <f>o [h]abia ad sat[isfare?] [blot] ... dare ad la S.V.` | mostly clear |
| 392.08 | `del che e in <4'> qu... tene ... alcuno che [an]cor[i] che la Maesta sua ...` | partial clause |
| 392.09 | `... contenti ... <pπ> <-δ^u> soferai` | fragment |
| 392.10 | `... <L^?> che nel [s/d]ecreto sono quelle` | partial clause |
| 392.11 | `che [i]o a la S.V. sono es t os at e cioe [p]oco vostri amici` (the sign `at` is certain, so not *esposte*; *io* and *poco* need a letter supplied or chosen; `p-` = `r` tentative in `vostri`) | partial clause |
| 392.12 | `... che per vost[r]... <-δ^u> ...` | fragment |
| 392.13 | `[op]inione de la Maesta sua per essere ... et quella cosa medes[ima]` (last glyph `δ` at right edge) | mostly clear |

## Honest tally

- **Deterministic replay coverage** (`decode.py`): see summary line at the bottom of `decryption.txt`.
- **Full sentences**: none. 3 mostly-clear clauses (`392.06`, `392.07`, `392.13`) and 5 partial clauses (`392.04`, `392.05`, `392.08`, `392.10`, `392.11`).
- **Remaining blocker**: the lumped base shapes (`p`, `q`, `o~`, `o-`, `pz`) in `c392.txt` and `c283.txt` plus ~12 rare/unseen signs (`Lo`, `Lo~`, `fo`, `-δ^o`, `-δ^u`, `q-^a`, `ct`, `r^a`, `f`, `4'`, `pπ`, `go`, `4p`, `o~^u`, `L^?`). Obtaining a high-resolution image of Cremona, Biblioteca Statale, ms. Albertoni 97, f. 101v (DECODE R9981) or re-transcribing ff. 283r-284r with finer shape splits would unblock a full reading.

## Comparison with Emilia Di Maio's published regesto (found after decoding)

After producing the independent decode above, we located an online regesto by **Emilia Di Maio**, *Dispacci Sforzeschi da Napoli, Regesti: Inventario 1590* (Università degli Studi di Napoli Federico II, `https://www.cdlstoria.unina.it/storia/dipartimentostoriaold/sforza/inventario1590.html`, marked *"Da pubblicare in Dispacci Sforzeschi, VI"*):

> **BNF, Italien, 1590, 392 p. s. in cifra**
> **ANTONIO DA TREZZO A F. SFORZA, [campo presso Vasto] 1464 settembre 8**
> *Contrordine segreto del re: Antonio Piccolomini, duca di Amalfi, deve assicurarsi della buona disposizione del nuovo pontefice (Paolo II), prima di cedergli Castel Sant'Angelo. L'elezione di un papa veneziano suscita qualche timore in Ferrante.*

Points of agreement (none backfilled into the reading above; written down after the summary was found, from restorations in brackets, so they support the subject of the letter, not single words):
- **Duke of Amalfi** (Antonio Piccolomini) — `392.01`: `al d[uc]a de amal[fi]`
- **Castel Sant'Angelo** — `392.02`: `c[a]s[t]el[lo] s[an]ct[an]g[el]o`
- **Restitution / handover** — `392.04`: `a restitucione`
- **Election of the new pope** (Paul II, Pietro Barbo, elected 30 Aug 1464) — `392.07`: `como la electione de questo ...`
- **King Ferrante's caution / opinion** — `392.06`, `392.08`, `392.13`: `la Maesta sua` (replacing Albertoni 97 f. 101v's 1460 gloss `la Ex.tia sua`).
