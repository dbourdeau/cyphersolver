# Reading — Höpken & Carlson (Constantinople), R0003635_00158 (early 1741, Cat. #2247)

Applying the unchanged frozen 373-entry key of `targets/hopken1740/key_1742.tsv` (work of D. Bourdeau and `lccompany`) to the 100% bare (unglossed) cipher spread `R0003635_00158` (224 four-digit groups across 15 lines: `158L` lines 1–10 and `158R` lines 1–5) maps **220/224 groups (98.2%)** mechanically into fluent 18th-century Swedish diplomatic prose, with 4 groups outside `key_1742.tsv` (`1056`, `1045`, `1513`, `1887`).

## Continuous Swedish reading (clear manuscript words in italics; unattested groups / editorial marks in brackets)

> *[under före-]* wändening att köpa sk[inn]waror *måtte* få gå til de ryska[e], sedan att befred[a] de ryska[e] ej måtte få hafwa någon com[..]nication med persianerne.
>
> I går har Ibrahim Effend[i] translaterat Grefwen [..]s memorial *samt satt* i ordning *alt hvad som vore dragne förut* discourerat på det att han måtte kunna gifwa al[..]sammans på en gång til Storviziren, *men* han hand ej blifwa färdig för än Storviziren blef af Sultan efterskickad.
>
> Det försäkras att Storviziren redan låtit säga ho[no]m att om han ej wile komma med all modestie *och* skicckelighet så gjorde han bättre att wända om tilbakars *hvar*äst han är kommen [..]rån.

## Line-by-line reading (parsed by `replay.py`)

- `158L_01`: wändening att köpa sk[inn]waror måtte få gå til
- `158L_02`: de ryskae sedan att befred de ryskae ej måtte få ha
- `158L_03`: fwa någon com[..]nication med persianerne
- `158L_04`: i går har ibrahim effend[i] translaterat
- `158L_05`: grefwen [..]s memorial samt satt i ordning alt hvad
- `158L_06`: som vore dragne förut discourerat på det att ha
- `158L_07`: n måtte kunna gifwa al[..]sammans på en
- `158L_08`: gång til storvizirenen men han hand ej blifwa fä
- `158L_09`: rdig för än storvizirenen blef af sultan efterskic
- `158L_10`: kad
- `158R_01`: det försäkras att storvizirenen redan låtit sä
- `158R_02`: ga ho[no]m att om han ej wile komma med
- `158R_03`: all modestie och skicckelighet så gior
- `158R_04`: de han bättre att wända om tilbakars
- `158R_05`: hvar äst han är kommen [..]rån

## Continuation from `R0003635_00157` and open groups

- **Continuation of `158L_01` (`wändening`)**: Inspection of the last line of the preceding page `R0003635_00157R` shows `1034 1251 1404 1373 1156` = `un-de-r-fo-re` (*under före-*), which joins directly onto `158L_01` `wändening` to form *under förewändening* ("under the pretext [of buying furs]").
- **`1056` (`158L_03`)**: `com[..]nication` — `1056 = "mu"` is already attested on glossed leaves in `targets/hopken1740/kvant_1741sep` (*communication*). Left open in the unchanged `key_1742.tsv` replay.
- **`1045` (`158L_05`)**: `Grefwen [..]s memorial` — contextually `U` / `Ulfeldt` (Austrian ambassador Count Corfiz Anton von Ulfeldt, named in clear text on `R0003635_00009R`).
- **`1513` (`158L_07`)**: `al[..]sammans` — contextually `t` (*alltsammans*).
- **`1887` (`158R_05`)**: `kommen [..]rån` — `1887 = "if"` is already attested on the image 50 gloss in `targets/hopken1740/addendum_image53` (*ifrån*). Left open in the unchanged `key_1742.tsv` replay.
