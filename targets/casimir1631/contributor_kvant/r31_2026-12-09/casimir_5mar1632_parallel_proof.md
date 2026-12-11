# Frozen-Key Proof on Johan Casimir's 5 March 1632 Parallel Copies (`R0002222_00162–00169`) — Issue #1574 (`targets/casimir1631`)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## 1. Archival Structure of the 5 March 1632 Dispatch (`R0002222_00162–00169`)
Inspection of all eight openings reveals **two complete copies of the exact same 5 March 1632 dispatch**, enciphered under **two different cipher systems**:
- **Copy 1 — Bare Original (`00162–00165`, fols. 160–163):** Un-glossed **2/3/4-digit polyphonic nomenclator** (`00163–00164`, exact same system as `#5436, #5437, #5392, #5348, #5349` — sharing `24–82` letter codes and 3/4-digit nomenclator codes such as `1537`, `884`, `885`, `1206`, `500`, `749`, `1108`).
- **Copy 2 — Glossed Doublet (`00166–00169`, fols. 164–167, headed `Doublet 5 Martij 632.`):** Purely **2-digit homophonic letter cipher** (`12–83`, no 3/4-digit codes) carrying **extensive contemporary German interlinear glosses** on `00166R` (`L38–42`), `00167L–R`, and `00168L–R`.

Because both copies encode the same German text nearly verbatim, Copy 2's contemporary glosses provide **independent external ground truth** to test our frozen Zenodo v1 polyphonic table (`casimir_1631_1632_poly` & `casimir_1631_1632_nom` from `10.5281/zenodo.25003755`) directly on Copy 1 (`00163L`).

## 2. Frozen-Key Test Result (`casimir_5mar1632_frozen_test.tsv`)
Testing the **untouched, frozen Zenodo v1 key** on 32 directly aligned words (88 letter tokens + 14 nomenclator tokens) from `00163L` against Copy 2's contemporary German glosses (`00166R–00167L`):
- **Letter coverage:** **88 / 88 (`100.0%`)** of aligned letter tokens are present in the frozen table.
- **Exact letter match:** **84 / 88 (`95.5%`)** match the contemporary German gloss under the frozen table!
- **Independent proof of genuine polyphony** (the exact pairings questioned in Round 29 occur side-by-side in consecutive words on `00163L`):
  - **`27 = {a, h}`** -> `27.27.38.29.32` = **`h a u b t`** (`00163L L11`, glossed *haubt* on `00167L L08` — literally `27.27 = ha`!)
  - **`30 = {i, r}`** -> `61.30.36` = **`d i e`** (`00163L L10`) and `61.36.30.32` = **`d e r o`** (`00163L L11`, consecutive words!)
  - **`32 = {o, t}`** -> `61.36.30.32` = **`d e r o`** and `27.27.38.29.32` = **`h a u b t`** (consecutive words!)
  - **`38 = {f, u, v}`** -> `27.27.38.29.32` = **`h a u b t`**, `38.36.29.64.61` = **`f e i n d`**, `36.38.50.64.28.36.52.30.45.42.27.36` = **`e v a n g e l i s c h e`** (`00163L L16`!)
  - **`50 = {a, d}`** -> `50.50.55` = **`d a s`** (`00163L L14`, literally `50.50 = da`!) and `50.52.52.36` = **`a l l e`** (`00163L L12`)
  - **`52 = {a, l}`** -> `36.82.52.64.28.73.52.35.55.42.27.36` = **`e v a n g e l i s c h e`** (`00163L L10`, `52` = both `a` and `l` in the same word!)
- **Nomenclator confirmations & new contemporary-glossed values from Copy 1 <-> Copy 2:**
  - Confirmed frozen values: **`1537 = zu`** (6/6 occurrences on `00163L`!), **`885 = König`** (frozen v1: *Sa Majesté / le Roy*).
  - Newly confirmed from Copy 2 glosses: **`500 = Franckreich`**, **`749 = Haus`**, **`839 = König`**, **`1108 = Österreich`**, **`1206 = Reich`** (refining frozen *Senat/Reichsrath*), **`1244 = Schweden`**.

This directly answers the Round 29 request for external evidence: Johan Casimir's 1631–1632 cipher is a **genuinely polyphonic system** (with the same 2-digit number systematically encoding two or three unrelated letters such as `27={a,h}`, `30={i,r}`, `32={o,t}`, `38={f,u,v}`, `50={a,d}`, `52={a,l}`), independently verified at **84/88 (95.5%)** on the unseen 5 March 1632 glossed doublet.
