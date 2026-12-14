# Dispatch 711 under the order from dispatch 360

**The two literal 361-position transcriptions fail under the unchanged order.** A later layout search gives a provisional reading at 364 positions. The best tested layout adds five masks where both readers saw ordinary spacing. This is a supplement to the evidence for dispatch 360 in [pull request #2125](https://github.com/dbourdeau/cyphersolver/pull/2125).

## Witness

The Central Military Archive of the Military Historical Bureau, Warsaw, holds the Polish interception copy in Polish High Command Division II, **I.301.8.660 part 6, foliation 704, PDF page 4**. Viktor Kopp’s signed dispatch names Chicherin in Moscow and gives no. 711 and 10 December 1920. The form names Nauen as the sending station and dates the Polish reception 12 December, 09:30. The service field records relay 16 W190 and 11 December. A small mark follows 711, and the damaged name across the line break may be Lezhava. Boxed SALAMBO is followed by spoken digits **12364**. The typed close repeats **12364** after final `UMSI`, before Kopp’s signature. The adjacent pages belong to separate messages. [Facsimile](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=4) · [Catalogue 6692](https://cyphersolver.com/solve/6692.html) · [Source and checksum](sources.tsv) · [Wrapper ledger](evidence/first/header.tsv)

Both transcriptions have eight lines and 72 written groups. They agree at 358 of 361 positions, counting three shared masks. The earlier reading has two more masks. The cold reader supplies L at 115 and A at 253 and reads E at 286 where the earlier reading has O. Both read the first group `SEQRN`, against the catalogue’s `SENNR`. Both preserve the short final `UMSI` and the crowded O/E at the end of `VOSOE`. [Earlier rows](evidence/first/rows.txt) · [Cold rows](evidence/cold/711.rows) · [Image collation](evidence/cold/COMPARISON.tsv)

## Fixed-order tests

The rank is the primary width-24 order fitted at offset 12 on Chicherin’s **separate** dispatch 360, catalogue 6908. The complete key file is byte for byte the folder’s [`key.json`](../key.json), SHA-256 `95d3fdd229596b1805676276b6a2dab5dcfb66cc67cd117ca5b9b7897ed32698` (also in `evidence/key-360.sha256`). The script uses its primary rank field for 711. The five-digit indicators of 360 and 711 begin with 12. The suffix of 12364 motivated the 364-slot trial length. These figures do not locate missing signs. [Unchanged key file](evidence/key-360.json) · [Catalogue 6908](https://cyphersolver.com/solve/6908.html)

| Stage | Result, score per projected slot |
| --- | --- |
| Earlier literal 361-position tape | **−0.364786834**. The 999 shuffled-order and 999 mask-preserving shuffled-letter maxima are −0.510978764 and −0.517407602 respectively. The text remains incoherent. |
| Cold literal 361-position tape | **−0.364217250**, with the same rank. |
| Single three-mask insertion, all 362 offsets, earlier tape | **−0.343706286** at offset 112. Still incoherent. |
| Later search, earlier tape, 43,200 layouts | **1.239363552** at the best tested layout with the fixed width-24 order. |
| Same full layout search under each of 99 shuffled orders | Best maximum **−0.300137** in trial 9. Score retained at the precision of the historical C++ table. |

[Original literal and single-gap tests](evidence/search/next-6692-065525da.log) · [All 1,998 direct control scores](evidence/search/next-6692-065525da.tsv) · [Top 30 layouts](evidence/search/fit711.tsv) · [All 100 layout-comparison rows](evidence/search/frame711.tsv)

The later search drops one position from each of the three observed six-position groups and inserts one mask in the short internal group `VATX`. It retains `UMSI`. This gives 600 distinct combinations of group repairs and 72 tested locations for a five-mask insertion in each combination, for **43,200 trial rows**. The C++ comparison runs the same 43,200 rows at the original rank and at each shuffled rank. It shuffles column labels with the historical seed and reports each order’s maximum and earliest winning row. No Russian wording is an input. The result is conditional on the model and layout family selected after the literal miss. The cold transcriptions are of the same sheet. Independent transfer to a fixed, visible layout remains unverified.

## Layout and image doubts

| Observed group | Selected computational treatment | Image evidence and alternatives |
| --- | --- | --- |
| 12, `INN?QN` | `IN?QN` | It drops an apparently unmarked N. The fourth footprint is crossed. Dropping that instead gives `INNQN`, retaining a connected projection. |
| 15, `VATX` | `VA?TX` | Both readers see four clean letters, with no blank between A and T. The replay includes `?VATX` and `VATX?`. |
| 23, `DSSJ??` / `DSSJL?` | `DSSJ?` | The cold reader sees an L-like penultimate type and a crossed final footprint. Keeping the L and dropping the final footprint yields `DSSJL`. It gives the more recognizable `MILLIONVV` and a higher cold replay score. |
| 26, `TSMOEM` | `TSMOE` | Six separate types are visible and the image gives no clear reason to delete final M. The replay also includes `SMOEM`. |
| Raw boundary 342 / 343, `SRXRR\|EMSEV` | Insert five masks after normalized position **340** | The page shows ordinary spacing, with no visible omitted group or deletion mark. Model positions 151, 175, 199, 223 and 247 receive the five masks. |
| 72, `UMSI` | Preserve four letters | Both readers see the same four-letter ending before the clear indicator. |

The selected length is (361 - 3 + 1 + 5 = 364), including ten projected masks on the first tape. The top 30 rows all use gap 340. Eleven projected positions vary. Moving the gap by one group in either direction still leaves intelligible clauses in the cold replay. The earlier tape and cold tape with the selected edits agree in 362 of 364 projected positions. With cold `DSSJL` that agreement is 361 of 364, while the score rises from 1.259561 to 1.273133. Agreement counts include matching masks. The cold clause ledger indexes the saved-layout replay with `DSSJ?`. The separate `DSSJL` replay supplies L at projection position 216. [All 13 replays](evidence/search/ink-alternatives.tsv) · [Image notes](evidence/cold/INK_NOTES.tsv) · [Cold clause ledger](evidence/cold/phrases.tsv)

## Provisional message

The inner text appears to say that a Glavprofobr requisition has been processed and that list no. 7 for physics apparatus is still needed. It puts the cost at about 100 million marks and asks for an immediate transfer of at least 25 million marks for the order. The receipt reference seems to include 486 and 6,236, with their relationship open. The currency is called marks in the projection. The estimate and request give no payment record. The ledger keeps the damaged clauses and figures visible. [Frozen Russian and English](evidence/reading/READING.md) · [Literal 364-slot projection and proposed spans](evidence/reading/spans.frozen.tsv)

The documentary context supports the office’s existence and financial remit. The checked diplomatic editions and catalogue searches yielded no exact earlier reading or the specific requisition and list. The State Archive of the Russian Federation’s Glavprofobr fond A-1565 lists a 1920 general ledger, a lead for an independent financial witness. A second reception would test the hypothesized missing group. [Founding decree](https://www.istmat.org/node/40948) · [Fond description](https://libinfo.org/index/index.php?id=392) · [Credit roster](CREDITS.md)

## Offline reproduction

From this folder, use Python with NumPy available in isolated mode, Clang with C++17 and a local cyphersolver tree containing the hashed model inputs. The two tested environments were arm64 macOS with Apple Clang 21.0.0 and libc++, Python 3.12.16 with NumPy 2.3.5 and Python 3.9.6 with NumPy 2.0.2. The original `std::shuffle` sequence can vary with the C++ standard library. The model table uses little-endian float32.

```sh
shasum -a 256 -c SHA256SUMS
export GIT_NO_LAZY_FETCH=1
python3 -IB replay.py /path/to/local/cyphersolver /path/to/new/output-directory
```

The script rebuilds and hashes the model, verifies both frozen transcriptions, checks the literal and single-gap results, and regenerates the exact 43,200-row frame with a checked digest. It then compares every field in the 30 archived layouts and all 100 C++ control rows and verifies the bilingual span ledger. The frame, table and compiled scorer are generated locally on demand. [Replay script](replay.py) · [Frame checksum](evidence/search/frame.sha256) · [Historical C++ scorer](evidence/search/controls.cpp) · [Model recipe](model/model.py) · [Model input hashes](model/source-hashes.txt)
