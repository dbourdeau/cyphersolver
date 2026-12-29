# Provenance of the files copied from the local working folder

Hashes are SHA-256. "Original" is the file in the working folder where the work was done; "published" is the file in this folder. Every file that is hashed (in `PREREG.md`, `PREREG.sha256`, `frozen/SHA256SUMS`, or read by a script) is published byte for byte as in the working folder. Local French originals not published here: `RESULTAT.md` (rewritten in English as `RESULT.md`) and `LOG.md` (English rendering in `LOG.md`); `PREREG.md` is published in French, unchanged, with `PREREG.en.md` as English summary.

| File | Status | Original sha256 | Published sha256 | Note |
|---|---|---|---|---|
| `alignment/PREREG.md` | identical | fb529323e7229cb05d18ae8c6b572941f7fea0580d33651e8eddcb6eaf922f02 | fb529323e7229cb05d18ae8c6b572941f7fea0580d33651e8eddcb6eaf922f02 | the hashed protocol |
| `alignment/PREREG.sha256` | identical | 72132b3d2eb0467797720fb39f63aaca57c20d1b8b4475df3765704e64249c2a | 72132b3d2eb0467797720fb39f63aaca57c20d1b8b4475df3765704e64249c2a | holds fb529323... |
| `alignment/frozen/consensus-strict.txt` | identical | 775bf26df4734605d576ff5584bbdad95b9b2c6e9b00df0b1cfd3dcba5409e3e | 775bf26df4734605d576ff5584bbdad95b9b2c6e9b00df0b1cfd3dcba5409e3e |  |
| `alignment/frozen/CLAIR-INTERLIGNE.txt` | identical | 76fd7af6c23126fac47e409220ed508b597a05d78b232bd0f3011ace3d1dca8f | 76fd7af6c23126fac47e409220ed508b597a05d78b232bd0f3011ace3d1dca8f |  |
| `alignment/frozen/desaccords.tsv` | identical | 341601a6c8a7c624395a561e752d35555b048e7cdb77f540060dcb84df213b86 | 341601a6c8a7c624395a561e752d35555b048e7cdb77f540060dcb84df213b86 |  |
| `alignment/scripts/align_lib.py` | identical | b4ea0de9fb43322ffd209102cca21601ccae485bf9de101639f51e2b478b00d7 | b4ea0de9fb43322ffd209102cca21601ccae485bf9de101639f51e2b478b00d7 |  |
| `alignment/scripts/run_mesure.py` | identical | 890a79742de761395c7916278fe7a10cf1af02fb93ab6d9e9e6dfb4ea5f76f16 | 890a79742de761395c7916278fe7a10cf1af02fb93ab6d9e9e6dfb4ea5f76f16 |  |
| `alignment/scripts/subtest.py` | identical | d9add78e028e7b37115b383ecf536df1c9aa271c83d866e9d1817287b4065c5e | d9add78e028e7b37115b383ecf536df1c9aa271c83d866e9d1817287b4065c5e |  |
| `alignment/scripts/subtest2.py` | identical | fa8e4c81a8eced9655e07c4959220b05eee1af8af6ac03b151910919b69601df | fa8e4c81a8eced9655e07c4959220b05eee1af8af6ac03b151910919b69601df |  |
| `alignment/scripts/key_post.py` | identical | 2eff9d769a5be908e5f5419b382cd4916e822101f3302632d9871f1031ce3cf3 | 2eff9d769a5be908e5f5419b382cd4916e822101f3302632d9871f1031ce3cf3 | post hoc; not in the protocol hash list |
| `alignment/sortie/mesure.json` | identical | 060ca1571379f7eb8accd233fd82d495254af8d310b871cdbbca72c603d0dd49 | 060ca1571379f7eb8accd233fd82d495254af8d310b871cdbbca72c603d0dd49 |  |
| `alignment/sortie/mesure.stdout.txt` | identical | bc93b1128c3950b247f2eb25a5624fce5fa542293f18dd66f6c15a62e0d4abf6 | bc93b1128c3950b247f2eb25a5624fce5fa542293f18dd66f6c15a62e0d4abf6 |  |
| `alignment/sortie/mesure.stderr.txt` | identical | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | empty |
| `alignment/KEY-PARTIELLE.tsv` | identical | 307c7a0d13746f4f9690fa142b4dbdcbfd15054b69bca8e129a55373603d6df3 | 307c7a0d13746f4f9690fa142b4dbdcbfd15054b69bca8e129a55373603d6df3 | raw output, French labels |
| `scripts/consensus_nombres.py` | identical | dd8b7c827f9bd361baf0d6c3251c7fc529f9f7757aa18d1a71ad933386770b09 | dd8b7c827f9bd361baf0d6c3251c7fc529f9f7757aa18d1a71ad933386770b09 | the original, French comments; reads fixed paths of the local folder (`lecteurA/NOMBRES.txt`, `lecteurB/...`, `consensus/`), so it does not run as is from this repository |
| `scripts/consensus_nombres_args.py` | ADAPTED COPY (not in the working folder) | n/a | e7aef948ca48b181410cf5ffaac50a80096ebb3a429babcf159725e9ad8b0f40 | adapted copy, not hashed in the protocol: paths and output directory from the command line, logic unchanged; its output was checked identical to `alignment/frozen/consensus-strict.txt`, `desaccords.tsv` and `readers/consensus_stats.json` |
| `readers/readerA_numbers.txt` | identical | 2b39f5a7cea755db2592f403f2d34e27e14b9a7f10ed42f3daaa8bbdf541acc9 | 2b39f5a7cea755db2592f403f2d34e27e14b9a7f10ed42f3daaa8bbdf541acc9 | its first line names the image files (not published) |
| `readers/readerB_numbers.txt` | identical | 6358520643e575056fcfa5f666c1143db3ac3e280e42df2a3458bb879d429ab6 | 6358520643e575056fcfa5f666c1143db3ac3e280e42df2a3458bb879d429ab6 |  |
| `readers/disagreements.tsv` | identical | 341601a6c8a7c624395a561e752d35555b048e7cdb77f540060dcb84df213b86 | 341601a6c8a7c624395a561e752d35555b048e7cdb77f540060dcb84df213b86 |  |
| `readers/consensus_stats.json` | identical | 9b7fafbf2d979f037a0815aedc924f584d195d5832c5274c810cccea44b073b6 | 9b7fafbf2d979f037a0815aedc924f584d195d5832c5274c810cccea44b073b6 |  |

Local originals not published: `RESULTAT.md` sha256 99280406eca50cd71fa22eed95bf1b732cd23432be68a44b090e3dbb3adeef66, `LOG.md` sha256 24578ef9e71537da6eed02923d9eec9ab335929a0e7c01c2e6b1c65adcb002f0.

The protocol `PREREG.md` (sha256 fb529323..., in `PREREG.sha256`) is published byte for byte, and the run's own check (`run_mesure.py`, `replay_mesure.py`) compares it with `PREREG.sha256`.

`epoch_clear.txt` (sha256 54c9e1af...) is a derived, non-hashed copy of `alignment/frozen/CLAIR-INTERLIGNE.txt` with three English header lines added; its body was identical to the frozen file until 30 Dec 2026, when lines 3, 4, 10 and 12 were corrected in the copy after a new look at the image (`NOTES.md`). The frozen file and the measurement are unchanged.

The planned human proofreading sheet and the clear-text reader's working notes are not part of this folder.
