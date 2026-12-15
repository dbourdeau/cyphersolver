# Sources & Archival Provenance — `karl12_1706_rehnskiold`

## Primary Target Manuscript (No images reproduced in repository)
- **Archive:** Riksarkivet (Swedish National Archives), Stockholm.
- **Collection:** *Kungliga handskriftsamlingen*, *Svenska konungars och regenters skrifter*, vol. 7 (*Karl XI; Karl XII*), `SE/RA/710002/-/7`.
- **IIIF Manifest (Public Domain Mark 1.0):** `https://lbiiif.riksarkivet.se/arkis!A0069169/manifest` (393 images).
- **Target pages (bare cipher dispatch, Holovaza 24 January 1705 [1706], signed *Carolus.*, countersigned *C Piper*):**
  - `img_0325`: `https://sok.riksarkivet.se/bildvisning/A0069169_00325` (page 1: royal title, salutation, 6 bare cipher lines)
  - `img_0326`: `https://sok.riksarkivet.se/bildvisning/A0069169_00326` (pages 2–3: 28 bare cipher lines + closing formula)
  - `img_0327`: `https://sok.riksarkivet.se/bildvisning/A0069169_00327` (page 4: dateline *Holovaza, fyra mijhl ifrån Grodno, d 24 Januarÿ A°: 1705*, *Carolus.*, *C Piper*, address panel *Till H: Generalen Rhensköld*, black wax seal)

## Sibling Key Source (Same Volume `A0069169`, 1703–1704 Parallel Deciphered Autograph Letters)
The cipher key (`verification/key_v1.tsv` and `key_karl12_rehnskiold_1703_1706.tsv`) was extracted strictly from Karl XII's 1703–1704 autograph cipher letters to Rehnskiöld photographed alongside 19th-century deciphered transcripts earlier in the exact same volume `A0069169` (zero contact with `0325–0327` before freezing):
- `img_0257` (Warsau, 17 Apr 1703; clean 18th-c copybook `img_0350–0351`)
- `img_0260` (Pultusk, May 1703)
- `img_0272–0273` (Sept 1703)
- `img_0279–0280` (Heilsberg, 7 Jan 1704; marked *Tryckt N° 165*)
- `img_0283–0285` (29 Jan 1704 — explicitly attests non-valeur nulls `10, 12, 13, 14, 15, 16, 20, 70, 80, 90, 100`)
- `img_0299` (Zakroczym, 25 June 1704)
- *(Also audited: `img_0302–0303`, `0306`, 26–30 June 1704, where Karl XII writes from memory after losing his key and drifts on `33->i, 34->u, 27->c`; those memory-drift values were excluded from the official key.)*

## Prior Art Check (13 Dec 2026)
- Checked `dbourdeau/cyphersolver` (`catalogue.json`, `targets/`, open PRs): **0 matches** for `A0069169`, `SE/RA/710002`, or the 24 Jan 1705/1706 Holovaza letter to Rehnskiöld.
- Ernst Carlson's *Konung Karl XII:s egenhändiga bref* (1893) prints Karl XII's *autograph* letters (such as `img_0279`, marked *Tryckt N° 165*), which explains why the 1703–1704 autograph letters in `A0069169` carry 19th-century transcript sheets beside them whereas the countersigned chancery dispatch `0325–0327` (*C Piper*) carries neither a *Tryckt* number nor a transcript sheet.
- Riksarkivet Open Data API check (`data.riksarkivet.se/api/records`): Riksregistraturet for January 1706 was not found digitized on IIIF; whether an unprinted chancery minute survives in the physical Riksregistraturet 1706 volume remains an open archival check.
