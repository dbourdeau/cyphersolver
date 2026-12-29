# fuero1876sep: General Carlos Fuero, Saltillo and Monterrey, to the Minister of War, September–October 1876 (Catalogue #13031)

Status: **in progress** (decoded, not read: under 60%; 455/456 cipher tokens mapped across five telegrams; 43/83 = 51.8% cipher words read cleanly with 40 holes [29 marked words with telegraph/clerk slips + 11 unread garbled spans], `0.0%` unmarked diff in `docs/_replay.py`; 5,000-trial Spanish trigram permutation control: `Z = +16.85`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11631`, PDF pp. 74, 77–78, 96; `exp. XI/481.4/11510`, PDF pp. 165, 175, via Memórica México.
- **Image conditions:** Crisp 220 DPI renders and zoomed crops of all six pages; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System, Prior Work & Comparison with `targets/fuero1876`
- **Earlier project note (23 Dec 2026):** The project (`bourdeau`) noted this key on 23 December 2026 (`catalogue.json` `#13031`, `vetting.key_held`, partial screening draft); `first_break` is `false`.
- **System:** Semi-ordered 1-to-1 monoalphabetic letter substitution (`24` attested letters: `a=t, b=u, c=x, d=y, e=e, f=c, g=z, h=a, i=b, j=q, l=d, m=g, n=h, ñ=i, o=o, p=f, q=l, r=r, s=m, t=n, v=v, x=p, y=j, z=s`), with `e, o, r, v` fixed and consecutive runs (`a->h/b->i`, `g->m/h->n/i->ñ`, `l->q/m->s/n->t`, `t->a/u->b`), without word divisions.
- **Distinct from `targets/fuero1876` (`#11500`):** General Fuero's earlier 1 January 1876 telegram (`targets/fuero1876`) used a purely numerical substitution (`1..98`); by September–October 1876 he had switched to this alphabetical letter substitution key.

## Clerk Slips, Telegraph Garbles & Open Spans
- All five telegrams were re-checked strictly letter-by-letter against the scans without key bias, keeping all sheet letters verbatim in `transcription.txt` (p. 175 `n j j e b t` on L22, `l j j ñ e t e o y b c s` on L23, and `z x e o j n o z h` on L29).
- The review compared all five again with the scans (29 December 2026) and corrected signs in eight lines: L2 `t c l`, L11 `h f r f f ñ f h r`, L12 `h f ñ o t` (*situación* is whole), L14 `l e b z`, L20 `z a e` (*este* is whole), L22 `j e l a o`, L28 `b a ñ g` (*uti[l]izarlo*), L29 `a b g a`. The long letter stands for *c* with and without a cross stroke; it is entered as `f` in L11 and L12. Doubtful: L4 `r c e` may be `r l e`; L19 `ñ l h` has a bar over the `l` and may be `t` (*China*).
- `11510 p. 165` carries a contemporary pencil annotation *"Se está rectificando"* acknowledging severe telegraphic transmission errors on that sheet (notably L17).
- Unsupported guesses from the earlier draft (`[Naranjo]` for L18 `vaha`, `[se declare el]` for L20 `sedtr`, and `[juicio]` for L26 `fuiqio`) have been removed and left open as `[...]` in the prose reading and translation.
- Core operational clauses across all five telegrams decode cleanly (*"ha sucedido lo mismo para no contar con ellas"*, *"se hayan desnudas y agobiad[a]s ... situación del gobierno ... por las grandes simpa[tía]s ... tengo a sacr[if]icar ... salvar a la situación"*, *"apoderarse ... ca[p]i[tal] de[l e]st[ado] ... e[x]i[g]irle ... rescat[e]"*, *"Trevi[ñ]o y [...] ... Chi[n]a el otro ... [a]podere[n]"*, *"Gua[n]a[j]ua[to] ... [...] se ha [fo]rmado ... uti[l]izarlo ... sospe[ch]osa"*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 24 plaintext values in `key.tsv` evaluated on the 455 mapped tokens of `#13031`: real = `-9.3210`, null = `-9.8214 ± 0.0297` (max `-9.6307`), **`Z = +16.85`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- eleven garbled passages (`11631 p. 74` L1, L4; `11510 p. 165` L17, L18, L20; `11510 p. 175` L22-L24, L26, L27, L29) - blocker: workable; the sheet of p. 165 has the note *Se está rectificando*, so a corrected copy may exist.
- 29 words with a wrong, missing or extra letter - blocker: illegible; the slips stand on the only copies.

## Escalation
- [x] siblings: fuero1876 (1 January 1876) has another key, in figures.
- [x] clear-pages: no decipherment on the sheets; the clear words around the cipher fit.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026): none is the same.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: n/a, every sign that recurs has a value.
- [ ] retry: the garbled passages; search expediente 11510 for the corrected copy of p. 165.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/fuero1876`, PRs, and issues (confirmed distinct from `targets/fuero1876` numerical key; noted the project's 23 Dec 2026 key, `first_break: false`).
- [x] Re-checked all five telegrams letter-by-letter on the scans without key bias (correcting p. 78 L11–L12 and p. 175 L22, L23, L29) and removed unsupported conjectures (`[Naranjo]`, `[se declare el]`, `[juicio]`).
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +16.85`, `0/5000`).
