# Independent Blind Verification (`targets/dorffler1682/`)

Two blind verification passes of the despatches in this folder's top level. The other despatches (p303/, p386/, v101p209/,
p540/, v103p17/) have their own VERIFY.md. Part 2 was `targets/dorffler1689/VERIFY.md` until that folder was merged here
(10 Dec 2026, the maintainer's decision: one key, one folder); it is unchanged apart from the headings.

## Part 1: 6 December 1682, image 304 right (R0003594)

An independent blind verification pass was executed via an independent AI session (the contributor's tooling, read-only) on fresh high-resolution crops of Riksarkivet `R0003594_00304` right (`304R_top.jpg` and `304R_bot.jpg`). The verifier was given ONLY the images and `research/dudout_dorffler1773/original_key/key_original.json` — with zero access to our transcription, decoder, or reading.

### Agreement Summary

- **Lines & tokens:** 23/23 numeric lines (268 cipher tokens) independently reproduced in full.
- **Substantive agreement:** 100% agreement on every German/Latin/French/Polish phrase, all diplomatic actors (*Österreich*, *Frantzösen*, *Brandenburg*, *Pohlen*, *Moscowiter*, *E. K. Mt.*), *Tractatus Pacis perpetuae*, *Ombrage*, *Eclat*, *tout de bon*, *Goniec*, and *was Pohlen im Schilde führe*.
- **Minor paleographic notes:**
  - `L01`: the verifier noted the 4th token looks closer to `15?` (`b`, giving `sbhlus`) — a probable off-by-one slip or irregular `16` (`c`) for *Schluß*.
  - `L19`: the verifier favored `34` (`t`, giving *Gesantschaft*) over `54` (`n`); adopted in our final transcription.
  - Clear bridges: the verifier's readings *Sonsten solte ich meynen*, *so gleich darauff*, and *Zumahlen rebus sic stantibus* were adopted after re-checking the scan.

---

### Verbatim Blind Verification Report (the independent AI session)

I count **23 numeric lines and 268 cipher tokens** on 304R. The last number is `77`, which gives `de` and completes *Schilde*. The verb *führe* follows in clear before *Hiebey*. I used the two supplied crops and `research/dudout_dorffler1773/original_key/key_original.json`. On my preferred digit readings, every token has a key entry and none is a null.

#### A. Line-by-line transcription and literal decode

| Line | Figures and clear writing | Literal key output and clear writing |
|---:|---|---|
| 1 | ‹nunmehr› `150 27 33 15? 22 105 33 76 192 33 135` | ‹nunmehr› auf·m·s·b·h·lu·s·da·mit·s·tu |
| 2 | `28 77` ‹Weiß also nicht waß› `169 231 18 119 103` | n·de ‹Weiß also nicht waß› für·ein·e·po·li |
| 3 | `133 31 61 18 76 93 28 132 32 33 132 16 97` ‹Wo ich› | ti·q·u·e·da·hi·n·te·r·s·te·c·ke ‹Wo ich› |
| 4 | ‹es damit nicht› `165 121 34 92 154 328 77 53` | ‹es damit nicht› er·ra·t·he·dass·österreich·de·m |
| 5 | `303 18 28 215 261 76 192 231 18 29 53 15 121 87` | frantzös·e·n·und·brandenburg·da·mit·ein·e·o·m·b·ra·ge |
| 6 | `145 106 16 92 28 215 331 159 323 23 132 32` | zu·ma·c·he·n·und·pohlen·die·moscow·i·te·r |
| 7 | ‹gegen die› `67 212 33 132 92 28 77 34 121 16 131 135 33` | ‹gegen die› be·vor·s·te·he·n·de·t·ra·c·ta·tu·s |
| 8 | `116 73 33 117 32 117 135 14 18 145 32 121 23 129 28` | pa·ci·s·pe·r·pe·tu·a·e·zu·r·ra·i·so·n |
| 9 | ‹zu bringen› `205 18 28 18 16 101 34 192 45 102 23` | ‹zu bringen› solch·e·n·e·c·la·t·mit·f·le·i |
| 10 | `33 165? 122 87 34 92 34 132 28` ‹Sonsten solte› | s·er·re·ge·t·he·t·te·n ‹Sonsten solte› |
| 11 | ‹ich meynen, wann dieser› `94 20 134 61 34 77 69 28` | ‹ich meynen, wann dieser› ho·f·to·u·t·de·bo·n |
| 12 | `209 101 28 21 132 192 295 231 18 253 145 33 16` | ver·la·n·g·te·mit·ekmt·ein·e·alliance·zu·s·c |
| 13 | `48 105 33 127 28 154 106 28 191 150 107 48 32` | h·lu·s·se·n·dass·ma·n·mich·auf·me·h·r |
| 14 | `106 22 102 28 87 60 91 112 209 14 54 101 33 130 28` | ma·h·le·n·ge·t·ha·ne·ver·a·n·la·s·su·n |
| 15 | `21 145 27 137 113 47 33 132 28` ‹per indirectum› | g·zu·m·we·ni·g·s·te·n ‹per indirectum› |
| 16 | ‹und von weitem› `140 32 77 40 17 35 18 32 133 32` | ‹und von weitem› wu·r·de·a·d·u·e·r·ti·r |
| 17 | `60 91 67 28 76 106 28 23 18 196 87 128 28 54` | t·ha·be·n·da·ma·n·i·e·nicht·ge·si·n·n |
| 18 | `34` ‹so gleich? darauff› `145 136 87 28 215 231 18` | t ‹so gleich? darauff› zu·wa·ge·n·und·ein·e |
| 19 | `87 126 28 34? 33 16 91 20 60 14 28 295 14 41 145` | ge·sa·n·t·s·c·ha·f·t·a·n·ekmt·a·b·zu |
| 20 | `82 32 133 87 28` ‹Zumahlen rebus sic stantibus› `76 81` | fe·r·ti·ge·n ‹Zumahlen rebus sic stantibus› da·fa |
| 21 | `33 60 35 28 150 94 32 188 231 89 113 18 16 213` | s·t·u·n·auf·ho·r·lich·ein·go·ni·e·c·über |
| 22 | `157 14 28 156 28 151 323 99 27 56 60 214 151 145` | den·a·n·der·n·auss·moscow·ko·m·p·t·umb·auss·zu |
| 23 | `84 32 33 42 92 28 219 331 49 27 33 16 93 51 77` | fo·r·s·c·he·n·was·pohlen·i·m·s·c·hi·l·de |
| After 23 | ‹führe.› | ‹führe.› |

#### B. Reconstructed German (the verifier)

> … nunmehr aufm [Schluß; Chiffrat *sbhlus*] damit stünde. Weiß also nicht, waß für eine Politique dahinter stecke, wo ich es damit nicht errathe, daß Österreich, dem Frantzösen und Brandenburg damit eine Ombrage zu machen, und Pohlen, die Moscowiter gegen die bevorstehende *tractatus pacis perpetuae* zur Raison zu bringen, solchen Eclat mit Fleiß [erreget?] hetten.
>
> Sonsten solte ich meynen, wann dieser Hof *tout de bon* verlangte, mit E. K. Mt. eine Alliance zu [schließen; Chiffrat *schlussen*], daß man mich auf mehrmahlen gethane Veranlassung zum wenigsten *per indirectum* und von weitem würde advertirt haben, da man je nicht gesinnt, [so gleich?] darauff zu wagen und eine [Gesantschaft?] an E. K. Mt. abzufertigen. Zumahlen *rebus sic stantibus*, da fast unaufhörlich ein Goniec über den andern auß Moscow kompt, umb außzuforschen, was Pohlen im Schilde führe.

#### C. Uncertain digits and possible encipherer slips (the verifier)

- **Line 1, `15?` in *Schluß*:** `15` (`b`) gives `s·b·h·lu·s`; off-by-one slip or irregular `16` (`c`).
- **Line 5, `261` = *brandenburg*:** Confirmed by upper stroke and interlinear *Brandenburg* (against `201` *ohn*).
- **Line 10, `165?` (`er`) vs `105` (`lu`):** Horizontal stroke crosses middle digit; `165` gives *erreget*.
- **Lines 12–13, `schlussen`:** Period spelling or `105` (`lu`) for `103` (`li`).
- **Line 19, `34?` (`t`) vs `54` (`n`):** Interlinear capital crosses figure; `34` gives *Gesantschaft*.
- **Line 21, `89 113 18 16` = *Goniec*:** Exact Polish loanword for courier/messenger.

## Part 2: 17 May 1689, images 502 right and 503 left (R0003596)

An independent blind verification pass was executed via an independent AI session (the contributor's tooling, read-only) on fresh high-resolution crops of Riksarkivet `R0003596_00502` (right) and `R0003596_00503` (left) plus tight zoom crops of the lower right of `502R` and the right gutter of `503L`. The verifier was given ONLY the images and `research/dudout_dorffler1773/original_key/key_original.json` — with zero access to our transcription, decoder, or reading.

### Agreement Summary

- **Lines transcribed:** 24/24 lines (`R01–R13`, `L01–L11`) independently reproduced in full.
- **Substantive token agreement:** 100% agreement on the German text, sums (300,000 thalers; >70,000 gulden), personal and place names (*Marienburg*, *Ehrenhard*, *Capita Nobilitatis*), and every encipherer slip (`225` *wied* for *wird*, `86` *ga* for *gar*, *gemach* for *gemacht*, `genimman` for *genommen*, `14.25.32.58` *alrr* for *alter*, `1162` = `1`+`162` *durch*, `283` *credit* transposed for `238` *sieben*).
- **Single minor paleographic difference:** On `R09`, our pass read `57.136.16.34` (`qwact` → proposed `[?bewacht]`), while the verifier read `57.136.18.34` (`qwaet` → proposed `[bewart?]`). Both passes independently confirmed that the contemporary 1689 Stockholm clerk left dashes (`- - - - -`) over this exact 4-code verb, and both keep the verb explicitly marked as conjectural (`[?bewacht]` / `[bewart?]`).

---

### Verbatim Blind Verification Report (the independent AI session)

The clerk’s dashes fall **after *Schatz***. The five preceding groups, `33 42 91 60 39`, give `s·c·ha·t·z` exactly. The next four, `57 136 18 34`, give **`q·wa·e·t`**. My proposed reading is **[bewart?]**, “had custody of.” That fits both the sentence and two single-digit substitutions. The verb itself remains conjectural.

I used the two supplied leaves and their crops for the transcription, and only `research/dudout_dorffler1773/original_key/key_original.json` for the numerical values. The interlinear German is a separate witness. In particular, it supplies a convincing reading of the second sum of money where the cipher itself gives `creditzig`.

#### 1. Ciphertext and raw key output

```text
R01  129
     so

R02  225 17 149 92 23 53 188 87 122 77 34 154 128 18 145 126 53
     wie·d·auch·he·i·m·lich·ge·re·de·t·dass·si·e·zu·sa·m

R03  107 54 23? 28 21 124 33 127 108 33 209 59 131 28 43 115 33
     me·n·i?·n·g·ro·s·se·mi·s·ver·s·ta·n·d·nu·s

R04  87 121 60 92 28 215 229 213 157 87 25 43 126 16 97 54
     ge·ra·t·he·n·und·zwar·über·den·ge·l·d·sa·c·ke·n

R05  129 17 125 28 132 54 145 106 123 18 54 70 32 21 103 18 87 54
     so·d·ru·n·te·n·zu·ma·ri·e·n·bu·r·g·li·e·ge·n

R06  211 157 18 28 159 317 23 54 231 18 143 27 188 44 31 61 14
     von·den·e·n·die·könig·i·n·ein·e·zi·m·lich·e·q·u·a

R07  54 133 131 34 106 28 224 86 211 2[3/8]4 106 22 25 247 248 34
     n·ti·ta·t·ma·n·will·ga·von·[drey/cron]·ma·h·l·hundert·tausend·t

R08  91 102 32 28 126 87 54 206 18 15 103 28 17 87 106 16 48 215 156
     ha·le·r·n·sa·ge·n·soll·e·b·li·n·d·ge·ma·c·h·und·der

R09  29 19 83 73 165 129 157 33 42 91 60 39 57 136 18 34 215 204 67
     o·f·fi·ci·er·so·den·s·c·ha·t·z·q·wa·e·t·und·sich·be

R10  33 132 16 92 54 101? 33 127 28 122 23 59 151 87 113 27 106 54 91 67
     s·te·c·he·n·la?·s·se·n·re·i·s·auss·ge·ni·m·ma·n·ha·be

R11  28 156 317 206 197 196 138 33 127 54 154 159 130 27 107 129 21 124
     n·der·könig·soll·noch·nicht·wi·s·se·n·dass·die·su·m·me·so·g·ro

R12  33 127 38   | Neülich(?) hatt Ihm |   149 33 231 14 25 32 58 78 18 112 58 112
     s·se·y                                 auch·s·ein·a·l·r·r·di·e·ne·r·ne

R13  22 107 28 33 18 22 122 28 91 58 43 231 132 61 34 59 16 92 32 211
     h·me·n·s·e·h·re·n·ha·r·d·ein·te·u·t·s·c·he·r·von

L01  14 28 100 28 46 34 221? 32 151 231 18 27 33 16 22 112 49 156 29
     a·n·ku·n·f·t·welche?·r·auss·ein·e·m·s·c·h·ne·i·der·o

L02  18 74 114 110 33 145 106 123 18 28 70 58 47 139 58 157? 221 59 13…
     e·co·no·mu·s·zu·ma·ri·e·n·bu·r·g·wo·r·den?·welche·s·[…]

L03  25 102 212 159 127 53 21 124 33 127 102 35? 60 92 215 127 111 134 12…
     l·le·vor·die·se·m·g·ro·s·se·le·u?·t·he·und·se·na·to·[…]

L04  33 212 136 25 132 60 91 67 28 1162? 35 28 212 204 133 87 28 209 96 3…
     s·vor·wa·l·te·t·ha·be·n·∅?·u·n·vor·sich·ti·ge·n·ver·ka·[…]

L05  20 158 87 34 122 38 158 213 283 143 47 248 90 25 157 33 16 91 157 …
     f·dess·ge·t·re·y·dess·über·credit·zi·g·tausend·gu·l·den·s·c·ha·den·[…]

L06  34 91 28   | Welches nur erst vor diesem geschehen ist, warumb(?) |   156 317 93 28
     t·ha·n                                                               der·könig·hi·n

L07  218 87 139 25 60 214 76 203 33 60 23 28 156 91 35 33? 91 25 60 216 1…
     unter·ge·wo·l·t·umb·da·selb·s·t·i·n·der·ha·u·s?·ha·l·t·ung·[…]

L08  35 49 128 29 54 145 60 95 28   | Man hält dafür, daß |   159 317 23 54 21…
     u·i·si·o·n·zu·t·hu·n                                    die·könig·i·n·[…]

L09  14 28 87 122 21 132 53 87 25 77 231 34 92 23 25 150 157? 101? 28 17 1…
     a·n·ge·re·g·te·m·ge·l·de·ein·t·he·i·l·auf·den?·la?·n·d·[…]

L10  87 28 18 27 30 104 38? 122 28 222 77 214 76 203 33 60 159 71 118 131
     ge·n·e·m·p·lo·y?·re·n·wer·de·umb·da·selb·s·t·die·ca·pi·ta

L11  114 68 103 131 133 59 195 178 165 30 82 23 19 82 145 33 133 27 107 54
     no·bi·li·ta·ti·s·nach·ihr·er·p·fe·i·f·fe·zu·s·ti·m·me·n
```

#### 2. Reconstructed German (the verifier)

> … daß auch der König Sie nicht gerne habe mit sich nehmen wollen. So [wird] auch heimlich geredet, daß sie zusammen in grosse Misverstandnus gerathen, und zwar über den Geldsacken, so drunten zu Marienburg liegen, von denen die Königin eine zimliche Quantität – man will ga[r] von [drey]mahl hundert tausend Thalern sagen – solle blind gemach[t], und der Officier, so den Schatz [bewart?] und sich bestechen lassen, Reißauss [genommen] haben. Der König soll noch nicht wissen, daß die Summe so gros sey.
>
> Neülich(?) hatt Ihm auch sein [alter] Diener Nehmens Ehrenhard, ein Teutscher von Ankunft, welcher auss einem Schneider Oeconomus zu Marienburg worden – welche S[te]lle vor diesem grosse Leuthe und Senato[re]s vorwaltet haben – [durch] unvorsichtigen Verkau[f] des Getreydes über [sieben]zig tausend Gulden Schaden [ge]than. Welches nur erst vor diesem geschehen ist, warumb(?) der König hinunter gewolt, umb daselbst in der Haushaltung [Re]uision zu thun.
>
> Man hält dafür, daß die Königin [von] angeregtem Gelde ein Theil auf den Land[tä]gen employren werde, umb daselbst die *Capita Nobilitatis* nach ihrer Pfeiffe zu stimmen.

#### 3. Readings that affect the result (the verifier)

| Place | Evidence and editorial decision |
|---|---|
| R02–03, *wird … zusammen in* | `225 17` gives **wied**. The clerk reads *wird*, for which `223 17` would work. At the line break, `126 53 / 107 54` gives **sam/men** exactly. |
| R07, the thalers | `86` gives **ga**. The clerk supplies the final **r** of *gar*. In `2[3/8]4`, a descending stroke crosses the middle digit; `234` gives **drey**, supported by the clerk's *dreÿmahl hundert tausend*. |
| R08–10, the officer | R08 ends at **gemach** (no final **t**). In R09, `57 136 18 34` gives **qwaet**; for **bewart**, `67 136 58 34` would be needed (or **bewacht**, `67 136 16 22 34`). The clerk wrote dashes here; the verb remains conjectural. |
| R10, flight | `87 113 27 106 54` unambiguously gives **genimman** (encipherer slip for *genommen*). |
| R12–L01, Ehrenhard | `14 25 32 58` gives **alrr** (lost leading `1` in `132` *te* for *alter*). Surname ends in `43` (**d**). |
| L04, *durch* | Ink after `28` reads `1162` (either null `1` + `162` *durch*, or a duplicated initial `1` slip). |
| L05, the gulden | Written group is `283` (**credit**), a digit transposition for `238` (**sieben**); clerk writes *siebentzig*. **Over 70,000 gulden** is supported. |
| L02–L09, gutter | Clipped final tokens at the inner binding of `503L` (`132~`, `122~`, `35~`, `87~`, `122~`, `211~`, `131~`) are explicitly bracketed. |
