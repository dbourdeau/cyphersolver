# `noetzlin1900_1903` — Catalogue `10764`, `10773–10775` + 1901 `CLAVE.` (`CDLIV.2a.1901.11.24246`)

Status: **decoded in part, not read.** The contemporary 1908 decode-list key from [`targets/noetzlin1907/key_1908.tsv`](../key_1908.tsv) (`2,857` normalized entries, SHA-256 `eb8c7c01099a916ffbe38621447312e399059cfff1a2114d7001380fdb09b594`) is applied to four earlier Noetzlin–Limantour telegrams (1900 and 1903) and cross-checked against the 29 Nov 1901 `CLAVE.` sheet (`CDLIV.2a.1901.11.24246`).

- **No copyrighted images included:** No CEHM-Carso scans (PNG/JPG/PDF) are committed here. Source image SHA-256 hashes are recorded below and in `noetzlin_1900_1903_verified.json` for independent verification.
- **License:** All files in `targets/noetzlin1907/telegrams_1900_1903/` (submitted as `targets/noetzlin1900_1903/`, PR #2961) (`README.md`, `noetzlin_1900_1903_verified.json`, `replay_noetzlin_1900_1903.py`, `SHA256SUMS`) are released under this repository's **MIT License** (`LICENSE`).
- **Relation to `targets/noetzlin1907/`:** Submitted as a separate folder `targets/noetzlin1900_1903/` (PR #2961, issue #2944); the maintainers folded it into `targets/noetzlin1907/telegrams_1900_1903/` at the merge (review round 20, 21 Dec 2026), because these telegrams are read with the same key (one key, one entry). The replay's default key path was changed to `../key_1908.tsv` and SHA256SUMS refreshed for the two edited files.

## Attribution & Key Limits

- **Primary archive:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), open online viewer.
- **Reference key:** `targets/noetzlin1907/key_1908.tsv` and `targets/noetzlin1907/lists_1908_raw.tsv` (contemporary 1908 decode lists transcribed by Brice Dudout with Claude agents).
- **Important limit of `key_1908.tsv`:** As documented in `targets/noetzlin1907/NOTES.md` and the review on `#2944`, `key_1908.tsv` was AI-transcribed without human review; on a 10% sample read blind by a second reader, clear values matched identically for `0.799` of found code words. Furthermore, five stem roots used below (**`foliace`**, **`declorera`**, **`debrutir`**, **`rancidites`**, **`chevale`**) each rest on a **single attestation** in the 1908 lists. Throughout this folder, `"exact"` means **"matches `key_1908.tsv`"**, not `"confirmed"`.

## Headline Metric (Code-Only) & Full Token Accounting

Plain French words passed in clear do not support the key. Leading with **non-plain code-word overlap only**:

- **Unique non-plain exact code types:** **`19 / 38`** (`22 / 54` non-plain code tokens, excluding plain French and clear-French pass-through).
  - Exact binomial tail (`k = 19`, `n = 38`):
    - Code-bearing key entries (`1,586`): `p_10k = 1.030e-06`, `p_50k = 6.628e-19`.
    - Non-plain key entries (`1,782`): `p_10k = 6.218e-06`, `p_50k = 5.638e-18`.
    - Full-key conservative (`2,857`): `p_10k = 4.256e-03`, `p_50k = 2.953e-14`.

Full breakdown across all **`N = 54`** body tokens (reclassifying `ne` as clear French because its `key_1908.tsv` row hits the misaligned multi-word line `"Ne peus encore vous"` with no standalone `ne` entry):

| Category | Count | Share | Notes |
|---|---:|---:|---|
| Exact `key_1908.tsv` non-plain (`code`/`code+multi`/`multi`) | **`22`** | `40.7%` | `19` unique code types of `38` unique non-plain types |
| Exact `key_1908.tsv` plain (`plain`/`multi+plain`) | `8` | `14.8%` | `avec`, `vous`, `doit`, `depasser`, `que`, `peu`, `si`, `donner` *(do not support the key)* |
| **Exact `key_1908.tsv` subtotal** | **`30`** | `55.6%` | *(`31/54` prior to reclassifying `ne`)* |
| Clear-French pass-through | `5` | `9.3%` | `discuter`, `eux`, `librement`, `intention` (`dagobert=intention` in raw 1908), `ne` *(misaligned `Ne peus encore vous` in `key_1908.tsv`)* |
| **Strict exact + clear subtotal** | **`35`** | `64.8%` | |
| Stem matches (`key_1908.tsv` root + French suffix) | `7` | `13.0%` | `Foliaces`, `declorees`, `debrutiez`, `rancidite`, `Tissez`, `Stridais`, `chevaliez` *(5 rest on single 1908 attestations)* |
| 1-pair metathesis copy-slip | `1` | `1.9%` | `carapacon` ↔ `caparacon = dividende` (`p↔r` transposition across `a`) |
| **Total matching/attested (incl. stem + slip)** | **`43`** | `79.6%` | |
| Open / unresolved | `11` | `20.4%` | Incl. `ours`, `ovine` (bracketed), and `halali` (kept open) |

### Per-Telegram Breakdown

| Cat # | Date | Shelfmark | N | Exact Code | Exact Plain | Clear FR | Stem | Slip | Open | Total Matching |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `10764` | 25 Sept 1900 | `CDLIV.2a.1900.8.17322` | 17 | 8 | 1 | 2 | 3 | 0 | 3 | 14/17 (`82.4%`) |
| `10773` | 15 Dec 1903 | `CDLIV.2a.1903.11.129` | 5 | 1 | 1 | 0 | 1 | 0 | 2 | 3/5 (`60.0%`) |
| `10774` | 17 Dec 1903 | `CDLIV.2a.1903.11.130` | 20 | 8 | 5 | 1 | 1 | 0 | 5 | 15/20 (`75.0%`) |
| `10775` | 19 Dec 1903 | `CDLIV.2a.1903.11.131` | 12 | 5 | 1 | 2 | 2 | 1 | 1 | 11/12 (`91.7%`) |

## Decoded Readings (Matches Against `key_1908.tsv`, Not Read)

1. **`10764` (25 Sept 1900, `CDLIV.2a.1900.8.17322`, Limantour → Noetzlin, 72 Bd. Haussmann, Paris):**
   - Verbatim: `Foliaces grillees aiguille dynamite petrissent argile declorees fulminique ceinture. Boulingrin magdaleon debrutiez halali fulminique discuter avec eux.`
   - Decoded: `~ces personnes [Foliaces] intéressées, affaire [dynamite?] paraissent bien ~disposées [declorees] pour entente. [Boulingrin?] vous ~désigniez [debrutiez] [halali?] pour discuter avec eux.`
   - `halali` is kept **open**: although alphabetically adjacent to `halant/halee/haliez` (`jugeant/jugée/jugiez`), alphabetical interpolation failed pre-registered testing on the 1907 telegrams (`0.093` against a `0.85` bar, per `bdudout` on `#2944`), and the syntax after `désigniez … pour discuter avec eux` favors a noun/person rather than infinitive *juger*.
2. **`10773` (15 Dec 1903, `CDLIV.2a.1903.11.129`, Absalon → Noetzlin, Haussmann 73, Paris):**
   - Verbatim: `Verdissez vous accoler beable rancidite`
   - Decoded: `Veuillez vous [accoler?] [beable?] ~action B. N. [rancidite].`
3. **`10774` (17 Dec 1903, `CDLIV.2a.1903.11.130`, Limantour → Noetzlin, 73 Haussmann, Paris):**
   - Verbatim: `Espingole feerie elevation caparacon Clane duram ganelon ne doit depasser que peu ours cerveau gerbage ovine Tissez si decagez empan.`
   - Decoded: `motif opération [elevation?] dividende [Clane?] limite prix ne doit dépasser que peu [500 <= ours < 800] et une quantité actions [800 < ovine < 7,500] ~télégraphiez [Tissez] si décidez [empan?].`
   - Number anchors in `key_1908.tsv`: `oscar=90`, `ostensoir=150`, `ouistiti=500` (p. 45), `oustiti=500` (p. 0269, likely missing-`i` spelling variant of `ouistiti`), `outrage=800` (p. 0246), `paganini=7,500` (p. 0074). This brackets `ours ∈ [500, 800)` and `ovine ∈ (800, 7,500)` assuming monotonicity in that block.
4. **`10775` (19 Dec 1903, `CDLIV.2a.1903.11.131`, unsigned → Noetzlin, Paris):**
   - Verbatim: `Agrafez librement jonquille ganelon cerveau gerbages Stridais chevaliez intention donner carapacon pekin`
   - Decoded: `Agissez librement au sujet de prix et quantités. ~supposais [Stridais] ~connaissiez [chevaliez] intention donner ~dividende [carapacon ~ caparacon] [pekin?].`
   - Later (issue #4567, 27 Dec 2026): `pekin` = 20 %, worked out from `pekin pauvresse` = 21 % of January 1904; full reading in [reading_10775.md](reading_10775.md).
   - `carapacon` is a 1-pair metathesis (`p↔r` transposition across `a`) of `caparacon = dividende` (used in `10774` two days earlier).

## 1901 `CLAVE.` Cross-Check (`CDLIV.2a.1901.11.24246`, 29 Nov 1901)

`9/10` entries match `key_1908.tsv` exactly, plus `1/10` 1-character typist slip (`Cloitzage` typed with purple `z` for `r` → `cloitrage = hier×1`, p. `0294` in `key_1908.tsv` and `lists_1908_raw.tsv`) = **`10/10`**. This addresses the unread 1901 decoder gap noted in `targets/noetzlin1907/NOTES.md` and is consistent with continuous use of the same codebook from 1900 through 1908.

## Source Image SHA-256 Hashes (Not Redistributed)

| Catalogue / Ref | Shelfmark | SHA-256 | Bytes |
|---|---|---|---:|
| `10764` | `CEHM-Carso, CDLIV.2a.1900.8.17322` | `39dc27208415ae0e148077bbfd963666a58ab57d2a85f16779eccf90373b71a2` | 1,252,096 |
| `10773` | `CEHM-Carso, CDLIV.2a.1903.11.129` | `33401848b77bbd942eed6a8c0503ec3ff00d07a99418f23931f39d5018ec5c7b` | 848,378 |
| `10774` | `CEHM-Carso, CDLIV.2a.1903.11.130` | `cc6cf7d978cc3f9f78b5933f314ee7f455294f2f5d14d620362b1afc6d015423` | 1,045,483 |
| `10775` | `CEHM-Carso, CDLIV.2a.1903.11.131` | `6862f638e3e83fdb70056e85c6d6c4517db72a2af91a10f59efc9bbd84ec0397` | 582,363 |
| `24246` | `CEHM-Carso, CDLIV.2a.1901.11.24246` | `19863ff8e5d0b8b31da8886f45b043d783fc36a737a2bd0a8227be41f04f6531` | 1,283,475 |

## Replay

From the repository root (standard library only, defaults to `../key_1908.tsv`):

```bash
python3 targets/noetzlin1907/telegrams_1900_1903/replay_noetzlin_1900_1903.py
```

Or from inside `targets/noetzlin1907/telegrams_1900_1903/`:

```bash
python3 replay_noetzlin_1900_1903.py
```
