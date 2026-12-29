# Gen. Pablo González to Gen. Francisco de P. Mariel, 28 September 1917 (`gonzalez1917_mariel`)

Status: read. 64 of 65 cipher words come from the key (98.5%); *fuerza[s]* has a slip.

- **Catalogue:** `#12998`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/100, tomo XI, PDF pp. 37–38 (Memórica México).
- **Correspondents:** Gen. Pablo González (Tacubaya, D.F.) → Gen. Francisco de P. Mariel (Apulco, Hidalgo, vía Tulancingo).
- **Date:** 28 September 1917 (telegram no. 788, "MUY URGENTE").
- **Cipher system:** Two-digit homophonic+syllabic substitution (00–98) with pervasive +10 twin-row homophones (`00/10=a`, `01/11=b`, `02/12=c`, `04/14=i`, `06/16=g`, `07/17=f`, `08/18=e`, `09/19=d`, `21/31=l`, `22/32=ll`, `25/35=r`, `27/37=p`, `28/38=o`, `29/39=n`, `40/50=s`, `41/51=t`, `42/52=u`, `44/54=con`, `45/55=en`, `46/56=de`, `88/98=ente`) plus high-frequency syllables/words (`03=ch`, `63=para`, `73=y`, `78=se`, `79=que`, `81=bl`, `85=pre`, `87=re`, `90=mente`, `91=cion/sion`).

## Coverage and verification

- **Transcription:** 304 two-digit cipher numbers across 17 runs (60 distinct numbers), 304/304 mapped (100%). Three struck-out (`XX`) typing errors on the original sheet were excluded.
- **Mechanical replay:** `replay.py` reproduces all 17 runs with 0.0% unmarked differences (1 clerk slip `51` for `50` in `fuerza[s]`, plus declared phonetic polyphony `91 = cion/sion` in `aprehen[s]ion`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 60 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -1.739775, null mean = -4.811193 (sd = 0.339087), z = +9.06, 0/5000 exceedances, p = 0.000200.
