# Arkivportalen (Norway) harness sweep (30 Nov 2026)

The first run of the lead-hunting harness (`research/harness/PLAN.md`, MVP: harvest → rules → triage → dedup →
rank). It was run by the main session (Claude Opus 5.5) for Daniel Bourdeau. Triage was done by Claude Haiku 5.5 and
the ranking by Claude Sonnet 5.5. No page images were opened, so no row has `seen: image`, and `candidates.json` is
not written yet (stage 6).

**This archive was already swept on 2 Nov 2026** (`sweep_2026-11_malta_nordic_baltic`: the same API, 36 terms,
6,405 units, "all 20th-century administration"). `COVERAGE.md` still lists Norway as never swept, and the planning
check searched for the wrong host names (`arkivverket`, `digitalarkivet`), so the run went ahead. What this run adds
over the 2 Nov sweep:
- **Peter Schwaue (Peder Svave?), letter of 1548**, "Original i chifre" in Danske Kongers Historie fasc. 22 (Danish
  Rigsarkivet), copy in Riksarkivet `AV/RA-EA-5965/F28/L0024/0006`
  ([record](https://www.arkivportalen.no/entity/f55df296-3c7a-4f74-bc4a-02868083fd86)). It is not in the repo
  (`known.py` on Schwaue, Svave, Swave, Schwave: no hits) and not on DECODE (`decode_search.py`: 0). The 2 Nov sweep
  missed it: the word is "chifre", which only the wildcard `chif*` reaches, and that sweep kept only units starting in
  1945 or earlier with a cipher word.
- A tiered list of 1916–45 cipher-telegram series. The 2 Nov sweep called all of them administration; the ranking
  separates the units that name the messages themselves (tier A, 38) from manuals and courses (tier C, 92).
- 38 key and code-book units (`key_lead`).

## Route

`GET https://www.arkivportalen.no/api/search?text=<term>&from=<n>&size=100` (JSON, no key, curl). Wildcards (`chif*`)
and quoted phrases (`"hemmelig skrift"`) work; unquoted `hemmelig skrift` ORs the words (68,822 hits).
`GET /api/entity/<urn>` returns one unit with its period, and gives undated folders the dates of their parents.
Record page: `/entity/<urn>`. In all, 245 requests were made at about one every 2 s: 12 search pages and 233 parent
look-ups. There was no block.

## Terms and hits

`chif*` 931, `kodebok` 52, `"hemmelig skrift"` 39, `kodebøker` 33, `dechif*` 7, `sifferskrift` 7, `ciffer` 6,
`ziffer*` 3, `kodetelegram` 2, `cifr*` 1, `"hemmelige skrift"` 0, `lønskrift` 0 (`card.json`). The first count run of
38 unwildcarded spellings is in `funnel_v1.json`'s card.

## Funnel

| Stage | Who | In | Out |
|---|---|---|---|
| harvest | `adapters/arkivportalen.py` | 12 terms | 1,073 distinct units |
| rules | `funnel.py` | 1,073 | 843 dropped as starting after 1950 (116 of them dated only through a parent) → 230 |
| triage | Haiku, 6 batches | 230 | 166 keep, 38 key, 26 drop |
| dedup | `known.py` corpus | 166 | 2 known (the Anker 1811 and 1814 units = `targets/anker1814`), 164 new |
| rank | Sonnet, one batch | 164 | A 38, B 34, C 92 |

`review.md` lists every kept unit by tier, every key lead, and every triage drop. The 26 triage drops were read by hand
(Opus), and none was a false drop: arithmetic books ("Cifferbog"), a company name, paragraph numbers ("Ziffer"),
research and product coding books, and courses.

## Lessons for the harness (applied)

1. **Dates of parents.** The first triage (`funnel_v1.json`, Haiku) kept 257 of 334, most of them undated Home Guard
   "crypto security" folders from 1975–2003. The folders are undated, but their boxes and series are not. Inheriting
   the nearest dated parent's period (`enrich()`) dropped 116 more units in code before any model saw them, and 91 of
   those had been Haiku "keeps". Rules in code beat a cheap model on what the metadata already says.
2. **Haiku is a recall filter, not a ranker.** With "when in doubt, keep" it made no false drops but kept 72% of
   pre-1950 units. A Sonnet ranking pass on the survivors (about 90k tokens for 164 units) produced a usable order.
3. **Dedup by path needs the variants.** Notes cite `RA-EA-5938` and `F/Fc/L0216/0009` apart, without the `AV/`
   prefix, so the first dedup missed `targets/anker1814`. It now matches the full path, the path without the
   institution, or the fonds id and the tail in the same file, and it no longer counts the sweep's own files.
   Name-level dedup still needs a model to pull names from the titles.
4. **The planner must check prior sweeps by API host and portal name**, not only by the institution's name, and must
   not trust `COVERAGE.md`'s "Never swept" table alone.

## Stages 4–7 (run the same day)

Seven rows went through prior art (Haiku), leaf (Sonnet), vet (Sonnet) and skeptic (Opus), using the saved workflow
`.claude/skills/sweep/workflows/stages.js`: n931 Schwaue 1548, n911 Andvord 1921, n30 Washington 1939–40, n1038
Vichy 1940, n13 Wedel Jarlsberg 1905–06, n3 the Milorg station "Chiff Chaff" 1944–45, and n858 the Bern legation
1941–59. Each agent's output is in `stages/<stage>/<n>.json`; run 1's are in `stages_run1/`.

- All seven are leads, **not vetted**: none is digitised. `candidates.json` holds their BRIEF rows; `vetting.json`
  holds the blockers, and `funnel.py check` prints `result: pass`.
- Nothing was found to read or duplicate any of them. Tomokiyo, DECODE and `known.py` gave nothing for any row.
- The vetter wrote `open` for n3 and n858 from the archive's description, and the Opus skeptic refuted both. n3's
  "Telegramutskrifter" are the station's own printouts, and the matching Milorg district units hold handwritten
  clear copies. n858 is one subject folder among ordinary correspondence, and nothing shows that ciphertext
  survives in it. `vet.md` now stops such opens itself.
- Schwaue 1548: the blocker is still the editions. Danske Kancelliregistranter 1535–1550 (digitised at the Royal
  Danish Library) was not opened at 1548, and the original in Danske Kongers Historie fasc. 22 has not been traced
  on Daisy.

## What is left

- **Schwaue 1548:** find the original in Danske Kongers Historie fasc. 22 on Daisy (rigsarkivet.dk), identify the
  writer (Peder Svave, Danish chancellor, d. 1552?), and look for a printed edition (Danske Kancelliregistranter, the
  Danish diplomatarium). Then write the `candidates.json` row.
- Tier A series (WWI legation telegrams 1916–21, Washington 1939–40, Vichy 1940, the exile government's
  Chifferkorrespondanse 1941–45, Chiffermeldinger 1944–45): none is digitised, and wartime ministry files of this kind
  usually hold the clear decrypts. Each needs the Riksarkivet reading room or a scan order to tell ciphertext from
  decrypt. They are recorded here, not rowed.
- Key leads (38): to be checked against the tier A series as possible keys.
- `COVERAGE.md`: the Norway row should say that Arkivportalen was swept on 2 Nov and 30 Nov 2026.
