# Voikov to Stomoniakov, `01135-35283`, 1 June 1921 (`M316-042-1272`): matched to the `01135-26205` key (`keyA3.json`) across a 130-letter interference gap

Status: no write-up

Source and background are in [`targets/stomoniakov1921/NOTES.md`](../stomoniakov1921/NOTES.md) and [`targets/voikov1921/NOTES.md`](../voikov1921/NOTES.md). No DECODE record: NARA RG 59, Central Decimal File 861.00, microfilm M316 roll 42, frame `042-1272` (`80` groups / `398` surviving character positions; heading `POLPRED FOR STOMONIAKOV BERLIN----01135--35283 RAYON---`, signed `1 JUNIA 1921 01135-35283---VOIKOV`, typed below a 2 June Litvinov message on a sheet misheaded `MAY 7th 1921` for `JUNE 7th 1921`).

**Prior project work (2 Nov 2026) vs sibling-key resolution (28 Nov 2026):**
- On 2 Nov 2026, the project (`claude-opus-5-5`) identified `01135-35283` as the continuation of `voikov1921` (`01135-26205`) and published a 22-row partial 20-column decode (`keyB.json`, `gap ≈ 42`, `-3.09`) that already opened `prod` and surfaced vocabulary (`vosemq`, `uzkie`, `dliatochkip?l`, `dlinoi`, `plotni`, `pily`), while concluding from `testB.py` (`gap = 0..120`) that it did not share Nr 1883's 24-column `keyA3.json`.
- **Outcome (28 Nov 2026): sibling key matched and confirmed (`method: read after matching with key from external sources`, `key: recovered`, `class: not read` [`decoded, not read`]).**
  - Extending the interference-gap scan under `voikov1921/keyA3.json` (**zero free key parameters**) past `120` reveals a sharp peak at **`interference_gap = 130`** (`125` positions in `msgB1.txt` + `130` interference positions + `273` positions in `msgB2.txt` = **`528 = 24 × 22` exact rows**): on the frozen 40% Wikipedia Russian 4-gram model (`targets/stomoniakov1921/verify_stomoniakov.py`), `gap = 130` scores **`-2.8623`** (`161` intact 4-gram windows; ahead of `gap = 129` at `-3.1308`), compared with **`-4.6615` at `gap = 116`** for the best gap in `0..120`.
  - **Both fixed-gap and joint gap-optimized controls pass:** At fixed `gap = 130`, `2,000` random 24-column keys average `-5.0778` (max `-3.9560`, **`z = 8.4`**). Optimizing the gap over all `g = 0..200` (`>= 80` intact windows) independently for each of `200` random 24-column keys gives mean `-4.6520`, sd `0.1494`, max `-4.1756` (**`z = 12.0`**).
  - **Reuse of `keyA3` with `01135` (and 5-column gap degeneracy):** Applying `01135-26205`'s exact stored 24-column permutation (`[5, 17, 0, 23, 9, 1, 16, 13, 7, 18, 19, 8, 12, 20, 10, 6, 11, 3, 21, 4, 22, 2, 15, 14]`) fits `01135-35283` across all `19` columns that retain text (note that on `01135-35283` alone, all `5! = 120` internal reorderings of the five wholly erased columns `16, 13, 7, 18, 19` produce the identical grid). This shows reuse of `keyA3` across the two same-day `01135` messages without establishing indicator rules across other dates.
  - **Why kept `decoded, not read` (`class: not read`):** The `130`-letter interference gap touches **seven** columns — wiping out **five** completely (`16, 13, 7, 18, 19`) and **two** partially (bottom `7` rows of column `1` and top `13` rows of column `8`) — leaving `393 / 528 = 0.744` surviving-letter cell coverage (`fraction_read_unit: "tokens"`) and placing vertical gaps in every sentence.

---

## 1. Unedited 24 × 22 Decryption (`decryption.txt`)

`?` marks both the `130`-letter interference gap and the `5` blotted/dotted characters on `042-1272` (`II??A` in `msgB1.txt`; `UTP?L` and `PHA??` before `LEOVS` in `msgB2.txt`), after correcting four scan-verified LLM misreads (`MEMMN -> MRMMN`, `JEACK -> JNACK`, `LSOKA -> LSOEA`, `CUCHE -> CUCNE`):

```text
prodnom??nodi?de?i??qvos
emqchet??esto?pi?y??chko
vyeuzki??olpi?tq?o??sych
trichet??rtid?ui?a??edni
eodnogo??uima?hi?o??eodi
nchetve??qiui?ol?o??diui
madlino??dvap?lo?i??ido?
rechgui??zamk?ma?n??hra?
merovod??midv?ri?k??ucha
miplotn??iste?ka?i??alid
nymikru??ymid?sh?a??mozo
tkiplot??chny?ot?c??oryd
oivhchp??ovin?if?n??vves
omrazn??jelez?ir?b??ochn
yon?pil?nikil?ch?y??reug
o?q?yep?atqdo?he?t??iuim
o?dliat?chkip?ls?o??yias
n?teien?kolic?es?v??slov
i?sopla?yisro?id?s??vkis
t?pvvid?sroch?os?i??osim
p?islat?predl?je?i??obra
z?amisp?sialq?ym?u??erom
```

---

## 2. Strict Cell-Aligned Row-by-Row Reconstruction Across the Seven Gap-Touched Columns

Continuing from `voikov1921` (`... стамески плоские ... полукруглые от пол до одного дюйма зпт прод след`), every non-space character inside `[...]` below corresponds **1-for-1** to a `?` cell in `decryption.txt` (with `.` for an unforced `?` cell), `(a->b)` marks a single-cell radio/copying slip where `decryption.txt` has `a`, and `|` marks row wraps across the `24`-cell rows; editorial English sense glosses follow in italics:

