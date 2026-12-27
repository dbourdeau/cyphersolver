# Colonel Luis Ceron to Bernardo Reyes, Laredo, 27 August 1890: a second two-digit table (CEHM-Carso DLI.13.2492.1)

Not the table of the 1891 telegram in the parent folder, and not `reyes1890`. Scans:
`https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/13/2492/1/DLI.13.2492.1.0001.jpg` and `.0002.jpg` (rights
reserved by CEHM; not in git; `images.sha256`). Page 2 carries the whole text in clear, written at the time: the
content is not a new reading. What this folder adds is the key.

`CRITERION.md` (hashed before transcription), `runs.tsv`, `python3 -I -B measure.py runs.tsv`, `result.txt`, `key.tsv`.

- Key fitted on the runs up to "para el" (24 groups, no conflict), then applied to the rest: 37 of 38 groups it
  knows agree with the clear text; 200 permuted keys reach 13 at best. 62 groups in the test part, 24 of them on
  groups the fit part did not hold. The one miss is 87 where "asuntos" needs a t (87 is v elsewhere; perhaps 89).
- `key.tsv` is then refitted on the whole telegram (43 groups).
- Doubt (review of PR #4477, 27 Dec 2026): the second group, read 57 = r, looks like 59 on the scan, and r is 49, 59 and 69 elsewhere. With 59
  the table has 42 groups and the test gives 38 of 39. `runs.tsv` and `key.tsv` are left as submitted.
- Numbers ending in the same figure give the same letter inside a set of rows (11, 21, 91 = a; 31, 81 = s;
  35, 85 = u), as in the 1891 table.

The clear text: *Se habia preparado el paso de Ruiz Sandoval a este lado para mañana pero a ultima hora Sandoval
lo aplazo para el lunes por tener urgencia de salir rumbo a Corpus al arreglo de asuntos relativos lo que verifico
hoy. Por correo doy pormenores.*

Not blind: the reader had both pages in view, and told apart 7 and 9 (close in this hand) by eye while knowing the
clear text. One transcription pass, no second reader.
