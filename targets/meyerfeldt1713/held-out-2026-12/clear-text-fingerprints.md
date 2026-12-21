# Clear texts of pieces I, N and K: fingerprints only

The three modern clear copies used as references (pieces I, N and K) are **not published here**. Their hand is
modern, the author is unidentified, and they may still be protected. This file gives what identifies them and what was
measured against them. The full texts are available on request, with the shelfmark and the view.

The protocols (`protocol/`), the freeze records and the logs name these files and quote their SHA-256 as they were
written. Those documents are unchanged; the clear-text files they name are **not in this folder**, and their hashes
are listed below.

## The three transcriptions

| Piece | File (not published) | SHA-256 | Characters (Unicode) | Lines (all / measured) | Normalised length used by the measure | Source: Riksarkivet (Sweden), Pommeranica vol. 149 (PDF of 52 pages) |
|---|---|---|---:|---:|---:|---|
| I (1 Jul 1713) | `plaintext/clair_I.txt` | `071497921024b93d7f3d9ddd0010a13af7627bc9ae5d3d1293fa578074f95ea8` | 1,411 | 23 / 16 | 639 | PDF pages 25-26 (right leaf) |
| N (16 Dec 1713) | `plaintext/clair_N.txt` | `b905051cecc0bddfb6e6d1b3d360c4e2eb39ad5d14210b627ae201249652001e` | 3,767 | 66 / 60 | 2,355 | PDF pages 49 (right leaf) to 51 (left leaf) |
| K (28 Nov / 8 Dec 1712) | `plaintext/clair_K.txt` | `2b6219a4fc0e5054b810a2793e319dbdaf0cfdf74fead5ac5d7bba29aa408c70` | 2,868 | 51 / 41 | 1,349 | PDF pages 34 (right leaf) to 35. Aligned by measurement 3 (cipher page 33, right leaf): positions 0-498; by measurement 4 (cipher page 34, left leaf): positions 499-952 |

"Lines (all / measured)": all lines of the file, and the lines not starting with `%` (header, date, formula and
signature lines, written as `%` comments, are excluded from the measure by the protocols). Characters are Unicode characters of the file as transcribed; its sizes in bytes (UTF-8) are 1,432, 3,788 and 2,896.

Nature of each: a modern handwritten fair copy of a decipherment, in German, author unidentified; the transcription
is ours (a Claude agent), with doubtful words marked `?` (listed in `README.md`); full text available on request.

## Alignment excerpts (one pair of lines per piece, at most 60 characters each)

Decoded string above, normalised clear copy below (`-` is a gap, `·` a joker). For K, the pair is the one already
quoted in `results/K_RESULTAT-K2.md`.

```
I (reader A, start of the alignment)
wom-keossisqznnqiaaachhors--zns-qznhodesinizasiemierszarmdie
vompreussischenwieauchholsteinschenhovesin--tsiemierstarkwie

N (reader A, start of the alignment)
mald-lmorrfdgott-sqontan-arensorozassinoninsqczed-n-zgen-qss
mitderhulffegottescontinuirenso-lwassinuninschwedenwegenwism

K (reader B, one line, no gap; measurement 3; `K-34g/RESULTAT-K3.md` quotes two short fragments for measurement 4)
welcherwohrhagewonberlinschon
welchervohrtagevonberlinschon
```

## Scores (from the raw outputs, withheld below; also in `README.md`)

| Piece | Reader | Signs | Decoded characters | S | Best control | Rank |
|---|---|---:|---:|---:|---:|---:|
| I | A | 618 | 622 | 0.7267 | 0.3071 | 1 / 201 |
| N | A | 450 | 453 | 0.4592 | 0.2804 | 1 / 201 |
| N | B | 457 | 462 | 0.5541 | 0.2922 | 1 / 201 |
| K | A | 476 | 484 | 0.7975 | 0.2810 | 1 / 201 |
| K | B | 478 | 484 | 0.8678 | 0.2789 | 1 / 201 |
| K (page 34 left leaf, measurement 4) | A | 447 | 451 | 0.8891 | 0.2971 | 1 / 201 |
| K (page 34 left leaf, measurement 4) | B | 451 | 458 | 0.8559 | 0.2969 | 1 / 201 |

