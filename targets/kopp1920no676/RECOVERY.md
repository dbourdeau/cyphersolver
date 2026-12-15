# Fixed order and controls

Run `python3 -IB replay.py` from this target folder. It uses only files in the target. `--write` regenerates the four derived tables and the rechecked trial stream. The original saved fit and reader records remain fixed. [Key](key.json) · [Literal source](source-cells.txt)

The key gives the zero-based **wire block index for each plaintext column**. Determine the ragged column lengths from the trial length and the plaintext column index. The first ten plaintext columns are one character longer at length 764. Read each wire block in the key’s order into its assigned plaintext column and read the rectangle by rows. The inverse visits those same columns in wire order and reproduces the selected wire, including the masks. The same inverse check runs on both preserved inputs and every tested layout. [Initial trial](evidence/fitted-wire.txt) · [Rechecked trial](evidence/fitted-wire-rechecked.txt) · [Cell map](evidence/projection-map.tsv)

The trial called `later0` omits the visible first Y of `YTEDSQ` and the earlier `SOPVI ABOIS` pair. It places five masks after source cell 146 and one each after cells 302 and 605. The five typed dots stay in the source and the trial. The complete source and the 775-place spatial grid preserve all visible glyphs. The image alone leaves the proposed omissions open. The figure sequence `04764` gave a trial-length hypothesis. [Layout edits](evidence/layout-edits.tsv) · [Grid of the witness](evidence/space-grid.txt)

The fixed-order alternatives retain either of the two near-repeated pairs and omit the first, second or sixth glyph of `YTEDSQ`. All six tested 764-position layouts preserve the same seven exact anchor types. Relative to `later0`, the alternatives differ at one to eight positions. The unchanged 768-position first transcript preserves none of the seven anchors with this order. The anchors are `ZAKAZAL`, `MOLOTILOK`, `PIATQSOT`, `DOSTAVKA`, `DEKABRIA`, `VYSYLAEM`, and `BERLIN`. They come from this message and measure sensitivity of the fit to the preparation. [Alternative layouts](evidence/variants.tsv)

The exploratory screen examined widths 12–35 in several layouts. The saved `stable.tsv` rows for `6758later0` record the selected fit **0.575376** and 19 same-width shuffled refits with a maximum of **−0.146417**. The job specifies width 26, 50,000 iterations and 15 restarts. This is a retrospective comparison on the selected layout. The file records the fitted order and projection for each trial. The local replay audits those saved figures and again applies the selected order. The selection screen and language-model search are earlier work. [Saved job](evidence/stable-job.txt) · [Selected and shuffled rows](evidence/stable-6758.tsv)

## Rebuilding the score comparison

The model uses the published Stomoniakov corpus and earlier Russian readings. The [input hashes](recovery/source-hashes.txt) identify the versions used. The original comparison ran with Apple Clang and libc++. Other standard libraries can produce different pseudorandom permutations. The fixed replay above checks the preserved trials without compiling anything.

Run from the target directory with NumPy installed. All generated files go into a temporary directory.

```sh
set -eu
tmp=$(mktemp -d)
mkdir "$tmp/streams"
cp evidence/fitted-wire.txt "$tmp/streams/6758later0.txt"
cp evidence/stable-job.txt "$tmp/job.txt"
LC_ALL=C sort evidence/stable-6758.tsv > "$tmp/expected"
python3 -B recovery/model.py ../.. "$tmp/marginal.bin"
cp recovery/model-hash.txt "$tmp/"
c++ -std=c++17 -O3 -march=native recovery/fit.cpp -o "$tmp/fit"
(cd "$tmp" && shasum -a 256 -c model-hash.txt && ./fit 4 marginal.bin < job.txt > refits.tsv && LC_ALL=C sort refits.tsv > actual && cmp expected actual)
```
