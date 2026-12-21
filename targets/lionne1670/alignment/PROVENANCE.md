# Provenance of the files copied from the local working folder

Hashes are SHA-256. "Original" is the file in the working folder where the work was done; "published" is the file in this folder. Every file that is hashed (in `PREREG.md`, `frozen/SHA256SUMS`, or read by a script) is published byte for byte as in the working folder. Not published: the unused copy `scripts/subtest2.py` (the protocol says it was not used here), `frozen` duplicates, and the French originals of `RESULTAT.md` (rewritten in English as `RESULT.md`) and `LOG.md` (English rendering in `LOG.md`).

| File | Status | Original sha256 | Published sha256 | Note |
|---|---|---|---|---|
| `alignment/PREREG.md` | identical | 399d8e4840852ef84a0ee30396576c660f8a31b76cbdddb9bd004096467eecf6 | 399d8e4840852ef84a0ee30396576c660f8a31b76cbdddb9bd004096467eecf6 |  |
| `alignment/frozen/consensus-strict.txt` | identical | 659fe7e77e96262efda2cc92b22b51f18dbb6922a56ee2411eb46b14d95e28f7 | 659fe7e77e96262efda2cc92b22b51f18dbb6922a56ee2411eb46b14d95e28f7 |  |
| `alignment/frozen/lecteurA_NOMBRES.txt` | identical | 5821e5dfa39fda98160d426817018be9cf64b7388defca8a807facdf725e8bb3 | 5821e5dfa39fda98160d426817018be9cf64b7388defca8a807facdf725e8bb3 |  |
| `alignment/frozen/lecteurB_NOMBRES.txt` | identical | 6aa53d195c689b1eb29ac980f8a7c2421080c3012e050f04ddb3f98e086443b2 | 6aa53d195c689b1eb29ac980f8a7c2421080c3012e050f04ddb3f98e086443b2 |  |
| `alignment/frozen/CLAIR-INTERLIGNE.txt` | identical | 8d432dd35419c0c489878a201f6abd5bdc66d0bab85e8ddb5beb3c28defdcf17 | 8d432dd35419c0c489878a201f6abd5bdc66d0bab85e8ddb5beb3c28defdcf17 | header line 3 names the image files (not published) |
| `alignment/frozen/SHA256SUMS` | identical | c8e7706b042221079fd2ee71f6a1b83c3f6c06e5b64c1b6ea486d3106f8da07a | c8e7706b042221079fd2ee71f6a1b83c3f6c06e5b64c1b6ea486d3106f8da07a |  |
| `alignment/scripts/align_lib.py` | identical | ae7154b1984fe4001e2cb58b5a1e98ad87c45d060cddd08f1032bc5d56eb268c | ae7154b1984fe4001e2cb58b5a1e98ad87c45d060cddd08f1032bc5d56eb268c |  |
| `alignment/scripts/run_mesure.py` | identical | 9c23415a05136872091587fb19643cd86087b420502c742c9993ac937df565d1 | 9c23415a05136872091587fb19643cd86087b420502c742c9993ac937df565d1 |  |
| `alignment/scripts/subtest_cv.py` | identical | 8df08f54ec51fb1d4aadc5471908949c0ed6ba24f45d46c3a754276a874b0227 | 8df08f54ec51fb1d4aadc5471908949c0ed6ba24f45d46c3a754276a874b0227 |  |
| `alignment/scripts/key_post.py` | identical | 42d2a15c4389aa10c0d2568a58512eda62d8ec6d59fbd8eb48f8022e5386c4f5 | 42d2a15c4389aa10c0d2568a58512eda62d8ec6d59fbd8eb48f8022e5386c4f5 |  |
| `alignment/sortie/mesure.json` | identical | 7270ebce434166ef2754d689fcc96ce39f42868619988af2f09e607a6c1bdc06 | 7270ebce434166ef2754d689fcc96ce39f42868619988af2f09e607a6c1bdc06 |  |
| `alignment/sortie/mesure.stdout.txt` | identical | 770109e8b6c997a2aa0233adde882ec4d4562e5bbe82d4b60150ce22bc87ccf4 | 770109e8b6c997a2aa0233adde882ec4d4562e5bbe82d4b60150ce22bc87ccf4 |  |
| `alignment/sortie/mesure.stderr.txt` | identical | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | empty |
| `alignment/sortie/subtest_cv.txt` | identical | 0ecd0019e0384db6289de8788f8eadbec46d36457140b90a8c08378d4a62d01d | 0ecd0019e0384db6289de8788f8eadbec46d36457140b90a8c08378d4a62d01d |  |
| `alignment/sortie/key_post.stdout.txt` | identical | 55c0a7fa4b8a5f0d225f9bdd4bc339362d4259d2b2b4059c08c96c01a9f66fea | 55c0a7fa4b8a5f0d225f9bdd4bc339362d4259d2b2b4059c08c96c01a9f66fea |  |
| `alignment/KEY-PARTIELLE.tsv` | identical | 3ce89527ba1ed6ed9afac67a7c1bb6a017a394751d2595878693efabd1853f78 | 3ce89527ba1ed6ed9afac67a7c1bb6a017a394751d2595878693efabd1853f78 | raw output, French labels |
| `scripts/consensus_nombres.py` | identical | ba2470c97a49b49748470b8d2d799661aedac12353d110e694b7f58458722161 | ba2470c97a49b49748470b8d2d799661aedac12353d110e694b7f58458722161 | the original, French comments; reads fixed paths of the local folder, so it does not run as is from this repository |
| `scripts/consensus_nombres_args.py` | ADAPTED COPY (not in the working folder) | n/a | e442886338549c6dd65e87886237673a5e5dda1095d27ce41d6d09aae8d00c5f | adapted copy, not hashed in the protocol: paths and output directory from the command line, logic unchanged; its output was checked identical to `alignment/frozen/consensus-strict.txt` |

Local originals not published: `RESULTAT.md` sha256 f0e392df7fad00e3056dfdf3337f8cb2226dcd0dec3efff4d1c272e4e75c592c, `LOG.md` sha256 aa2372a18bdb5334a3686da5ecb41d145b2c6d6f33a5c61e067111c342ef5243, unused `scripts/subtest2.py` sha256 fa8e4c81a8eced9655e07c4959220b05eee1af8af6ac03b151910919b69601df.

The protocol (`PREREG.md`, sha256 399d8e48..., in `PREREG.sha256`) is published byte for byte, and so is `frozen/SHA256SUMS`, which is the working folder's file.

`epoch_clear.txt` (sha256 4a7cb873...) is a derived, non-hashed copy of `alignment/frozen/CLAIR-INTERLIGNE.txt` with two English header lines added and header line 3 shortened (it does not repeat the image file names); the other lines are identical.