## Other files withheld because they reproduce the modern clear text at length

Each file below was part of the working set and is **withheld because it reproduces the modern clear text at length;
available on request**. SHA-256 and size are those of the original files.

| File (not published) | Size (bytes) | SHA-256 | What it holds |
|---|---:|---|---|
| `results/I_RESULTAT-brut.txt` | 6,141 | `f02948a0f5cc0cfd36b269ff245c1ef94d483437837c6630d7eb657ed1799290` | raw output of the measure, piece I (full normalised clear text and alignment) |
| `results/N_RESULTAT-brut-A.txt` | 7,907 | `5405fc604a1a66ff460b889072867d0e7ae2d1821287b8c8671f58ea28cb615b` | raw output, piece N, reader A |
| `results/N_RESULTAT-brut-B.txt` | 6,240 | `f6c29418e11d46969f73aacdc5979eec2bfc36576d29cc1a749fd6ae8a6b1dc3` | raw output, piece N, reader B |
| `results/K_RESULTAT-brut-A.txt` | 4,288 | `b8f88a67b219c6249ed623bd380f1ca6a0a2672b4d1ab7e62c408a616e295e6a` | raw output, piece K, reader A |
| `results/K_RESULTAT-brut-B.txt` | 4,279 | `0dbcd58d0115d30327c1f54cb230d87a19227b55fcd9696f05e4fb990ca39df6` | raw output, piece K, reader B |
| `results/I_RESULTAT-ETALONNAGE.md` | 4,000 | `cecb941df58615e3b4ea9efa5bec372856ae609aa7d6b2da9131ad17bb03019f` | summary of the calibration (French); quotes three consecutive lines of the clear copy |
| `results/N_RESULTAT-N.md` | 5,216 | `6dd09731cde4c0a214fbf5f7bbacc91678e142169d81f4e4733250a1107c1992` | summary of the N measurement (French); quotes three lines of the clear copy |
| `descriptive-post-hoc/K_DESCRIPTIF-posthoc.txt` | 4,461 | `846b9f14ecf2328b25d95dafec8a8705be22efb754af97daaee0e7420714035e` | post hoc description of K; lists the decoded text of K line by line, both readers |
| `descriptive-post-hoc/N_DESCRIPTIF-D1-brut-A.txt` | 8,001 | `d8ab566d46713f3f8fb91d6d7f73e8d410f937ff97058690cca9296a22d3ba37` | post hoc raw output, N including the final formula, reader A |
| `descriptive-post-hoc/N_DESCRIPTIF-D1-brut-B.txt` | 6,242 | `b854b055118be630bb80ae00b8578a34b5db2d72b9f8b837c730ed00ef61de93` | same, reader B |
| `K-34g/RESULTAT-brut-A.txt` | 4,239 | `256c52e53674eb45b4e027090998efb2e4a346e6c1cbd19c8a68a5bbe9573efd` | raw output, piece K page 34 left leaf, reader A (full normalised clear text and alignment) |
| `K-34g/RESULTAT-brut-B.txt` | 4,591 | `c0fd6b5bb616c17213fb089574cd6c9db56ddff436627970e72e65f828c44ab1` | raw output, piece K page 34 left leaf, reader B |
| `K-34g/descriptif/DESCRIPTIF-posthoc.txt` | 6,471 | `891a58e045cf08bdb1acd91f37f4a27dc57e29d83e4cbdb7b91c81d5681175e4` | post hoc description of measurement 4; lists the decoded text line by line, both readers |
| `descriptive-post-hoc/N_clair_D1-formule-incluse.txt` | 3,927 | `285e00d495175fe55f54b080ee11cccc59faff7d3bca648a7bdcb7460cb30e3a` | the clear copy of N with the final formula included |

The raw outputs of the seven measurements can only be compared byte for byte with these hashes once the clear texts
are supplied. The scores above were read from them before withholding.
