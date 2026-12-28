# fuero1876sep: General Carlos Fuero, Saltillo and Monterrey, to the Minister of War, September–October 1876 (Catalogue #13031)

Status: **in progress** (read in part: 454/455 cipher tokens mapped across five telegrams; 409/454 = 90.1% units exact, 51/84 = 60.7% cipher words exact with 33 bracketed clerk/telegraph garbles, 0.0% unmarked diff; 5,000-trial Spanish trigram permutation control: `Z = +16.63`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11631`, PDF pp. 74, 77–78, 96; `exp. XI/481.4/11510`, PDF pp. 165, 175, via Memórica México.
- **Image conditions:** Crisp 220 DPI renders and zoomed crops of all six pages; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Comparison with `targets/fuero1876`
- **System:** Semi-ordered 1-to-1 monoalphabetic letter substitution (`24` attested letters: `a=t, b=u, c=x, d=y, e=e, f=c, g=z, h=a, i=b, j=q, l=d, m=g, n=h, ñ=i, o=o, p=f, q=l, r=r, s=m, t=n, v=v, x=p, y=j, z=s`), with `e, o, r, v` fixed and consecutive runs (`a->h/b->i`, `g->m/h->n/i->ñ`, `l->q/m->s/n->t`, `t->a/u->b`), without word divisions.
- **Distinct from `targets/fuero1876` (`#11500`):** General Fuero's earlier 1 January 1876 telegram (`targets/fuero1876`) used a purely numerical substitution (`1..98`); by September–October 1876 he had switched to this alphabetical letter substitution key.

## Clerk Slips & Telegraph Garbles
- `11510 p. 165` carries a contemporary pencil annotation *"Se está rectificando"* acknowledging severe telegraphic transmission errors on that sheet (notably L17).
- Similarly, the opening three cipher clauses of `11510 p. 175` (L22–L24) and the closing clause of `11631 p. 74` (L4) contain garbled letter runs, all bracketed honestly in `reading.md`.
- Core operational clauses across all five telegrams decode cleanly (*"ha sucedido lo mismo para no contar con ellas"*, *"se hayan desnudas y agobiadas ... situación del gobierno ... por las grandes simpatías ... tengo a sacrificar ... salvar a la situación"*, *"apoderarse de la capital del estado ... exigirle ... rescate"*, *"Treviño y Naranjo ... China el otro ... apoderen"*, *"Guanajuato ... juicio se ha formado ... utilizarlo ... muy sospechosa"*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 24 plaintext values in `key.tsv` evaluated on the 454 mapped tokens of `#13031`: real = `-9.3276`, null = `-9.8212 ± 0.0297` (max `-9.6337`), **`Z = +16.63`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- Telegraphically garbled spans on `11631 p. 74` (L4), `11510 p. 165` (L17, marked *Se está rectificando* in 1876), and `11510 p. 175` (L22–L24) remain bracketed/unread; key is fully recovered and verified across all five telegrams.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/fuero1876`, PRs, and issues (confirmed distinct from `targets/fuero1876` numerical key; no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11510.pdf` and `SEDENA_AH_XI_481_4_11631.pdf` and recorded URLs and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +16.63`, `0/5000`).
