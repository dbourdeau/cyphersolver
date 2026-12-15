# Vetting, dbourdeau (2026-12-05)

Run for dbourdeau by a Claude Code subagent (Claude Opus 5.5), batch `qumran_a`, following `research/VET.md`. Leads 3864-3874:
Qumran Cryptic A / Cryptic B and related mixed-script passages from the sweeps of 22 Nov 2026
(`sweep_2026-11-22_qumran_passages`, `_qumran_249rz`, `_4q363`, `_mount_zion_cup`). `vetting.json` passes
`python research/vet.py --check`. Result: 2 read, 8 partly_read, 1 unvetted, 0 open.

## How these leads were judged

Every lead here is a damaged or disputed place in a script whose key is published: Cryptic A (Milik; Pfann, DJD 20/35/36)
or Cryptic B (Oliveiro, DSD 33, 2026). The editions decipher every legible sign and leave circles (◦) where the surface
is lost. So the text is already deciphered in print, and what is left is palaeography (illegible or damaged letters, a
restoration, or two scholars' word readings), not an unread cipher. That is `partly_read` where the edition leaves
signs unidentified, and `read` where it gives a letter for every sign and only the interpretation is argued. None meets
the bar for `open`.

## Leads

- **3864 4Q298 5 ii 7: partly_read.** DJD 20 / Qumran-Digital: four unidentified signs and a doubtful kaf at the start of line 7, damaged.
- **3865 4Q186 detached fragment: read.** Popović 2007/2011 and Geller 2023 §1.1 print the full text and translation; they argue only about placement and some words.
- **3866 4Q249 col. I 14-20: partly_read.** DJD 35 via Qumran-Digital (frg. 1, משפט אחד at l. 5 and l. 12); the gap is lost papyrus. Ben-Dov, Meghillot 15, was not opened (JSTOR).
- **3867 4Q249a IV 13: read.** RevQ 29/1 (2017) prints 'הו[א ̊ו ̇המ ̇ו]שב' and discusses the crux against 1QSa II 11 in §24.
- **3868 4Q317 frg. 1 i 1: unvetted.** The locator is not in the Qumran-Digital text (frg. 1a i starts at line 18). Jacobus (JAJ 4, 2013) and DJD 28 were not opened.
- **3869 PAM 43.697 frg. 50: partly_read.** research/pam43697 already reads it with Oliveiro's alphabet as pe? · lamed · yod/nun · vav. Two positions are uncertain and the four letters make no secure word.
- **3870 Mount Zion cup: partly_read.** Pfann's preliminary edition (read) gives lines 4, 5, 7 and 10 and says other lines are illegible or undecipherable. Hamidović proposed a reading of the whole cup (BAS sidebar; Peeters 2025, not opened).
- **3871 4Q249r 2a-b 1: partly_read.** DJD 36 / Qumran-Digital 'ל ו֯○חמו': one damaged sign.
- **3872 4Q249z frgs. 3, 5: partly_read.** Tiny scraps with edge letters broken off; every legible letter is read.
- **3873 4Q363 frg. 3 l. 2: partly_read.** Oliveiro §5.2.3 'מ◦◦ן מ'. The two signs lie under a leather flake, which shows on IAA B-475159.
- **3874 4Q363 frg. 6 l. 1: partly_read.** Oliveiro §5.2.6 '◦וס̊ז': an uncertain zayin at the broken edge.

These verdicts do not overturn earlier ones (none of the leads had a verdict). The "lead stays open" wording in the
status of 3873/3874 meant "not closed", not a vetted `open`.

## Routes

- Worked: Qumran-Digital transcriptions (curl), the Haifa megillot site PDFs (RevQ 29/1, Meghillot 15 abstracts), UCL
  Discovery (Geller), pure.rug.nl (Oliveiro), the BAS PDF of Pfann's cup article (page images extracted), and Orion
  bibliography via web search. DECODE search (`decode_search.py`), Cryptiana GL.htm and crypto.htm (Shift_JIS), and
  `known.py` were all run.
- Limited: the Leon Levy DSS Digital Library pages are a JS viewer. The image URL in the page (lh*.ggpht.com, `=s0`)
  gives at most 1200 px to scripts, so leaves were looked at only at that size. Full-size checks need the viewer (Chrome).
- Blocked or paywalled: Meghillot full text (JSTOR), Perrot RevQ 31/2 (Peeters), Jacobus JAJ 4 (2013), DJD volumes,
  Hamidović 2025 (Peeters).
- `gh` is not installed in this environment. The open-issue check used the public GitHub search API: 0 open issues or
  PRs for the eleven ids, 4Q298, 4Q186, 4Q249, 4Q317, 4Q362, 4Q363, Qumran, Zion and Cryptic.

## Left to do

- 3868: open Jacobus 2013 or DJD 28 at 4Q317 frg. 1 i 1 (or confirm that the lead means frg. 1+1a ii 1), then close it
  `partly_read`.
- The other 4Q362 / 4Q249k-s passage leads from the same sweeps (3875-3889) are of the same kind and will probably get the same verdict.
