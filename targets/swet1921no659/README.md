# Catalogue #6339 — Bilingual Soviet SWET Funkspruch Nr. 659 (16 July 1921, Order `052`, `w = 24`): Russian → German Mid-Message Switch (Mirov / Rusch via Kopp → Chicherin / Litvinov / Lozovsky)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#6339` (Cyphersolver, `D = 4, S = 2`)
- **Archive Witness:** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2, PDF p. 15` (sheet `154`, forwarding docket `L.567`), visually verified directly on the native scan (`3042×1600`) with zero sense edits
- **System:** Bilingual Soviet 1921 SWET — **24-column Order `052`** (`634` payload digits = `317` dinomes, absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`), switching mid-message at pair `246` right after the explicit Russian cue `"понемецки"` ("in German"):
  - Pairs `1–245` (`490` digits): frozen `targets/swet1921/key.tsv` (Russian)
  - Pairs `246–317` (`144` digits): frozen `targets/swet1921_latin/key.tsv` (German; identical under `extended_key.tsv`)
- **Prior-Art Disclosure (`first_break: false`):** David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#6339` and companion `#9107` with Russian English summaries noting `new 052 (6339+9107)`, together with the complete order (`new_orders.tsv`) and the literal output of the Russian part, not divided into words (`results/summary.json`), but no divided Russian reading and no pull request — and **marked the German tail as `(end garbled)`**. This package provides the first decipherment of the bilingual German tail, scan-direct verification on `660/2 p. 15`, full RU + DE external controls, and blind confirmation on `#9107`.
- **Completeness:** **62 / 70 bilingual cipher words verbatim (`88.57%`, `8` holes)** — **51 / 57 Russian (`89.47%`, `6` holes)** + **11 / 13 German (`84.62%`, `2` holes)**; `313 / 317` pairs mapped (`98.74%`).

## Recovered 24-Column Order `052` (`w = 24`, 0-based `block -> col`)

```text
[1, 9, 15, 19, 22, 21, 3, 0, 13, 16, 4, 10, 20, 5, 11, 14, 23, 17, 6, 2, 18, 12, 7, 8]
```

## Decrypted Bilingual Plaintext & English Translation

> **Part 1 — Russian (pairs 1–245):** *Чичерину, Литвинову. Самым решительным образом протестую против обращении Пятницкого ко мне по коминтерновским делам. Коминте[р]ном, как [второи] секретарь миссии, ничего общаго не имею. Их поручении исполнять не буду. Пусть адресуют Томасу. А[б]зац. Поляки не визируют без предвар [запроса] Варшавы русских паспортов не по с[л]ужебным делам. Ето тормозит работу. Необходимо принять меры снятию [сего] ограничения. Миров. По немецки:*
>
> **Part 2 — German (pairs 246–317):** *An Losowski. Internationaler Metallar[be]iterkongress [tagt] achten August in Luzern, Schweiz. Delegation senden. Rusch.*

> **English:** *"To Chicherin, Litvinov. I protest in the strongest possible terms against Piatnitsky's approaches to me on Comintern matters. With the Cominte[r]n, as [Second] Secretary of the Mission, I have nothing in common. I will not carry out their commissions. Let them address them to Thomas. [Paragraph.] The Poles will not issue visas for Russian passports on non-[official] business without prior [inquiry] to Warsaw. This hampers our work. It is necessary to take measures to lift [this] restriction. Mirov. In German: To Losowski [Solomon Lozovsky]. International Metal[workers'] Congress [convenes] eighth August in Lucerne, Switzerland. Send delegation. Rusch."*

## Zero-Leakage External Controls (`control_results.json`)

- **Full `#6339` (`317` pairs, `dvp.u32.gz`):** observed **`+0.468334`** (`0/276` 2-opt); Ctrl 1a `0/5,000` (**`z = +20.73`**); Ctrl 1b `0/5,000` (**`z = +20.91`**); Ctrl 2 (`20` SA refits `48 × 25,000`) `0/20` (**`z = +49.06`**).
- **Russian body (`#6339` pairs `1–245`, `dvp.u32.gz`):** observed **`+1.329563`** (`0/276` 2-opt); Ctrl 1a `0/5,000` (**`z = +25.13`**); Ctrl 1b `0/5,000` (**`z = +25.52`**).
- **German tail (`#6339` pairs `246–317`, `de-modern.o4.ns.npy` + `swet1921_latin/key.tsv`):** observed **`-2.540328`** (vs RU DVP `-2.403775` noise); Ctrl DE-1a `0/5,000` (**`z = +4.24`**); Ctrl DE-1b `0/5,000` (**`z = +4.68`**); Ctrl DE-1c key redeals `0/5,000` (**`z = +6.43`**).
- **Blind cross-check on companion `#9107` (`322` pairs, `dvp.u32.gz`):** observed **`+0.848012`** (`0/276` 2-opt); Ctrl 1a `0/5,000` (**`z = +24.45`**); Ctrl 1b `0/5,000` (**`z = +24.83`**).

## Standalone Verification

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```
