# Prior-art searches for cabrera1916 (catalogue 5782)

Checked 11 December 2026. PR #1893 (akmathes) holds the key and a partial decoding of this telegram; no connected
reading was found anywhere. Two printed sources could not be checked (end of this file), so `prior_solution.exists`
stays "unknown".

## Cyphersolver

Pull requests and issues in all states, `gh pr list` / `gh issue list -R dbourdeau/cyphersolver --state all --search
QUERY`, run again at 22:35 UTC on 11 December 2026:

| Query | Pull requests | Issues |
|---|---|---|
| `5782` | #1893 | #1885; #1215 (matches 5782 only as an unrelated NARA cipher group) |
| `Cabrera Amador` | #1893 | #1885 |
| `Boquillas` | none | none |
| `fapecft1916_more` | #1893 | none |
| `cabrera_amador` | none | none |

The diff of PR #1893 was read, since the searches do not cover file contents. At head 5d54f583 (opened 17:47 UTC on
11 December 2026) it adds `targets/fapecft1916_more/` with eleven telegrams of the Obregón papers, among them
`transcription_5782.txt`, `decryption_5782.txt`, `reading_5782.md`, `translation_5782.md`, `witnesses/5782.md` and
`keys/cabrera_amador.json`. It grades 5782 "decoded, not read": the reading gives eight discontinuous fragments, one
per leaf, about forty words. **The key and the first decoding of 5782 are akmathes's.** Its keys README records the
Cabrera–Amador key as twelve reciprocal pairs fitted on 5765 f. 79, with J and K open. On the same day, at 22:17 UTC,
akmathes asked on #1893 for the full reading to be sent as a separate pull request that cites #1893 for the key.

The catalogue on main lists 5782 as open; no target folder on main covers it.

## DECODE, Cryptiana, Lasry

- DECODE record list (de-crypt.org API, `api/list/records?recperpage=13000`, 10,106 records, fetched 11 December 2026):
  no record matches Cabrera, Amador, Obregón, Carranza, FAPECFT, Torreblanca, Juárez, Boquillas, *punitiva* or Mexico.
- Cryptiana (Satoshi Tomokiyo): the list of unsolved historical ciphers (`code/unsolved.htm`) and the table of contents
  (`code/crypto.htm`), fetched 11 December 2026: no Cabrera, Amador, Obregón, Carranza or Mexican telegram (the only
  "Villa" hits are Villars and Villardeau).
- George Lasry's list of deciphered ciphers (Cryptiana, `code/GL.htm`), fetched 11 December 2026: no Cabrera, Amador,
  Obregón, Carranza or Mexican telegram, and no item of 1916.

## Zenodo and GitHub

- Zenodo: `"Cabrera" AND "Amador" AND 1916` (4 records, all biology); `Boquillas cifra OR Boquillas telegrama cifrado`
  (unrelated records); earlier the same day `Cabrera Amador 1916`, `"Luis Cabrera" telegrama cifrado`, `"Cabrera" AND
  "Amador" AND (cifra* OR cipher OR telegrama)`, `creators.name:Matheson AND (cipher OR telegram OR Obregón)` and the
  65 records of `creators.name:Prizmic` (Mexican deposits of 1885–1915 and Reyes 1901): nothing on this telegram.
- GitHub: code search `"Cabrera" "Amador" telegrama` and repository search `FAPECFT` (no results); earlier the same
  day repositories `Obregon cipher telegram`, `FAPECFT` and code `"Cabrera" "Amador" "qghdb"`: only the Cyphersolver
  repository and the contributor's own working files.

## Print

- The 1918 *Libro Rojo* (Cándido Aguilar, comp., *Labor internacional de la Revolución constitucionalista de México*),
  Internet Archive OCR text ([sources.tsv](sources.tsv)): none of seventeen distinctive phrases of the reading occurs
  (*tremenda presión*, *esfuerzo de serenidad*, *palabras de aliento*, *verdadero motivo*, *pesa sobre él*, *mereciera
  su confianza*, *verdadera actualidad*, *bandidos organizados*, *concretos del acuerdo*, *considerandos fuera*, *por
  supuesto yo*, *delicado de la situación*, *hacer presión sobre*, *independer*, *si surge algún otro incidente*,
  *concluirán el retiro*, *limitar memorándum*). OCR errors can hide a match.
- Google Books full-text search, seven phrase queries from the decoded text (*tremenda presión*; *palabras de aliento*
  with *general Obregón*; *verdadero motivo* with *memorándum*; *independer* with Boquillas; Cabrera, Amador and 8 mayo
  1916; *concluirán el retiro*; and *serenidad y amistad*, a phrase of the first draft since withdrawn): unrelated hits
  only.
- UNM item 505, the leaves around the telegram (pp. 76–78 and 90–96): unrelated clear telegrams; no clear copy of no.
  623.

## Not checked

- Isidro Fabela (ed.), *Documentos históricos de la Revolución mexicana*, vol. XII (*Expedición punitiva*).
- Ricardo Narváez, *Criptografía diplomática, política y militar en México, 1813–1926* (2019).

Neither is available to us in full text. A printed plaintext of telegram 623 in either would make this reading a
confirmation.
