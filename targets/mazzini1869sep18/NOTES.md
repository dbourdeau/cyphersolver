# Mazzini to an unnamed correspondent ("Fratello"), 18 September 1869 (Catalogue #11066)

Status: read in part. All 15 cipher numbers across 3 groups decode mechanically under Mazzini's verse-index key based on Manzoni's *Il Conte di Carmagnola*, Act II chorus (lines 1-8; extending `targets/mazzini1869bertani/key.tsv` lines 1-6). Two groups (`pal.` = *Palermo*, `cont.` = *Continente*) read directly from print with zero corrections; the first group (`monteone`) requires reading a printed Arabic `1` as Roman `I` and remains an unidentified proper name or slip (possibly *Monteleone*).

## What it is

- Letter VMMMDCCCCXCVII, Giuseppe Mazzini to an unnamed correspondent addressed as *Fratello*, [Lugano], 18 September [1869], printed in *Scritti editi ed inediti*, Edizione Nazionale, vol. LXXXVIII, pp. 181-182 (Internet Archive `scrittieditiedin88mazz`, leaves `n194`-`n195`). Autograph not traced; the edition prints from a manuscript copy in Aurelio Saffi's hand at the Museo del Risorgimento, Rome.
- 3 cipher groups, 15 letter-index numbers (`monteone`, `pal.`, `cont.`).
- During the maintainer review of issue `#3610` (`24 Dec 2026`), an AI check for the maintainers tested the Carmagnola key on `#11066` and noted that it gives `monteone`, `pal.`, and `cont.`, leaving the formal write-up open.

## The system and the key

Mazzini's verse-index book cipher: a Roman numeral selects a line of Manzoni's *Il Conte di Carmagnola*, Act II chorus (`S'ode a destra uno squillo di tromba...`), and each Arabic number selects a letter of that line (1-based, letters only). `, etc.` marks Mazzini's own abbreviation. Lines 1-6 are identical to `targets/mazzini1869bertani/key.tsv`; lines 7-8 (`Ecco appare un drappello schierato;` / `Ecco un altro che incontro gli vien.`) supply `VII.1` (`e`) and `VIII.4,6,9` (`o, n, t`).

Non-circular statistical control (`control.py`, 5,000 shuffled-line-key trials, `seed=18690918`, general Italian trigram+bigram model trained on neutral classical Italian prose with zero target words): real score `-174.0809`, null mean `-202.7133` (SD `5.836`), **`z = +4.906`**, `0/5,000` exceedances (`p = 0.0002`).

## Transcription doubts

- `sep18.g01` printed as `III.3.5.1.13.9.7.2.13.VII.1.` on p. 181 (`n194`): the fourth token is printed as Arabic `1` rather than Roman `I`. Reading it as Arabic `1` on line III would yield `modltlale`; reading it as Roman `I` (a routine manuscript/typesetting conflation in Aurelio Saffi's copy) yields `monteone`, consistent with the maintainer review note on issue `#3610`.
- `sep18.g02` (`II.13.9.25., etc.`) -> `pal.` (*Palermo*); checked against `n194`: exact, no doubt.
- `sep18.g03` (`IV.3.VIII.4.6.9., etc.`) -> `cont.` (*Continente*, mainland Italy); checked against `n195`: exact, no doubt.

## Remaining gaps

- `monteone` (`sep18.g01`): the mechanical output is unambiguous once printed `1` is read as Roman `I`, but the addressee/intermediary *Monteone* (possibly a slip for *Monteleone*, or an otherwise unindexed pseudonym/surname) has not been identified in the *Edizione Nazionale* vol. LXXXVIII index.
- The original manuscript copy by Aurelio Saffi at the Museo del Risorgimento (Rome) has not been inspected to verify whether `I` was written as `I` or `1` before typesetting.

## Escalation

- [x] sibling key: matches `targets/mazzini1869bertani` (lines 1-6 of the same Manzoni *Carmagnola* chorus), extended here with lines 7-8.
- [ ] autograph check: inspect Aurelio Saffi's copy at Museo del Risorgimento, Rome, to confirm `I` vs `1` in `g01` and identify *Monteone*.
