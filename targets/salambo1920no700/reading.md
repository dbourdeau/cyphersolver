# Reading — Viktor Kopp SALAMBO Radiogram No. 700 (9 December 1920, Cat. #6638)

**Header (clear):** `nr 145 berlin w 136 - tchitcherin moscou - funkspruch no 700 vom 9 dezember 1920 salambo sem deviat piat deviat piat stop ... 79595 - kopp - ar`

**Status:** decoded, not read. Decoded under the unchanged frozen 25-column SALAMBO Key 79 (`targets/chicherin1920no7423/key.json`, `ajbeling`, 2026-12-12) with two 5-character missing-group gaps inserted at exact group boundaries: after group 59 (`situs`, wire offset `295`) and after group 108 (`eivos`, wire offset `540`).
Measured whole-word share: **15 / 61 exact whole words (`24.6%`, `0.245902`)**; **46 holes** (`28` words with one or more corrupted/missing letters marked in `[brackets]` + `18` doubtful spans; `11` `x` separators excluded from word count).

## Mechanical Decryption Grid (`decryption.txt`, 25 columns × 24 ragged rows = 595 cells)

```text
vvidugooziaoiieo?lojneuii
orahateoxueuselg?lqoexuas
toiatelzuoprosku?azpeskit
zviezduxrdsoivodliakabotx
vxuauseuskoukoxitetesboei
eereuxoalpdetamuxvexlinur
xvevtiuxiereussoboipodavk
idliaruookovskihrirpetrog
oadskimvdeieistopprookusr
oihuogootvetavueoblodiuos
liotvetitzxuaoscauvrkospx
abzecprisiskan?ioxleuiuex
muvioogauizovd?oizdatelgs
tvorusskikteka?iseskikkui
gosgeruaniixpu?otupleuokn
eibatamiuobzom?vuaukiiteh
uikizapoxlednilgodyitepui
ekeskoibilliotukidlierato
?pikslporganixivauokvvosv
iavisyepmanskiiiuukeuymio
tposezapvosyprosbuuatrabl
iasgnaimiaxokoppaxpredsev
at?lgnauxbuotlkuilseskogo
ot?elaxufldorooskikx
```

## Continuous Reading (Every Non-Key Letter in Square Brackets)

Every letter not given directly by the key output in `decryption.txt` is enclosed in `[brackets]`; unreadable spans are marked `[…]`. Word separators (`x`) are shown as `x`.

> `vvidu` `[…]` `x` `[…]` `dlia` `[r]abot[y]` `x` `v` `x` `[…]` `ko[m]itete` `[…]` `x` `[b]e[r]linu` `[…]` `i` `dlia` `[m]o[s]kovskih` `[…]` `petrog[r]adski[h]` `[…]` `stop` `pro[sh]u` `sro[chn]ogo` `otveta` `[…]` `otvetit[q]` `x` `[…]` `x` `abz[a]c` `[…]` `o[r]ga[n]izov[an]o` `izdatel[q]stvo` `russki[h]` `te[hnich]eski[h]` `k[n]ig` `[…]` `ger[m]anii` `x` `[…]` `[n]auki` `i` `teh[n]iki` `za` `po[s]ledni[e]` `gody` `i` `te[hn]i[ch]eskoi` `bi[b]liot[e]ki` `dli[a]` `[…]` `organi[zo]va[tq]` `[…]` `[g]e[r]mansk[ih]` `[…]` `zap[r]osy` `prosbu` `[n]a[p]ra[v]lia[tq]` `na` `imia` `x` `[…]` `koppa` `x` `predse[d]at[elq]` `[…]` `se[l]skogo` `ot[d]ela` `x` `[…]` `x`

## Russian Cyrillic Edition

> ввиду […] […] для [работы] в […] [комитете] […] [Берлину] […] и для [московских] […] [петроградских] […] стоп [прошу] [срочного] ответа […] [ответить] […] [абзац] […] [организовано] [издательство] [русских] [технических] [книг] […] [Германии] […] [науки] и [техники] за [последние] годы и [технической] [библиотеки] [для] […] [организовать] […] [германских] […] [запросы] просьбу [направлять] на имя […] Коппа [председатель] […] [сельского] [отдела] […]

## Gap Alignment

- Declared length from indicator `79595`: **595 cells** (Key `79`, width 25, unchanged from `targets/chicherin1920no7423/key.json`).
- Received stream on Toruń 5064 (`I_301_8_660_5.pdf` pp. 98–99): **117 five-letter groups** (`585` cells, with 1 `?` on the 4-letter group `geue?`), leaving **10 missing characters** (`2` missing 5-letter groups).
- Inserting two 5-character `?` gaps at exact 5-letter group boundaries — **after group 59 (`situs`, wire offset `295`)** and **after group 108 (`eivos`, wire offset `540`)** — restores the full 595-cell grid and aligns the rows (`...ei stop proshu ...`, `na imia`, `ot[d]ela`).
