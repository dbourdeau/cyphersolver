# Courland Masonic correspondence for Duke Karl, 1786 and 1790-1791: two French letters in the key "No 2 Clée pour Déchiffrer" (Riksarkivet K 376)

Status: in progress

Stockholm, Riksarkivet, *Kungliga arkiv, Hertig Karl d.y.*, SE/RA/710003/03/010/K 376 (image series A0073771, Public
Domain Mark), images 00018-00036, wrapped by G. A. Reuterholm as "N:o 68. Den Hemliga Correspondencen med de Curländska
F. Bröderne, angående Hertig Carls Election til Hertig därsammastädes" (his transcription):

| what | images | notes |
|---|---|---|
| key "No 2 Clée pour Déchiffrer" | 00032-00033 | 879 three-digit entries 121-999, French |
| letter 1, 25 Dec 1786, de Dörper to General Baron P. L. von der Pahlen (extract) | 00030R-00031R | 441 groups, part glossed; Duke Karl's decipherment on 00027-00028 |
| letter 2, 1790-91 (his dating), to Duke Karl as "mon Grand Maître" | 00029R, 00030L upside down | 164 groups, glosses begun by Duke Karl, never finished |

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1558, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002864
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/`.

## Checked here (round 28, 9 Dec 2026)

- Key replay: `nyckel_kurland_1786.tsv` (his adjudicated column) applied to `kurland_1786_1791_lines.tsv` reproduces his
  raw decode on every line, 616 active groups, none without a value. The only differences are three punctuation codes
  (point, virgule, *Novalinia* = new paragraph) that his raw column writes as signs. Struck groups (marked `~`) are left
  out, as he does; letter 2 opens with two struck lines (21 groups, P_01-P_02).
- His slip finding in letter 1 (122 *Dixhuit* where the sense wants 121 *Stockholm*, and Duke Karl first writing "18" on
  00027) is his record; the images were not opened here.
- His counts: letter 1, 252/252 words (with Duke Karl's decipherment); letter 2, 96 sure, 4 probable, 3 holes of 103
  words (93.2% sure), so letter 2 stands under the read bar as he counts it.

Outcome so far: **read with known key** (the key is in the file); class not read here until the readings are filed and
counted.

## Next steps

- File reading files for both letters (his README has them) with clear marks for probable words and the struck passage
  of letter 1 written out from 00027, and count them by the read bar.
- Letter 2: the holes are where the key gives no sense (*[?faisant]*, *[?General]*, *au [de que Royal ?]*). The key is in
  hand, so these are not externally blocked: check the groups on the image (00029R, 00030L) and the neighbouring key
  entries for one-digit slips.
- Compare letter 1 with Duke Karl's decipherment word by word (his SequenceMatcher 0.9338).
- Open the images of 00027-00033 to settle the transcription doubts he lists.

## Remaining gaps

- letter 2: 3 holes and 4 probable words (his count), not reviewed here - blocker: not-attempted
- readings of both letters not yet filed or counted here - blocker: not-attempted

## Escalation

- [x] siblings: Duke Karl's decipherment of letter 1 (00027-00028) used by him.
- [x] clear-pages: as above.
- [x] known-keys: the key No 2 is in the file and replays.
- [ ] print: not searched (the Courland election affair of 1786-1791 may be in print).
- [ ] key-rebuild: n/a, the key is complete; one-digit slips in letter 2 not yet checked.
- [ ] retry: letter 2 holes.

## Transcription doubts

- key entries (30 of 879 differ between his two readers) - read: his adjudicated column; checked: transcription (two readers); not checked on the image here
- active cipher groups (10 of 627 differ) - read: adjudicated; checked: transcription; not checked on the image here
- 122 (letter 1, 00031L line 8) - read: 122; checked: decode, transcription (his note on Duke Karl's "18" on 00027); a writer's slip for 121 Stockholm

## Credits

Viktor Kvant (Precatio), with AI agents: found the file; transcription of the key and both letters; decode of letter 2 in
full; the slip in letter 1; translations.

## Sources

- Riksarkivet A0073771, images 00018-00036: `https://lbiiif.riksarkivet.se/arkis!A0073771_00029/full/max/0/default.jpg`
- Viktor Kvant, *Secret Courland Masonic Ciphers to Duke Karl and General Baron von der Pahlen (1786-1791)*, Zenodo,
  9 Dec 2026, doi:10.5281/zenodo.25002864.
- Issue #1558: https://github.com/dbourdeau/cyphersolver/issues/1558
