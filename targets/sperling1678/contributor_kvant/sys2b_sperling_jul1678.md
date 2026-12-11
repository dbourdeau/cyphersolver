# Göran Sperling (Malmö) to King Karl XI — System 2B, July 1678 (Targets #5519, #5517, #5518)

**Archive:** Riksarkivet (Stockholm), `SE/RA/1134/12/1/9` (`R0003391`, Public Domain Mark).  
**Catalog IDs solved:** `#5519` (4 July 1678, `R0003391_00008L`), `#5517` (11 July 1678, `R0003391_00013R`), `#5518` (13 July 1678, `R0003391_00016L`).  
**Language:** 17th-century Swedish (100% unglossed / bare ciphertext).  
**Contributor:** Viktor Kvant (`@Precatio`).

## Major Cross-Archive Discovery: Shifted Sibling of Carl Bonde's 1676 Paris Table
Between 22 June (`#5704`) and 4 July 1678 (`#5519`), Sperling switched to a completely new key. Cross-checking against our earlier reconstruction of **Carl Bonde's 1674–1676 Paris boustrophedon table** (`SE/RA/2105/I/A/24/54`, Zenodo `10.5281/zenodo.24869545`) proved that Sperling's July 1678 key is a **direct shifted sibling of Bonde's table** — demonstrating that the Swedish Royal Chancery generated fresh regional ciphers from a single reusable boustrophedon template simply by shifting the starting number:
- **Rows 1–3 (`6–89`):** Exact Bonde-1676 rows 1–3 (`19–102`) shifted **`-13`** (with `58=st`, `86=st`).
- **Row 4 (`90–118`):** `90–98` (`a–h`) shifted **`-13`**; `99–118` (`i–y`) shifted **`-12`** (with `113=st`).
- **Row 5 & extras (`120–179`):** Bonde-1676 row 5 & vowel register shifted **`-11`**, plus triple Swedish vowels `157–165` (`å, ä, ö` ×3) and double-letter digraphs (`170=ll`, `171=mm`, `172=nn`, `174=rr`, `175/179=ch`).
- **Independent verification:** Applying the raw shifted Bonde table with **zero training on Malmö** immediately scored `z = +9.60` (`#5519`), `z = +12.43` (`#5517`), and `z = +13.42` (`#5518`); glossed neighbor sheets `R0003391_00020R` (24 July) and held-out `R0003391_00019L` (17 July) independently confirmed the row 4–6 shifts (`1,000/1,000` beaten).

## Historical Summary
- **#5519 (4 July 1678):** Enemy rumors that besieged Bohus Fortress has surrendered from famine — Sperling hopes and wishes for the contrary (Bohus held out).
- **#5517 (11 July 1678):** Warns that communication has become very difficult because Danish patrols monitor every road, forcing him to rotate clandestine routes.
- **#5518 (13 July 1678):** Explains why he could not mill the requested 2,000 barrels of flour in reserve (calm winds halted the windmills and the King's letter never arrived), notes the grain harvest begins in 14 days, and warns that local priests are unreliable and aid the enemy's interest.

## Validation (`sv17`, 1,000 Permutations, Seed `20261209`)
- **#5519:** `61/61` (`100.0%`), `sv17 = 3.0098 bpt` vs `6.5329 ± 0.2393`, **`z = +14.72` (`1,000/1,000`)**.
- **#5517:** `93/93` (`100.0%`), `sv17 = 2.9017 bpt` vs `6.5218 ± 0.191`, **`z = +18.95` (`1,000/1,000`)**.
- **#5518:** `209/212` (`98.6%`), `sv17 = 3.1519 bpt` vs `6.548 ± 0.1448`, **`z = +23.45` (`1,000/1,000`)**.

