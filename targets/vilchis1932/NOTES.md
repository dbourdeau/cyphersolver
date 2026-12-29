# vilchis1932: Maj. Carlos Vilchis, Nogales, to Gen. P. E. Calles, 5 March 1932 (Japanese boats at Ensenada)

Status: read in part; every gap is blocked from outside. 45 of 61 cipher words (73.8%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 21 December 2026: read the telegram with the known War Ministry table; the text was not kept. Source: `research/hunt_2026-12-21/latam_spain2/held.json`. The work in this folder was done without it.

**The table was known here before.** The War Ministry's number table of these years was already in this repository.

**Compared with the scan** (review of PR #4697, an AI agent, 28 December 2026). All 393 numbers on PDF pp. 80-81 were compared: no difference.

FAPECFT, Fondo Plutarco Elías Calles, inv. 559 (2), fols. 200-201; UNM item 8386, PDF pp. 80-81 (catalogue #13057). Scan: [econtent.unm.edu/digital/api/collection/fapecft/id/8386/download#page=80](https://econtent.unm.edu/digital/api/collection/fapecft/id/8386/download#page=80).

All 28 cipher runs (393 two-digit groups across two sheets) decode under the War Ministry 27-letter reversed Beaufort system (`p = (k - (c - 1)) mod 27`) with 3-letter keyword **`SOL`** (`k = [19, 15, 11]`) resetting after every `guión`.

## Notes on transmission garbles and phase shifts
- In R04, the garbled token `42` (>27, likely two digits of `20`/`24` merged) shifts the 3-letter phase by 1 for the final 5 groups (`23-08-16-26-05` at col 2 = `pmano`, i.e. *plano[s]*).
- In R06, a duplicated `14-14` after *Ensenada* shifts the phase by 1 (`14-01-15-01-18-16-01-12-11-24-02-03` at col 2 = `ysblcaliforn`), followed by two garbled >27 groups (`30-42`) and `01-12-19-16-14-20-20-05-12` at col 1 = `oabayawhi` (*Kobayashi*).
- Scattered single-digit slips (`22` for `23` in *ja[p]oneses*, `09` for `25` in *Jap[ó]n*, etc.) are marked in brackets.

## Historical context
Major Carlos Vilchis reports intelligence to War Secretary Calles on Japanese fishing vessels (*Kumano* 1, 2, 3, 5, 6, and 7) allegedly conducting scientific coastal surveys and photography along Baja California (Ensenada, San Felipe, Bahía Tortugas, San Luis, and Manzanillo) with local concessionaire Yamaguchi and Japanese commissioner Kobayashi.

## Transcription doubts

- none: all 393 numbers were compared with the scan in the review, with no difference; the slips stand on the sheet.

## Remaining gaps
- fo[t]ografi[as plano] and [sur California Kobayashi] (R04, R06) - blocker: no-key-material; the clerk lost the place in the key after 42, 14-14 and 30-42; 42 and 30 are not in the table
- ja[p]oneses, [h]asta, Jap[ó]n, q[u]edó, Ca[l], s[i]endo, f[o]ndeado, ca[t]orce, b[ah]ía, u[n]o, tri[p]ulantes, Manz[an]illo - blocker: no-key-material; one or two letters each; the figures on the sheet are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository; none has this key word
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
