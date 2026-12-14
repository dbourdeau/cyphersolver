# Thomas Funck, Hans Perman & H. G. von Müllern (Constantinople ↔ Bender, Aug–Sept 1711): a Boustrophedon Swedish Chancery Nomenclator (`Riksarkivet 40006064/65/68/70`)

## 1. Archival Sources (Four Linked Riksarkivet Volumes, Three Senders, One Shared 1711 Key)

During the Pruth crisis (August–September 1711), while Charles XII remained at Bender and pressed to topple the Grand Vizier after the Treaty of the Pruth, his diplomats in Constantinople (**Thomas Funck**, envoy extraordinaire, and **Hans Perman**, legation secretary) and Court Chancellor **Henrik Gustaf von Müllern** at Bender communicated in a single shared Swedish cipher spanning four *Diplomatica Turcica* volumes (all Public Domain Mark):

1. **Hans Perman (`40006070`)** — *SE/RA/2119/2119.1/I/7/16* (1711–1714): images `0020`, `0033` (15 Sept 1711), `0039` (15 Sept 1711), `0045` (15 Sept 1711), `0071` (18/28 Sept 1711), `0077` — training.
2. **Thomas Funck (`40006064`)** — *SE/RA/2119/2119.1/I/6/9*: image `0335R` — training.
3. **H. G. von Müllern (`40006068`)** — *SE/RA/2119/2119.1/I/6/13*: image `0070R` (20 Aug 1711, Bender → Constantinople) — training.
4. **Thomas Funck (`40006065`)** — *SE/RA/2119/2119.1/I/6/10* (1711–1713): images `0058`, `0066` (training), and **`0070L–0070R`** (strictly held out as the untouched blind RFC 3161 test!).

This 1711 Constantinople–Bender key is distinct from the later `targets/bender1712` key (`bender1712`: `366=at, 764=och`; here: `290=at, 664=och, 746=till, 891=StorVizier`), though it descends from the same Swedish Chancery design family.

---

## 2. Full Boustrophedon Architecture (Recovered Strictly from 1,159 Training Tokens)

Soft Forward-Backward Semi-Markov EM over the 72 clean glossed training blocks (`1,159` tokens, strictly excluding `40006065 0070L–0070R`) uncovered a remarkably systematic **boustrophedon (alternating reverse/forward alphabetical)** Swedish cipher across letters, syllables, endings, and vocabulary:

| Code range | Direction | Content | Selected recovered entries |
|---|---|---|---|
| **`16–52`** | **Reversed (`w → a`)** | Single letters & digraphs | `16=v, 17=w, 18=u, 19=tt, 20=t, 22=st, 26=s, 27=r, 28=sk, 31=p, 32=ö, 33=o, 34=n, 35=m, 36=l, 38=i, 39=h, 40=g, 43=f, 44=e, 45=d, 47=ch, 48=c, 50=å, 51=ä, 52=a` |
| **`53–91`** | **Forward (`a → y`)** | Homophonic single letters & digraphs | `53=a, 54=ä, 55=å, 56=b, 58=ch, 60=d, 61=e, 62=f, 63=ff, 65=g, 67=i, 68=k, 69=l, 70=m, 71=n, 72=o, 73=ö, 74=p, 78=r, 79=s, 80=sk, 81=sp, 83=st, 85=t, 86=tt, 88=w, 91=y` |
| **`96–146`** | **Reversed (`ne → ba`)** | Swedish CV syllables | `96=ne, 97=na, 99=mo, 100=mi, 101=me, 102=ma, 104=lo, 106=le, 107=la, 109=ko, 111=ke, 112=ka, 115=je, 120=he, 121=ha, 122=gu, 125=ge, 126=ga, 127=fun, 131=fa, 135=de, 136=da, 144=bij, 145=be, 146=ba` |
| **`147–180`** | **Forward (`pa → wo`)** | Swedish CV syllables | `147=pa, 150=po, 152=ra, 153=re, 154=ri, 159=si, 172=ta, 173=te, 174=ti, 179=wij, 180=wo` |
| **`182–195`** | **Ascending** | Numerals | `182=en, 183=et, 187=femb, 189=sju (7), 191=nijo, 195=tretton` (+ `225=tusend`) |
| **`197–261`** | **Rev / Fwd** | Common Swedish endings | `197–212` rev: `gen, era, er, ar, en, else, dig, det, des, den, de, dan`; `241–261` fwd: `het, heter, ig, ing, lig, sion, tit, wer` |
| **`266–762`** | **Alternating Boustrophedon** | Core Swedish vocabulary | `266–295` fwd (`af..är`), `402–529` fwd (`berät..gif`), `530–571` **rev** (`han..her`), `580–631` fwd (`H.K.M:t..punct`), `644–669` **rev** (`på..något`), `676–719` fwd (`ratific..skull`), `722–762` **rev** (`will..snart`) |
| **`867–891`** | **Nomenclator** | Ottoman / Bender names | `867=turk, 884=Bender, 889=Sultan, 891=StorVizier` |

