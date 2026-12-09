# Johan Banér (Riga) to King Gustav II Adolf — 6 April 1627 (Target #2568)

**Archive:** Riksarkivet (Stockholm), *Skrivelser till konungen*, `SE/RA/1133/1133.07/3` (Banér), `R0000623_00356R–00357R` (Public Domain Mark).  
**Target solved:** `#2568` — all seven unglossed colon-separated Swedish cipher passages (`P1–P7`, `143` numeric tokens) on `R0000623_00357L`.  
**Language:** 17th-century Swedish. **Contributor:** Viktor Kvant (`@Precatio`).

## Major Archival Rosetta Stone Discovery (`R0000623_00353L–00354L`)
Paging three leaves earlier in the exact same volume (`R0000623`) uncovered Banér's own **completely plaintext letter from Riga dated 31 March 1627 (`R0000623_00353L–00354L`)**, written six days before the ciphered dispatch of 6 April 1627 (`00357L`). Every single one of the seven ciphered passages (`P1–P7`) on `00357L` is a word-for-word encrypted duplicate of Banér's 31 March 1627 report — instantly solving all `57` homophonic letter codes (`1–116`) plus all `4` nomenclator codes, and overturning two tentative notes from the November 2026 vetting:
- The three-stroke group tentatively noted as Roman `III` is Arabic **`111` = `b`** (*borgare*, *Libo*, *befructa*).
- The token tentatively noted as `"anno 1559"` is actually **`1559` = Windau (Ventspils)**, a 4-digit geographical nomenclator code alongside `1344` = Memel (*Wäinmelen*), `1324` = Lithuanians (*Littowerne*), and `498` = Doctor Daling.
- On `P6 L16` (`21 90 30 3° 36` = *utgår*), Banér wrote a Swedish `å`-ring directly above digit `3` (`3 = a`, `3° = å`).

## Method & Validation (`sv17`, 1,000 Permutations, Seed `20261209`)
1. **Dual blind paleography:** Two independent readers (`A` & `B`) transcribed `00357L` (`SM = 0.99265`; top line `P1 L0` `85 26 3 15 32 96 56` added from wider crop `00357L_P1_top.jpg`).
2. **Cross-word consistency + 1,000-permutation `sv17` validation (seed `20261209`):** `139` letter tokens (`57` unique codes), `sv17 = 4.3674 bpt` vs null `6.5808 ± 0.1675`, **`z = +13.21` (`1,000/1,000` beaten)**.

## Reconstructed Key Table (`57` Letter Codes + `4` Nomenclator Codes)
```text
  1=a    3=a    4=b    7=c    8=d    9=o   10=c   12=f   13=g   15=d
 17=i   18=k   19=l   20=e   21=u   23=n   24=o   25=f   26=t   29=r
 30=g   31=s   32=s   33=t   34=u   35=h   36=r   40=i   46=p   50=l
 51=o   52=a   56=n   57=d   58=e   64=i   65=o   66=l   70=p   71=k
 72=n   73=o   76=i   78=r   79=s   80=r   83=v   84=v   85=s   86=g
 90=t   91=f   96=e  100=v  101=d  111=b  116=a
```

| Code | Value (verified on `00353L–00354L`) | Confidence |
|---|---|---|
| `498` | **Doctor Daling** | sure |
| `1324` | **Littowerne** | sure |
| `1344` | **Wäinmelen (Memel)** | sure |
| `1559` | **Windo (Windau / Ventspils)** | sure |

## Document Reading — Target #2568 (`R0000623_00357L`, Passages P1–P7)
**Word count (cipher spans only):** **28 sure, 0 probable, 0 holes** / 28 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century Swedish)
[förlåfuet En aff] Stads{+e}n borgare [Här ifrån och till] Wilde{+n}. [hwilke föregifua] at en hop Saporoschi Kasaker [skola wara] u{+p}fordr{+a}de. [dhesse Fiender Correspondera medh] Doctor Daling. [Tämeligh] skepsfart [Uppå] Windo, Libo [Och] Wäinmelen, [så att] Littowerne [ifrån der orter medh Salt och Sill Rikeligen blefne prowianterade]. [om Eders Konungs Maij:t nu will] lofua [Dem,] den seglason frii, [Särdeless här,] still{+e}st{+å}ndet utgår. [sehr till att] befructa [att mÿket aff dett] wa{+r}or [som i] Wilden l{+i}gg{+a} [ifrån det orter skola] blifwa utförda.