- **Rows 1–8 (opening number reference `1984` and narrow, medium, and wide bow saws):**
  - `prod nom[er] n odi[n] de[v]i[at]q vos | emq chet[yr]e sto[p] pi[l]y [lu]chko | vye uzki[e .]ol pi[.]tq [.]o[..]sych | tri chet[ve]rti d[i]ui[m]a [sr]edni | e odnogo [di]uima [s]hi[r]o[ki]e odi | n chetve[rt]q iui [p]ol[t]o[ra] diui | ma dlino[iu] dva p[o]lo[v]i[no]i do [t] | rech (g->d)ui[..] zamk[i] ma[.]n[..]h ra[z]`
  - *“[Continuation] [No.] (x/n) [one] [nine] eight [four], [stop]; [bow saws]: [narrow], [...] three-[quarters] of an [inch]; [medium], of one [inch]; [wide], one (and a) [quarter] (`iui` unparsed) [one and a half] inches, in [length] two (and a) [half] (clerk omitting `s`, as in `voikov1921` ll. 3, 9) to [three] [inches?]; [locks] [...] of [...] [sizes]”*
- **Rows 9–11 (locks with keys, carpenters' items with walls and round shackles):**
  - `merov od[ni]mi dv[.]ri[.] k[li]ucha | mi plotn[..]i s te[n]ka[m]i [..]alid | nymi kru[gl]ymi d[u]sh[k]a[mi] mo(z->l)o`
  - *“(of) [... sizes] with [one] (`dv[.]ri[.]` — two single-cell gaps; *two/three* would require telegraphic abbreviation) [keys]; [carpenters' ...] with [walls] (`стенками`), [... solid?] [round] [shackles]; [hammers]”*
- **Rows 12–14 (carpenters' hammers and plane irons):**
  - `tki plot[ni]chny[e] ot [p](c->o)[lt]ory d | o (i->d)v(h->u)ch p[ol]ovin[o]i f[u]n[to]v ves | om razn[ye] jelez[k]i r[u]b[an]ochn`
  - *“(hammers,) [carpenters'], from [one and a half] to [two] (and a) [half] [pounds] in weight; [assorted] [plane irons] (`железки рубаночные`)”*
- **Rows 15–17 (smooth triangular saw files):**
  - `(y->e) o n[a]pil[q]niki l[i]ch[n]y[e t]reug | o[l]q[n]ye p[i]atq do [s]he[s]t[i d]iuim | o[v] dlia t[o]chki p[i]l s[t]o[p v]yias`
  - *“[smooth] [triangular] [files], [five] to [six] [inches], for [sharpening] [saws], [stop]; [ascertain]”*
- **Rows 18–22 (urgent request for prices, terms, and samples by special courier):**
  - `n[i]te (i->z)en[y] kolic[h]es[t]v[o u]slov | i[i] s opla[t]y i sro[k]i d[o]s[ta]vki s | t[o]p v vid[u] sroch[n]os[t]i [pr]osim | p[r]islat[q] predl[o]je[n]i[e s] obra | z[z]ami sp[e]sialq[n]ym [k]u[rq]erom`
  - *“(ascertain) [prices], [quantity], [terms] (`s` separator/slip before `opla[t]y`) of [payment], and [delivery] [deadlines], [stop]. In [view] of [urgency] [we ask] (you) [to send] (an) [offer with] [samples] by [special] [courier].”*

---

## Transcription doubts

- `MRMMN` (`msgB1.txt`, frame `042-1272`, cipher line 2 group 9) - read: `MRMMN`; checked: image, decode, transcription; misread as `MEMMN` on Nov 2, whereas the enlarged scan shows `R` as the second letter (`MRMMN`), giving `[t]rech` at row 8 col 0.
- `II??A` (`msgB1.txt`, frame `042-1272`, cipher line 3 group 2) - read: `II??A`; checked: image, decode, transcription; two overstruck/blotted characters on the carbon sheet, kept open as `??`.
- `JNACK`, `LSOEA`, `CUCNE` (`msgB2.txt`, frame `042-1272`, post-gap line 1 group 1, line 2 group 9, line 3 group 8) - read: `JNACK`, `LSOEA`, `CUCNE`; checked: image, decode, transcription; misread as `JEACK`, `LSOKA`, and `CUCHE` on Nov 2, whereas the enlarged scan supports `N`, `E`, and `N` (with `N` fused to `E` in `CUCNE`), giving `n[a]pil[q]niki` (row 15 col 8), `predl[o]je[n]i[e s]` (row 21 col 10), and `odnogo` (row 5 col 3).
- `UTP?L` and `PHA??` before `LEOVS` (`msgB2.txt`, frame `042-1272`, post-gap line 3 groups 1 and 10) - read: `UTP?L` and `PHA??`; checked: image, decode, transcription; `UTP.L` carries a literal dot for one lost letter, and the two blotted character positions before `LEOVS` are kept open as `??`.

## Remaining gaps

- 130-letter radio-interference gap (`.....interference......` between `YKIMO` and `JNACK`, removing 5 columns completely [`16, 13, 7, 18, 19`] and 2 columns partially [`col 1` rows 16–22, `col 8` rows 1–13]) plus 5 blotted/dotted characters on `042-1272` - blocker: illegible; lost in radio reception at Constantinople in June 1921, with no second copy of `01135-35283` on M316 rolls 40–48
