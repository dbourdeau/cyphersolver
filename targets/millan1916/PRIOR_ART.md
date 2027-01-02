# Prior-art searches for millan1916

The searches below were run for PRs #1861 and #1883 on 2026-12-11 and cover the telegrams of this folder (5758, 5762, 5763). Regrouping the telegrams by key changed no result.

## PR #1861

Checked 2026-12-11 11:23:00 UTC. GitHub pull requests in all states were searched using `gh pr list -R dbourdeau/cyphersolver --state all --search QUERY --limit 100`. The year and every proposed catalogue number were run as separate queries.

| Query | Result |
|---|---|
| 1916 | 21 PRs. The Mexican key publications were [1845](https://github.com/dbourdeau/cyphersolver/pull/1845) (5760) and [1857](https://github.com/dbourdeau/cyphersolver/pull/1857) (5527 and 5653). [902](https://github.com/dbourdeau/cyphersolver/pull/902) is an archive and literature sweep. |
| 5758 | One hit. The hash fragment ending in 5758 in [1164](https://github.com/dbourdeau/cyphersolver/pull/1164) concerns a 1657 French cipher. |
| 5526, 5651, 5658, 5659, 5753, 5755, 5757, 5759, 5770, 5772, 5773, 5775, 5776, 5777, 5778, 5779, 5894, 5895, 5896 | Zero PRs for each individual numeric query. |

The full diffs of 1845 and 1857 were also inspected. The digits 5757 in the former occur in a language score. Neither diff contains a reading of a document in this target. No telegram was removed on this check. See [the notes](NOTES.md#prior-art-search) for the limits of the literature search.

## PR #1883

On 2026-12-11, GitHub was searched across all PR states with `repo:dbourdeau/cyphersolver is:pr NUMBER`, once for each catalogue number. Additional searches used “FAPECFT”, “Obregón”, “Zertuche”, “507 f.33” and “507 f.80”. The titles, descriptions, branch names and 1,835 changed paths in all 61 open PRs were screened for these documents.

The number searches returned no PR for 5509, 5511, 5524, 5528, 5646, 5647, 5648, 5649, 5654, 5655, 5656, 5660, 5662, 5664, 5751, 5752, 5762, 5763, 5764, 5766, 5767, 5768, 5769, 5780, 5781, 5784, 5892, 5897, 5898, 5970.

| Catalogue search | Numeric hit | What the number denotes |
|---|---|---|
| 5508 | [PR 690](https://github.com/dbourdeau/cyphersolver/pull/690) | A calendar constant in a cambridge manuscript. |
| 5525 | [PR 2](https://github.com/dbourdeau/cyphersolver/pull/2) | The offset of a french manuscript series. |
| 5650 | [PR 231](https://github.com/dbourdeau/cyphersolver/pull/231) | An 1807 barlow code group. |
| 5657 | [PR 1309](https://github.com/dbourdeau/cyphersolver/pull/1309) | The number of a qing diplomatic circular. |

The archive-name searches found earlier work on catalogue 5527 and 5653, 5760, the 1923 wire 5510, and twenty other 1916 telegrams. PR 1861 mentions 5780 and 5781 to distinguish their archive item from its own sheets. PR 1854 contains 5654 as digits within a checksum. None gives the readings submitted here. The two item 507 folios are separately signed and have no individual Cyphersolver numbers. [PR 1857](https://github.com/dbourdeau/cyphersolver/pull/1857) · [PR 1845](https://github.com/dbourdeau/cyphersolver/pull/1845) · [PR 1854](https://github.com/dbourdeau/cyphersolver/pull/1854) · [PR 1861](https://github.com/dbourdeau/cyphersolver/pull/1861).

The search for printed witnesses compared the Spanish passages, with spaces and accents removed, against OCR of Cándido Aguilar’s 1918 *Labor internacional de la Revolución Constitucionalista de México*. The printed memorandum in 5650 and the quotation in 5751 are distinct from the cipher passages credited here. A printed report about Boquillas resembles the formula in 5648 but names a different crossing. Two additional uncatalogued sheets with corresponding published passages were excluded. OCR can miss a match. [Libro Rojo](https://archive.org/details/aguilar-candido-comp.-labor-internacional-de-la-revolucion-constitucionalista-de).

The literature searches included Zenodo queries for the correspondents and places, the Secretaría de Relaciones Exteriores record for Narváez’s 2019 *Criptografía diplomática, política y militar en México, 1813–1926*, and the Fabela documentary series. The complete Narváez text and the relevant Fabela volumes remain unchecked. Matching plaintext in an earlier edition would change priority. [Narváez](https://portales.sre.gob.mx/acervo/novedades/463) · [Fabela series](https://isidrofabela.org.mx/documentos.php).

## Collation with George Lasry's December 2026 revision (1 January 2027)

Checked [ww1ciphers_lasry.md](ww1ciphers_lasry.md) (copied 31 December 2026 from George Lasry's WWI Cipher Repository record `/m/4525` for UNM item 505 pp. 17–23, catalogue 5758, first published 27 December 2026, crediting Craig Vander Galien's PR #1861 decryption with revision by George Lasry). Four of the six cursive figure corrections on fols. 20–21 (`r6.16=15` in *ciento*, `r7.5=29` in *Xochimilco*, `r8.2=41` in *Sta.*, and `r9.6=34` in *Xochimilco*) appear in Lasry's transcription and are credited to Lasry; `r4.6=00` (*Carpio*) and `r10.12=69` (*hombres*) remained `09` and `67` there.
