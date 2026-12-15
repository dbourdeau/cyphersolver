# Images 112 and 113: reading of the bare cipher runs (13 runs, 24 words)

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/2/2, images `40008933_00112` (left & right) and `40008933_00113` (left & right).
- **L01–L11**: despatch of Clas Rålamb to Charles X Gustav, dated *Constantinopel d. 3 Junij Ao 1657* (signed *Clas Rålamb*).
- **L12–L13**: opening of the despatch of 12 June 1657 (*Duplet*, 113 right; continues on images 114–116).

No interlinear decipherment exists on either scan. Decrypted mechanically with `key_extended.tsv` (`decryption_112_113.txt`).

<!-- marked -->
L01	pri[...]cipem [?principem]
L02	transyluanie
L03	tart[...]ros [?tartaros]
L04	kossakerne
L05	conseruera dem in stat[...] [?statu] libero
L06	tartaren emot ryssen
L07	fursten ragoci oturberat
L08	reciproque
L09	skriftelig f{ö/y}rbindelse
L10	fulmacht medf{ö/y}rde
L11	minste f{ö/y}robligera
L12	plenipotencen
L13	assecurationen
<!-- /marked -->

## Notes on key values and marks

- `63 = c` (new, `key_extended.tsv`): holds in both `conseruera` (L05, 3 June letter) and `assecurationen` (L13, 12 June letter).
- `61 = q` (new, `key_extended.tsv`): `reciproque` (L08).
- `97 = o` (closes open code `97` in `key.tsv`): `libero` (L05); also confirmed by `okunnigheet` (115 L05) and resolves `114 L04` (*orden*).
- `67 = b` (corrects single-use context value `p` in `key.tsv`): `libero` (L05); also confirmed by `bref` (115 L09) and *Bassa Silistrie* (114 L25).
- `77`: `key.tsv` gives `y` (image 23 *dyren*), while 77 stands for `ö` in `f{ö/y}rbindelse` (L09), `medf{ö/y}rde` (L10), and `f{ö/y}robligera` (L11), matching image 75 (*förmögen*) and `114 L20` (*förb{ö/y}n*). Marked with `{ö/y}` per `reading_114.md`.
- Three single-letter binding-fold losses (`[...]`): `pri[...]cipem` (L01), `tart[...]ros` (L03), `stat[...]` (L05).

Status: **not prose** (13 bare cipher runs embedded in clear Swedish letters).
