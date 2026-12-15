# Reproduce the ELLA candidate and controls

From this folder run `shasum -a 256 -c PACKAGE_SHA256.txt` and `python3 -IB replay.py`. It validates both historical freezes, the 138 ink groups, the complete 734-position trace and both bilingual texts. The rank in `key.json` maps each plaintext column to a zero-based wire-block rank. Pad the wire after observed position 420 with 45 unknowns, fill the 26 ragged columns in wire order and read by rows. The first six plaintext columns have 29 cells. The remaining twenty have 28. The inverse removes the masks to recover all 689 observed letters. The stored key is provisional. [Key](key.json) · [Literal wire](ciphertext.txt) · [Projection](decryption.txt)

The repository adapter compares the 117 lexical spans. The 67 exact spans reproduce their fitted letters directly. The 48 restored and two unresolved spans are explicit holes in the adapter. The repository comparator labels those holes as 43 unread and seven with no value. Its displayed rate excludes the seven no-value spans. It also excludes 26 separators and four protocol spans from the lexical ledger. The full marked editorial proposals remain in the Russian and English files and the frozen segmentation. [Frozen positions](evidence/frozen/cold/COLD_POSITIONS.tsv) · [Position trace](evidence/POSITION_TRACE.tsv)

## Seeded refits and fixed-order diagnostic

Use an offline DB checkout with the 19 hashed model inputs, Python with NumPy available in isolated mode, and Clang with C++17. The recorded refits were reproduced on arm64 macOS with Apple Clang and libc++. A different C++ standard library may generate a different shuffle for the same seed. The model digest is for a little-endian float32 table. The compiling wrapper writes only to the new run directory.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-run
python3 -IB recovery/controls.py /path/to/new-run/marginal.bin
```

| Search | Observed result | Control or limit |
| --- | --- | --- |
| `next6701`, unpadded widths 11–34, 48 trials | Best archived fit **−0.0452279** at width 31 | Best one-per-width shuffle **−0.0642327**. Direct application of the later width-26 order to the unpadded text scores **−0.750867826**. |
| `ella`, 45 inserted masks and widths 16–35, 40 trials | Width **26** at **420**, score **0.973710797**. Next historical width 35 at **0.0805224**. | Each width is paired with a shuffled refit. Move the gap in five-cell increments. |
| `elladeep`, width 26, 40 trials | Same historical projection, rank and seam at **420** | Highest of **39** shuffled refits **−0.0485737**, at offset 580 in trial 23. The comparison is conditional on the selected width and hypothesized length. |
| `ellashift`, fixed rank, 690 placements | At **419**, **0.97795291**, two changed cells versus the seam. At **420**, **0.97371080**. | The best five offsets are 419, 420, 418, 422, and 421. **726/734** cells and **65/67** exact spans are common to all five. |

Keep the physical seam for the displayed interpretation. Candidate 419 is within `HIMTI` and only changes two proposed readings. Moving the masks within the same fitted model supplies no independent evidence of a missing group. The retained unpadded console excerpt reports different summary scores from the hashed job records. It is an earlier unverified summary, with the reported statistics taken from the reproducible `next6701.tsv`. [Archived console excerpt](recovery/earlier-console.log) · [Unpadded trials](recovery/next6701.tsv) · [Width screen](recovery/ella.tsv) · [Selected-width refits](recovery/elladeep.tsv) · [All fixed-rank offsets](recovery/ellashift.tsv)

The marked interpretation describes what the telegram appears to allege. The test compares structured and shuffled input to the same period language model. It supplies no independent historical attestation of the allegations or of the exact message text. [Published-method sources](PRIOR_ART.md) · [Frozen interpretation](evidence/frozen/cold/COLD_READING.md)
