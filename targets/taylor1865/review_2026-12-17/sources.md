# Reproduction and sources

Run from this directory with Python 3. The first three commands use the library bundled with Python. The two comparison scripts read the OCR files listed below. The last command requires Pillow and the original 0056 JPEG.

    python3 -B lee.py
    python3 -B audit.py
    python3 -B winter.py
    python3 -B corpus.py /path/to/ocr
    python3 -B print_search.py /path/to/ocr
    python3 -B faint.py /path/to/0056.jpg

The corresponding .out files preserve the run. The aligned words were proposed with the aid of the keys. All vocabulary and phase comparisons are exploratory. No new held-out data or independent human review is claimed.

## Manuscripts

U.S. National Archives, RG 109, chapter II. Use the original file dimensions and coordinates from the upper left. Images remain at NARA. The manuscript page numbers and scan frame numbers differ. The April 11 upper sign positions are listed in [the earlier letter table](../fr0046a_2026-12-06/v11-0046a-maury_transcription.txt).

- [Vol. 196, 45485022](https://catalog.archives.gov/id/45485022). Replace 0068 with the four-digit frame in [this original](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0068.jpg).
- [Vol. 11, 12127054](https://catalog.archives.gov/id/12127054). Replace 0046 in [this original](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0046.jpg).
- [Vol. 10, 16878212](https://catalog.archives.gov/id/16878212). Replace 0060 in [this original](https://catalog.archives.gov/medialive/12/8782/16878212/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-010/chapter-2-volume-10-0060.jpg).

Selected SHA-256 digests follow. Page overview screening included vol. 10 frames 0057–0070, vol. 11 frames 0028–0076 and vol. 196 frames 0003–0017 and 0062–0069. Overview screening can miss short passages and faint writing. These are neither exhaustive inventories nor negative findings for the remaining pages.

    10  0060 652d13c85b39a66e052341b709fca5427605e18f1ae9d9b63c37c215f4a28fb9
    11  0044 745f5913e6e44a27c544e0ce4c4165efeb464d007dde41b491e64b342ddb21b1
    11  0045 a9afc23ed8708cc3af28e57f3e00343afe86aa673c408e85104da918a68759a6
    11  0046 d458c966d1339199f2b715d406e61d42dd7648779d6df8e9987180f32fed77f7
    196 0006 3a81887eb855bb6512528ce63e5a7d283ab9bb9fad5d871e82b8815342530618
    196 0007 68b68c2deed5f4c85245fd97df746bfe0504c2002cf5fdb3b8099fa30900fbf7
    196 0008 be5df7a042baebd8b1db181a98e42a3bb91a9620d1492b342936d4a01aaf95b2
    196 0010 4a7bb0a617aa91005bea66f3dabf3cb74c5cf16192f077ee6e0cb698222b5951
    196 0011 cfe3dc82a92829c7bb92595a0cb528e26e7af0ebf28b9a059287ce77e4ac775a
    196 0022 259689fa72ba2d2caa435287ccddeb266a7cbd5d370aa03b96e572ca7aa9f01b
    196 0053 b62f1d1cba850e5389b3386b541d88065f6684be507f32f8ba44e07d41d8cb07
    196 0056 b0e66c83d35474766226bc2bd2b3715b7a73b29eb20acb6b9a8a2aaa9d72d550
    196 0068 0d402d89c63640f3ab8fb0f28dc54262f27dfe6ac5403ddf0496cd58aca6722b
    196 0071 d575a1c4bc44e1a2e3ce137a8258b6895dd9d5ede4145a10b05836b41f21459c

## Printed comparison

The five vocabulary inputs are Internet Archive OCR files for Official Records series I [47/2](https://archive.org/download/warofrebellion014702rootrich/warofrebellion014702rootrich_djvu.txt), [47/3](https://archive.org/download/warofrebellion014703rootrich/warofrebellion014703rootrich_djvu.txt), [49/1](https://archive.org/download/warofrebellion014901rootrich/warofrebellion014901rootrich_djvu.txt), [49/2](https://archive.org/download/warofrebellion014902rootrich/warofrebellion014902rootrich_djvu.txt) and [52/2](https://archive.org/download/warofrebellion015202rootrich/warofrebellion015202rootrich_djvu.txt). The prior-print check additionally uses [45/2](https://archive.org/download/warofrebellion014502rootrich/warofrebellion014502rootrich_djvu.txt) and [46/2](https://archive.org/download/warofrebellion014602rootrich/warofrebellion014602rootrich_djvu.txt). Both scripts check SHA-256 before reading. Joins before lowercase letters remove a hyphen and whitespace. Uppercase A–Z runs include OCR errors, page furniture, names and abbreviations.

## Community inputs

[Johansson ledger](https://raw.githubusercontent.com/OrjanLax345/computational-philology-cryptanalysis/main/02_historical_cryptanalysis/early_modern_wave2/data/results_civilwar_sforza.json), target id_681_richard_taylor_1865. SHA-256 on 17 December was 36296d89cd9ecf134e74d580405b4925617a6a6d04b2103d530166f9804ae2f5. The relevant segment is copied into audit.py. The other inputs are in the [blind readings](../blind_2026-11-15/reading_tables.md), [review](../dudout/sign_check_2411/README.md) and [6 December folder](../fr0046a_2026-12-06/).

For the November test, copy [verification](../blind_2026-11-15/rally_key/verification/) to a temporary directory and run python3 -I run_verify.py there. Compare results_verify.json and results_verify.txt to the originals. The local /usr/share/dict/words had SHA-256 be41ad97963bf8dabedd5871d5d691596175269d540956b0f9965a885c2bbab9. The original script uses OURNAVYOURPRIDE in its historical controls. The new comparisons here use THENAVYOURPRIDE as in nov9_analysis.py.

## Expanded screen

The [index](frames.tsv) records 234 distinct JPEGs by volume, frame and SHA-256. Use the URL templates above. After the first pass described earlier, overview screening extended to vol. 10 frames 0001–0071, vol. 11 frames 0001–0081 and vol. 196 frames 0001–0082, inclusive of covers. The attempted next numbered JPEG in each sequence returned HTML. The selected references are pointers to alignments in this folder or the parent target. A dash is no reference recorded. It is not a finding that no cipher can be present. The separate collections' frame numbers overlap.

Run the additional commands from this directory. The first two use the standard library alone. The next four use all seven text files above. The last two take the vol. 11 original and need Pillow, plus NumPy for shapes.py. See [further.md](further.md), [april.md](april.md) and the [March section](README.md#march). The image crops, source files and rendered HTML stay outside the repo.

    python3 -B further.py
    python3 -B personnel.py
    python3 -B march.py /path/to/ocr
    python3 -B vocab.py /path/to/ocr
    python3 -B leave_one_out.py /path/to/ocr
    python3 -B stress.py /path/to/ocr
    python3 -B shapes.py /path/to/0046.jpg
    python3 -B sheet.py /path/to/0046.jpg /path/to/output 6811217

## Additional checks

For [the follow-up](followup.md), use [the 17 digests](ranking.sha256). The local name or013802.txt denotes [the I/38/2 OCR](https://archive.org/download/warofrebellion013802rootrich/warofrebellion013802rootrich_djvu.txt). Substitute the corresponding six digits twice for each comparison volume. The scripts accept the listed short name or the original Internet Archive filename. Retain the plan files as-is, including line endings. Run from this directory. Only the two image commands below require Pillow and NumPy. Use the originals from volumes 10 and 11.

    python3 -B phase.py /path/to/ocr
    python3 -B pairs.py /path/to/ocr
    python3 -B shorter.py /path/to/ocr
    python3 -B ranking.py /path/to/ocr
    python3 -B repeat.py /path/to/ocr
    python3 -B january.py /path/to/vol10/0056.jpg
    python3 -B april_forms.py /path/to/vol11/0044.jpg /path/to/vol11/0045.jpg

The corresponding .out files preserve standard output. The 100 shuffles use Python's random.Random(681).sample separately for each transcription. Keep the image and OCR inputs outside the repository.

For the [five selected line transcripts](selected.txt), selected.py uses the standard library. The 9 March image comparison uses NumPy and Pillow.

    python3 -B selected.py
    python3 -B adams.py /path/to/vol196/0056.jpg

For the [unrestricted key comparison](key_check.md), run these standard-library scripts with the same 17 files. The gains used in combined.py are from the maxima in global_key.out. Recalculate them if changing the vocabulary or input.

    python3 -B global_key.py /path/to/ocr
    python3 -B combined.py /path/to/ocr
    python3 -B ticks.py /path/to/ocr