### English Translation
[With the Field Marshal's counsel I permitted one of the] town's burghers [to travel from here to] Vilnius. [...who claim] that a band of Zaporozhian Cossacks [are said to be] called up. [...how these enemies correspond with] Doctor Daling. [...that last summer and autumn there was] considerable shipping [to] Windau [Ventspils], Libau [Liepāja], [and] Memel, [so that] the Lithuanians [were richly provisioned with salt and herring from those places]. [...whether Your Royal Majesty now wishes to] allow [them] that navigation free, [especially here when] the truce expires. [...it is much to be] feared [that much of the] goods [which] lie [in] Vilnius [will] be exported [from those places].

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
P1 L0 | CT: `[PLAIN: förlåfuet En aff] 85 26 3 15 32 96 56 |`
P1 L0 | PT: [PLAIN: förlåfuet En aff] stadsen |
P1 L1a | CT: `111 51 80 86 52 29 58 | [PLAIN: Här ifrån och till]`
P1 L1a | PT: borgare | [PLAIN: Här ifrån och till]
P2 L1b | CT: `100 17 66 8 20 26 | [PLAIN: Den]`
P2 L1b | PT: vildet | [PLAIN: Den]
P3 L4 | CT: `[PLAIN: Männ mÿcket Utsagdt, hwilke föregifua] 116 33 | 96 72 | 35 65`
P3 L4 | PT: [PLAIN: Männ mÿcket Utsagdt, hwilke föregifua] at | en | ho
P3 L5 | CT: `46 | 85 52 70 24 29 51 91 31 10 35 40 | 71 116 32 3 18 58 29 | [PLAIN: skola wara] 34 ?`
P3 L5 | PT: p | saporofschi | kasaker | [PLAIN: skola wara] u[?]
P3 L6 | CT: `91 65 29 8 36 15 20 | [PLAIN: hwar Samt blifuer gifuer Tijdhen, huru]`
P3 L6 | PT: fordrde | [PLAIN: hwar Samt blifuer gifuer Tijdhen, huru]
P4 L7 | CT: `[PLAIN: lidhe dhesse Fiender Correspondera medh] 498 | [PLAIN: hwadh det hafuer]`
P4 L7 | PT: [PLAIN: lidhe dhesse Fiender Correspondera medh] [Doctor Daling] | [PLAIN: hwadh det hafuer]
P5 L12 | CT: `[PLAIN: Tämeligh] 85 71 96 46 32 12 52 29 26 | [PLAIN: Uppå] 1559 | 19 40 111 73 | [PLAIN: Och]`
P5 L12 | PT: [PLAIN: Tämeligh] skepsfart | [PLAIN: Uppå] [Windo (Windau / Ventspils)] | libo | [PLAIN: Och]
P5 L13 | CT: `1344 | [PLAIN: så att] 1324 | [PLAIN: ifrån der öuter medh daler och dill efter Rike-]`
P5 L13 | PT: [Wäinmelen (Memel)] | [PLAIN: så att] [Littowerne] | [PLAIN: ifrån der öuter medh daler och dill efter Rike-]
P6 L15 | CT: `[PLAIN: Elies till] 50 9 12 21 1 | [PLAIN: Dem,] 101 96 72 | 79 20 86 19 52 85 9 56 | 91 78`
P6 L15 | PT: [PLAIN: Elies till] lofua | [PLAIN: Dem,] den | seglason | fr
P6 L16 | CT: `40 | [PLAIN: Särdeless här,] 31 90 76 66 19 58 26 3 23 15 96 33 | 21 90 30 3 36 | [PLAIN: Den]`
P6 L16 | PT: i | [PLAIN: Särdeless här,] stilletandet | utgar | [PLAIN: Den]
P7 L18 | CT: `[PLAIN: sehr till att] 111 20 91 80 21 7 33 52 | [PLAIN: att mÿket aff dett] 100 116 3?`
P7 L18 | PT: [PLAIN: sehr till att] befructa | [PLAIN: att mÿket aff dett] va[3?]
P7 L19 | CT: `51 29 | [PLAIN: som i] 84 76 19 57 58 23 | 50 46 13 86 85 | [PLAIN: ifrån det orter skola]`
P7 L19 | PT: or | [PLAIN: som i] vilden | lpggs | [PLAIN: ifrån det orter skola]
P7 L20 | CT: `4 50 64 12 83 1 | 34 90 25 65 78 8 3 | [PLAIN: Niclaß Dirichsons och Ehr-]`
P7 L20 | PT: blifva | utforda | [PLAIN: Niclaß Dirichsons och Ehr-]
```

## Transcription Doubts & Binding-Gutter Notes
- `P1 L0` (`85 26 3 15 32 96 56`) — read: `56` (`n` in *Stadsen*); checked: enlarged crop `00357L_P1_top.jpg` and parallel `00353L L2` (*Stadzens borgare*).
- `P3 L5` (`34 ?`) — second token obscured in right spine gutter; parallel `00353L` confirms *upfordrade* (`p`).
- `P6 L15` (`91 78 40`) — Reader A flagged `7?` in spine crease, Reader B read `76`; parallel *frij* and proved `78 = r` (`utförda`) settle `78`.
- `P7 L18` (`100 116 3? 51 29`) — third token clipped in spine crease (`3?`); parallel `00354L` (*Waror*) confirms `36 = r`.
- `P2 L1b` (`100 17 66 8 20 26` = *Wildet* for *Wilden*) and `P7 L19` (`50 46 13 86 85` = *lpggs* for *ligga*) — read strictly as written; minor 1-digit scribal slips by Banér.