---

## 3. Pre-Registered DigiCert RFC 3161 Blind Holdout (`40006065 0070L–0070R`)

- **Dual blind transcription** (`blind_reader_A_0070.txt`, `blind_reader_B_0070.txt`): two isolated AI vision sessions transcribed only the dot-separated numbers of Thomas Funck's untouched 1711 dispatch `0070L–0070R` (18 runs, 305 tokens), achieving **301 / 305 (98.69%)** exact token agreement (the 4 diffs — two at the tight binding gutter — were adjudicated visually at 4× zoom on the full spread).
- **Pre-registration:** `PROTOCOL_v1.json`, `key_v1.tsv` (242 empirical entries), `holdout_0070.txt`, and `holdout_reference_0070.txt` were frozen in `MANIFEST_v1.sha256`, stamped with DigiCert RFC 3161 (`2026-12-13T18:58:41Z`), committed (`6bc9ac05e88`), and pushed to GitHub **before** running `tools/holdout/measure.py`.
- **Measured result (`verification/RESULT_v1.json` — preserved unmodified):**
  - **Coverage:** **`0.9016` (275 / 305 tokens)**
  - **Char score (`measure.py`):** **`0.6845`** vs 200 shuffled controls (best `0.2797`, mean `0.1689 ± 0.0412`, **`z = +12.52`**, **`0/200`**, `p <= 0.005`).
  - **Verdict against pre-registered `0.75` bar:** **`NOT VALIDATED`** (kept honestly as measured; 30/305 tokens = 26 unique vocabulary/name codes had not appeared in the 1,159-token training sample, e.g. `823=Muscovit`, `808=Pommern`, `742=Troupper`, `604=march`, `588=land`, `589=länder`, `446=Eders`, `668=några`, `725=wår`, `539=intet`).

### Three Paleographic & Chancery Discoveries from the Blind Decode of `0070L`
1. **RUN_07 (Line 12a):** The paleographically obscure contemporary gloss word (*"utan [?åfhalpen] falla"*) decodes cleanly from the cipher as **`utan åtalan falla`** (*"attack without challenge/objection"*).
2. **RUN_09 (Line 13b):** Where the contemporary gloss reads *"de Provinser"*, the cipher literally spells **`de swenske`** (`45.61.26.88.61.34.80.61` = `d-e-s-w-e-n-s-k-e`, in *"åtminstone de swenske, om intet sielfwe Ottomanniske Troupperne"*) — exposing a 1711 chancery reading slip/substitution.
3. **RUN_10 (Lines 14–15a):** The ink-blotted word after *"detta"* decodes unambiguously as **`detta alt`** (`207 276`).

---

## 4. Verification Commands

```bash
python targets/funck_perman1711/verify_replay.py
python tools/holdout/check.py funck_perman1711
python docs/_check_profile.py funck_perman1711
```


## Word-Level Sense Reading & Human Check Disclosure

- **Word-level sense reading (`0070L–0070R`):** While frozen-key token coverage is `275 / 305` (`90.16%`), strict word-level sense reading (cipher words decoding cleanly without holes or single-letter slips) is **65 / 104 words (`62.5%`)**.
- **AI transcription & RFC 3161 scope:** All transcriptions were performed by AI vision sessions; no person has yet compared individual cipher digits against the Riksarkivet scans. The DigiCert RFC 3161 stamp proves the frozen files existed unchanged prior to `measure.py`, not human image verification. See `NOTES.md` for full doubts, gaps, and escalation.