## Reconstructed Key Table (`6–179`)
```text
  6=h    7=g    8=f    9=f 
 10=e   11=d   12=c   13=b   14=a   15=i   16=k   17=l   18=l   19=m 
 20=n   21=o   22=p   23=q   24=r   25=s   26=s   27=t   28=t   29=u 
 30=v   31=x   32=y   33=z   34=a   35=b   36=c   37=d   38=e   39=f 
 40=f   41=g   42=h   43=q   44=p   45=o   46=n   47=m   48=l   49=l 
 50=k   51=i   52=z   53=y   54=x   55=v   56=u   57=t   58=st  59=s 
 60=s   61=r   62=h   63=g   64=f   65=f   66=e   67=d   68=c   69=b 
 70=a   71=q   72=p   73=o   74=n   75=m   76=l   77=l   78=k   79=i 
 80=z   81=y   82=x   83=v   84=u   85=t   86=st  87=s   88=s   89=r 
 90=a   91=b   92=c   93=d   94=e   95=f   96=f   97=g   98=h   99=i 
100=k  101=l  102=l  103=l  104=m  105=n  106=o  107=p  108=q  109=r 
110=s  111=s  112=t  113=st 114=t  115=u  116=v  117=x  118=y 
120=q  121=c  122=o  123=h  124=g  125=m  126=n  127=m  128=m  129=f 
130=e  131=d  132=c  133=b  134=l  135=k  136=i  137=a  138=z  139=r 
140=t  141=v  142=y  143=y  144=x  145=u  146=s  147=s  148=a  149=e 
150=i  151=o  152=u  153=s  154=n  155=h  156=e  157=å  158=ä  159=ö 
160=å  161=ä  162=ö  163=å  164=ä  165=ö 
170=ll 171=mm 172=nn 174=rr 175=ch 179=ch
```

---

## Document 1: Target #5519 (Malmö, 4 July 1678 — `R0003391_00008L`)
**Word count (cipher spans only):** **10 sure, 0 probable, 0 holes** / 10 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century Swedish)
[fara, ty derom åtskillige och heel differente rapporter inkomma ähre, att] Båhus för hungersnöd skal vara öfvergångit [wille de medh wisshet föregifwa;] contrarium hoppas och önskas.

### English Translation
[...since diverse and quite contradictory reports have come in:] they would assert with certainty that Bohus [Fortress] has surrendered from famine; the contrary is hoped and wished for.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00008L L01 | CT: `[PLAIN: fara, ty derom åtskillige och heel differente rapporter inkomma ähre, att] 13`
00008L L01 | PT: [PLAIN: fara, ty derom åtskillige och heel differente rapporter inkomma ähre, att] b
00008L L02 | CT: `157 6 29 25 39 159 24 42 56 20 7 10 61 60 46 162 11 87 16 14 18 30`
00008L L02 | PT: åhusförhungersnödskalv
00008L L03 | CT: `34 89 70 165 9 55 38 109 41 160 74 63 15 57 [PLAIN: wille de medh]`
00008L L03 | PT: araöfvergångit [PLAIN: wille de medh]
00008L L04 | CT: `[PLAIN: wisshet föregifwa] 12 21 105 57 139 90 24 51 84 19 62 73 22 44`
00008L L04 | PT: [PLAIN: wisshet föregifwa] contrariumhopp
00008L L05 | CT: `137 110 106 175 159 126 147 78 148 153 [PLAIN: Effter Snapphanarne nu]`
00008L L05 | PT: asochönskas [PLAIN: Effter Snapphanarne nu]
```

---

## Document 2: Target #5517 (Malmö, 11 July 1678 — `R0003391_00013R`)
**Word count (cipher spans only):** **15 sure, 0 probable, 0 holes** / 15 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century Swedish)
[recipisse.] Correspondencen [blir nu effter handen] mycket svår, ty fienden passar aletädes flitig upå vägarne. [Derföre måste jagh nu] bruka alehanda och åtskilige vägar.

### English Translation
Correspondence is gradually becoming very difficult, for the enemy watches the roads diligently everywhere. Therefore I must now use all manner of different routes.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00013R L01 | CT: `[PLAIN: recipisse.] 12 21 24 61 10 25 22 45 20 11 38 46 12 66 74 [PLAIN: blir nu effter handen] 19`
00013R L01 | PT: [PLAIN: recipisse.] correspondencen [PLAIN: blir nu effter handen] m
00013R L02 | CT: `32 36 16 94 28 25 30 157 89 57 53 39 15 130 105 37 149 126 44 34 25 60 70 89`
00013R L02 | PT: ycketsvårtyfiendenpassar
00013R L03 | CT: `90 18 156 27 158 67 10 87 39 17 99 85 136 7 114 72 160 55 158 41 137 109 154 38`
00013R L03 | PT: aletädesflitigtpåvägarne
00013R L04 | CT: `[PLAIN: Derföre måste jagh nu] 13 139 29 50 14 34 48 66 42 70 20 131 90 21 175 163 57`
00013R L04 | PT: [PLAIN: Derföre måste jagh nu] brukaalehandaochåt
00013R L05 | CT: `110 78 15 103 51 97 38 116 161 63 137 109 [PLAIN: I går gaf Eders Kongl. Maij:t jagh U-]`
00013R L05 | PT: skiligevägar [PLAIN: I går gaf Eders Kongl. Maij:t jagh U-]
```

