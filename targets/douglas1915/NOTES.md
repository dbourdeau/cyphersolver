# douglas1915: Charles A. Douglas (Veracruz) to "Salguod" / Douglas, Ruffin & Obear (Washington, D.C.), two cipher telegrams of 21 July 1915

Status: **read** (36 of 36 cipher words exact literal = **100.0%**, 257 of 257 cipher letters, 0 holes, 0 transcription doubts).

- **Documents:** CEHM-Carso, Fondo XXI (*Manuscritos del Primer Jefe del Ejército Constitucionalista*), `XXI.152.17415.1-4` (Archivo No. 25,361, "39 of 550", 9 cipher words) and `XXI.152.17415.3-4` (Archivo No. 25,367, "40 of 550", 27 cipher words), both dated Veracruz, 21 July [1915] and initialed *"Pase Ugarte"* (Gerzayn Ugarte, Venustiano Carranza's private secretary). Neither sheet carries a contemporary decipherment (reverses `.0002` are blank). Companion clear telegrams in the same four-sheet dossier (`XXI.152.17415.2-4` to Eliseo Arredondo and `XXI.152.17415.4-4` to US Secretary of State Robert Lansing) corroborate the events without translating the enciphered wires.
- **Prior work & credit:** First read by Daniel Bourdeau's search lane (`research/hunt_2026-12-21/cehm/held.json`, `first_break: false`), which identified the English simple substitution (`a=s, b=t, e=v, r=r, u=c ...`) and left it for target packaging. Web and repository searches found no published reading or prior target folder. This package supplies the verified high-resolution transcription, non-circular ciphertext-only solver (`derive_key.py`), complete reciprocal key table (`key.tsv`), mechanical decoder and replay (`decode.py`, `replay.py`), permutation controls (`control.py`), `docs/_validate.py` pass, and full reading.

| Document | Shelfmark | Date | Cipher words | Exact | Holes | Image-only | State |
|---|---|---|---:|---:|---:|---:|---|
| [17415-1-4](reading.md#17415-1-4) | CEHM-Carso `XXI.152.17415.1-4` | 21 July 1915 | 9 | 9 (100.0%) | 0 | 9/9 | read |
| [17415-3-4](reading.md#17415-3-4) | CEHM-Carso `XXI.152.17415.3-4` | 21 July 1915 | 27 | 27 (100.0%) | 0 | 27/27 | read |
| **Total** | | | **36** | **36 (100.0%)** | **0** | **36/36** | **read** |

## How the cipher works

Monoalphabetic simple substitution in English preserving word division. All 24 attested letters (`q` and `x` do not occur) form a strict **reciprocal involution** (`E(E(x)) = x`) composed of nine swapped pairs and six fixed letters:

- **Swapped pairs:** `a<->s`, `b<->t`, `c<->u`, `e<->v`, `f<->w`, `h<->l`, `i<->m`, `n<->z`, `o<->y`
- **Fixed letters:** `d=d`, `g=g`, `j=j`, `k=k`, `p=p`, `r=r`

Worked line (`17415-1-4`, first three cipher words):
- `p s o i v z b` -> `p-a-y-m-e-n-t` (**payment**)
- `t s z k` -> `b-a-n-k` (**bank**)
- `u y z b r s u b` -> `c-o-n-t-r-a-c-t` (**contract**)

## What was happening

Judge **Charles A. Douglas** (senior partner of the Washington law firm **Douglas, Ruffin & Obear**, telegraphic code address **"Salguod"** = *Douglas* spelled backwards) served as chief American legal counsel and diplomatic intermediary for Venustiano Carranza's Constitutionalist government in Washington. In mid-July 1915 Douglas traveled to Mexico City and Veracruz to coordinate Carranza's response to President Woodrow Wilson and Secretary of State **Robert Lansing** as Washington weighed formal recognition of the Constitutionalist faction (FRUS 1915, Mexico).

On 21 July 1915 Douglas submitted four outgoing cables in Veracruz cleared by Gerzayn Ugarte:
1. `XXI.152.17415.1-4` (enciphered, to `"Salguod"`): instructs his Washington office to prepare for a **payment** due 29 July on a **bank contract**, adding that he has arranged with *"our people here"* for the **amount** needed to meet the 25 August payment.
2. `XXI.152.17415.2-4` (clear, to Mexican confidential agent Eliseo Arredondo): reports his 17 July Mexico City meeting with General Pablo González on corn and flour relief depots for the capital's poor.
3. `XXI.152.17415.3-4` (enciphered, to `Douglas, Ruffin & Obear`): reports receiving a 15 July telegram from **Lansing** outlining what Washington expects of **Carranza** (**protection of foreigners**, **Yucatán impartiality**, and **relief of the poor**), promising that the State Department **will appreciate compliance** and **will give just consideration**; instructs his firm to **show** the Arredondo food-relief cable to **Lansing** and release it to the **press**, concluding that **conditions** are **daily improving** and they must **concentrate** all **efforts** for immediate **recognition**.
4. `XXI.152.17415.4-4` (clear, to Hon. Robert Lansing): acknowledges the 15 July telegram and announces his departure Thursday night aboard the *Morro Castle* to reach Washington on 30 July.

## Key recovery and statistical controls

- **Non-circular recovery (`derive_key.py`):** Running English 4-gram simulated annealing (`en-modern`, 40 restarts x 4,500 steps, zero cribs) on the 36 bare cipher words of `transcription.txt` recovers all 24 attested letter mappings identically (`score = -446.0850`, `involution = True`), matching `key.tsv` 24/24.
- **Permutation null (`control.py`):** Real key scores `-1.5277` log-prob/char against 5,000 random permutations of the 24 plaintext values (mean `-9.0051`, sd `0.4949`, max `-7.2271`), **z = 15.11**, `0/5000` exceedances (`p <= 0.00020`).
- **Repository validation (`docs/_validate.py`):** `257` read tokens (`0` unread), `24` types (`10.71` tokens/type), `en-modern` order 4: reading **`-1.964`** per letter; 200 random keys mean `-7.598` (sd `0.605`, max `-5.954`, **z = 9.3**, `p = 0.005`); 6 shuffled refits mean `-4.346` (sd `0.091`, max `-4.218`, **z = 26.2**); annealer power `-3.838`. Verdict: **`pass`**.

## Transcription doubts

No doubt is left open. Every cipher letter was checked on high-resolution crops of the CEHM-Carso viewer scans (`1983x873` px and `2010x2252` px). Three minor typing features on `XXI.152.17415.3-4` were checked at zoom:
- `R12` `ycbhmzva` - read: `outlines`; checked: enlarged image, decode; `z` is overtyped over a prior keystroke.
- `R20` `spprvumsbv` - read: `appreciate`; checked: enlarged image, decode; a detached blue speck sits beneath the fifth letter `v`; comparison with the final `v` and the `y` of `uyzamdvrsbmyz` directly below confirms `v` (`appreciate`).
- `R34` `uyzuvzbrsbv` and `R36` `rvuygzmbmyz` - read: `concentrate`, `recognition`; checked: enlarged image, decode; slight double strikes on `z` and `m` resolve cleanly to `z` (`concentrate`) and `m` (`recognition`).

## Remaining gaps

- Unattested letters `q` and `x` — blocker: `too-short`; neither letter appears in the 36 enciphered words of these two telegrams.

## Escalation

- [x] siblings — all four sheets of `XXI.152.17415` checked (`.1-4` and `.3-4` enciphered; `.2-4` and `.4-4` clear companion cables).
- [x] clear-pages — reverses (`.0002`) checked; no contemporary decipherment exists on any sheet.
- [x] known-keys — distinct English reciprocal alphabet not present in existing `targets/`.
- [x] print — web searches for Douglas, "Salguod", Lansing, and July 1915 found no published decipherment; repository search found no existing target.
- [x] key-rebuild — all 24 occurring cipher letters recovered automatically by `derive_key.py`.
- [x] retry — high-resolution crops checked for every overstrike (`R12`, `R20`, `R34`, `R36`).

## Sources and rights

Public viewer scans from Centro de Estudios de Historia de México Carso (CEHM-Carso), no login required (`visor.cehm.org.mx`, footer states "Todos los derechos reservados"). Scans are linked in `sources.tsv` and not committed.

## Reproduce

```sh
python3 targets/douglas1915/derive_key.py --check
python3 targets/douglas1915/decode.py --check
python3 targets/douglas1915/control.py
python3 docs/_replay.py douglas1915 --check
```

## Credit

First read in `research/hunt_2026-12-21/cehm/held.json` (Daniel Bourdeau). Verified transcription, non-circular recovery script, controls, reading, and packaging by Andrew Beling (ajbeling), with AI agents. No person has checked the transcription against the scans.
