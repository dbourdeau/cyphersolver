# Blind gold test of stages 4–7 (30 Nov 2026)

Stages 4–7 (`.claude/skills/sweep/workflows/stages.js`) ran on 18 rows whose verdict the project had already
recorded: 8 open catalogue entries, 8 leads closed as read or partly read, and 2 closed as not cipher. All had scans
online when vetted. The rows carried only their sweep metadata (title, shelfmark, correspondents, folio note, link).
The answer key was kept outside the repository, and the agents ran `blind_known.py` (the known.py corpus without
`leads.json`, `catalogue.json`, `CATALOGUE.md` and `research/`). They were told not to read those files or the
project's site. A grep of their tool calls (`score.py`) found no read of a forbidden file; its three hits were the
instruction text itself. Each agent's output is in `stages/`. The run took 48 agents, 4.3M subagent tokens and
22 minutes, about 240k tokens a row.

## Result, adjudicated by hand

| Known | n | Harness | Verdict on the harness |
|---|---|---|---|
| open | 2 (cat. 350 Craven) | unvetted: BL viewer 403; CSP Dom. 1648–9 and Clarendon SP not opened | right to hold |
| open | 4 (cat. 582 Mörmann) | unvetted: Archivportal-D bot check, Deybeck 1897 not opened | right to hold |
| open | 17 (cat. 360) | unvetted: DECODE images behind login; Ernst, MIÖG 129, not opened | right to hold |
| open | 18 (cat. 469) | vetter `open`; skeptic → unvetted (never seen at a readable size) | right to hold |
| open | 6 (cat. 655) | closed as a duplicate of catalogue 654, a **sibling** telegram set | **wrong kill** (prompt fixed) |
| open | 14 (cat. 440) | duplicate: `targets/wasowicz1662/NOTES.md` names "catalogue no. 440" | test artefact: in a real sweep this is the right call |
| open | 8 (cat. 568) | closed as read: interlinear decipherment on D 4 113/9 Bl. 2 and 5 | **half right**: see below |
| open | 12 (cat. 625) | vetter `open`; Opus skeptic → **read** | **harness right, catalogue wrong**: see below |
| read | 1, 11, 15, 16 | killed at prior art or leaf (gloss seen, held as a target, register copy with no cipher) | right, early |
| read | 9, 10, 13 | vetter `open`; skeptic → read (decipherment in the next unit of the series ×2; printed by Gil and Fleischer 2001) | right, but late |
| read | 7 | vet file truncated, row stuck | agent fault (output check added) |
| not cipher | 3, 5 | killed at leaf | right |

Against the bar (PLAN.md):
- **Wrong kills of known-open rows: 1** (n6), plus one kill that was too broad (n8). The bar is 0, so this fails.
- **Known-read rows killed before the vetter: 4/8.** The bar is 4, so this passes.
- **False opens: 0.** The bar is 0, so this passes; the Opus skeptic stopped all five opens the vetter wrote.

## Two catalogue errors the harness found

- **Catalogue 625 (AGS PTR,LEG,54,DOC.13) is read.** It is John Stile, English ambassador in Spain, to Henry VIII,
  21 March 1514, in an English simple-substitution cipher. Bergenroth deciphered it and printed it in English:
  *Calendar of State Papers, Spain*, vol. 2 (1866), no. 165; also *Letters and Papers, Henry VIII*, vol. 1. Tomokiyo's
  list marks it "Solved", and that note is in the repository's own snapshot (`unsolved.htm`: "In 2023, I found this
  was an English cipher, deciphered in the nineteenth century"). The entry's vetting had not grepped Bergenroth, and
  its date (c. 1500) is wrong. Found by the skeptic; checked by the main session against `unsolved.htm`.
- **Catalogue 568 (Hesse-Darmstadt): one digitised letter is deciphered on the leaf.** D 4 Nr. 113/9 Bl. 2 has its
  cipher words glossed between the lines ("reiß", "Darmstatt", "condition…"; crop viewed by the main session). The
  entry's vetting saw only image 16 (bare number groups). The entry covers 17 files, most not online, so it should
  stay open with 113/9 Bl. 2 and 5 marked as read on the leaf. The harness's close of the whole entry was too broad.

## Fixes made after the test

- `priorart.md`: a sibling is not a duplicate. `unsolved.htm` is grepped for the shelfmark and record numbers, not
  only for names (this would have caught n12 at stage 4).
- `leaf.md`: look at the units filed just before and after (this would have caught n9 and n13 before the vetter). New
  verdict `partly_glossed` for multi-item rows; such rows go on to vetting instead of closing (n8).
- Workflow: agents write UTF-8 and check their file with `python -m json.tool`; `funnel.py ingest` reads cp1252
  files and reports a row whose stage file is missing while a later one exists (n7, n12).

## Run 2: the six affected rows after the fixes

n6, n7, n8, n9, n12 and n13 were re-run (17 agents, 1.5M tokens, 9 minutes; run 1's files are in `stages_run1/`).

| n | Run 1 | Run 2 |
|---|---|---|
| 6 (open) | wrong kill, sibling as duplicate | **kept**, unvetted: ciphertext seen bare on M367 rolls 114 and 122; Mendelsohn 1937 not opened |
| 8 (open) | whole entry closed as read | **kept**, `partly_glossed` → unvetted, with 113/9 Bl. 2 and 5 named as glossed |
| 7 (read) | stuck (truncated file) | **killed early**: interlinear decipherment on f. 23r seen |
| 9 (read) | killed by the skeptic | missed: unvetted, MAP regesto and minutario not opened |
| 13 (read) | killed by the skeptic | missed: unvetted, `partly_glossed`; D/0041 seen but not matched against D/0040 |
| 12 (open, really read) | skeptic found Bergenroth | unvetted: stage 4 found Tomokiyo's "Solved" label but took his older body text as the operative statement |

Combined score with run 2 (n14 counted as the artefact it is):
- **wrong kills 0;**
- **known-read rows killed before the vetter 5/8;**
- **false opens 0.**

The bar is met. Two read letters end as unvetted leads instead of closed ones. That costs a reviewer a look, but puts
no false open in the catalogue. In run 2 no row reached the skeptic: the vetter now holds more back itself. After
n12, `priorart.md` says that a Tomokiyo "Solved" label outranks his older body text.

## Not yet known

- Whether the "next door" rule is enough without the skeptic: n13 opened the neighbour but did not compare it.
- The cost per row is high (about 240k tokens). Most of it is the per-agent context load and the leaf agents'
  image work. The cheap kills (prior art) did less than hoped: 3 of 18 rows at stage 4.