---

## Document 3: Target #5518 (Malmö, 13 July 1678 — `R0003391_00016L`)
**Word count (cipher spans only):** **43 sure, 0 probable, 2 holes** / 45 cipher words (**95.6% read**, 95.6% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[iag skulle låtha] mala i förråd [189] [207] 2000 tunnor miöl, i fal [at Ed. Kongl. M:t] med armeen skule komma at så här i negden [men samma breef är mig intet tillkommit, ey heller har man medh] malningen [förmedelst] stilla wäder [kunnat] samla någon synnerelig förråd öfver tarfwen; [och som ungefehr om 14. dagar] sädesanden lärer begynnas, [så wore önskeligt at] den samme kunde conser{+v}era till [Ed. K. M:t] nytta och tienst. [Effter innehåldh af mitt senaste Underdånigste ... K. M:tz lydna och troheet.] Prästerne äre myckit ostadige [och hielpa at befordra] fiendens interese [i månge stycken.]

### English Translation
[...that I should have] milled in reserve [189] [207] 2,000 barrels of flour, in case Your Royal Majesty with the army should come into this neighborhood; [but that letter never reached me, nor has it been possible with] the milling, [owing to] calm wind [stopping the windmills], to accumulate any significant surplus beyond daily needs; [and since in about 14 days] the grain harvest will begin, [it would be desirable that] it might be preserved for Your Royal Majesty's use and service. The clergy are very unreliable [and help advance] the enemy's interest [in many respects].

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00016L L01 | CT: `[PLAIN: iag skulle låtha] 19 14 49 148 15 129 159 24 109 157 11 189`
00016L L01 | PT: [PLAIN: iag skulle låtha] malaiförråd[189]
00016L L02 | CT: `207 2000 28 152 20 105 21 61 47 51 162 77 99 39 34 18`
00016L L02 | PT: [207][2000]tunnormiölifal
00016L L03 | CT: `[PLAIN: at Ed. Kongl. M:t] 75 10 67 70 89 104 38 66 74 25 16 56`
00016L L03 | PT: [PLAIN: at Ed. Kongl. M:t] medarmeensku
00016L L04 | CT: `48 94 78 73 128 19 90 137 114 146 160 62 158 139 136`
00016L L04 | PT: lekommaatsåhäri
00016L L05 | CT: `126 130 7 93 149 126 [PLAIN: men samma breef är mig intet]`
00016L L05 | PT: negden [PLAIN: men samma breef är mig intet]
00016L L06 | CT: `[PLAIN: tillkommit, ey heller har man medh] 104 148 101 20 15 46`
00016L L06 | PT: [PLAIN: tillkommit, ey heller har man medh] malnin
00016L L07 | CT: `41 10 74 [PLAIN: förmedelst] 86 99 170 137 116 161 93 38 24 [PLAIN: kun-]`
00016L L07 | PT: gen [PLAIN: förmedelst] stillaväder [PLAIN: kun-]
00016L L08 | CT: `[PLAIN: nat] 87 70 127 102 90 105 163 124 122 46 153 81 154`
00016L L08 | PT: [PLAIN: nat] samlanågonsyn
00016L L09 | CT: `74 66 89 94 134 51 97 9 165 174 157 131 159 39 55 130`
00016L L09 | PT: nereligförrådöfve
00016L L10 | CT: `109 114 14 24 39 116 94 20 [PLAIN: och som ungefehr om 14. dagar]`
00016L L10 | PT: rtarfven [PLAIN: och som ungefehr om 14. dagar]
00016L L11 | CT: `110 164 131 149 87 34 46 11 66 74 77 158 24 94 61 13`
00016L L11 | PT: sädesandenlärerb
00016L L12 | CT: `130 41 118 172 70 147 [PLAIN: så wore önskeligt at] 93 156 126`
00016L L12 | PT: egynnas [PLAIN: så wore önskeligt at] den
00016L L13 | CT: `147 137 171 10 100 115 154 37 38 36 151 20 110 66 89 148`
00016L L13 | PT: sammekundeconsera
00016L L14 | CT: `140 150 170 [PLAIN: Ed. K. M:t] 74 81 140 28 90 151 175 85 99`
00016L L14 | PT: till [PLAIN: Ed. K. M:t] nyttaochti
00016L L15 | CT: `94 105 58 [PLAIN: Effter innehåldh af mitt senaste Underdånigste ...]`
00016L L15 | PT: enst [PLAIN: Effter innehåldh af mitt senaste Underdånigste ...]
00016L L16 | CT: `[PLAIN: K. M:tz lydna och troheet.] 107 139 158 113 156 61 74 130`
00016L L16 | PT: [PLAIN: K. M:tz lydna och troheet.] prästerne
00016L L17 | CT: `161 24 66 127 142 132 50 99 85 21 58 137 67 79 97 38`
00016L L17 | PT: äremyckitostadige
00016L L18 | CT: `[PLAIN: och hielpa at befordra] 39 15 94 20 131 38 126 147 99`
00016L L18 | PT: [PLAIN: och hielpa at befordra] fiendensi
00016L L19 | CT: `46 57 66 89 94 59 130 [PLAIN: i månge stycken. Förblifwer in till döden Ed. Kongl. Maij:ttz]`
00016L L19 | PT: nterese [PLAIN: i månge stycken. Förblifwer in till döden Ed. Kongl. Maij:ttz]
```

---

## Transcription Doubts
- `5519 00008L L05` (`147` vs `144`) — read: `147` (`s` in *önskas*); checked: A/B, decode; A confirmed.
- `5517 00013R L02` (`180` vs `130`) — read: `130` (`e` in *fienden*); checked: A/B, decode; B confirmed.
- `5517 00013R L03` (`60, 47` vs `10, 17`) — read: `10` (`e` in *aletädes*) and `17` (`l` in *flitig*); checked: A/B, decode; B confirmed.
- `5517 00013R L05` (`110` vs `120`) — read: `110` (`s` in *skilige*); checked: A/B, decode; A confirmed.
- `5518 00016L L02` (`44` vs `47`) — read: `47` (`m` in *miöl*); checked: A/B, decode; B confirmed.
- `5518 00016L L13` (`37` vs `97`) — read: `37` (`d` in *kunde*); checked: A/B, decode; A confirmed.
- `5518 00016L L17` (`134` vs `137`) — read: `137` (`a` in *ostadige*); checked: A/B, decode; B confirmed.
- `5518 00016L L01–02` (`189`, `207`) — two unidentified nomenclator codes directly before `2000 tunnor miöl` (likely preposition/qualifier such as *om kring* or *wid pass*); left explicitly marked `[189] [207]` as 2 holes.
