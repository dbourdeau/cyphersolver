# Speyer & Co. Private Cable Code Additions (1905–1906)

**License:** All tables, transcriptions, documentation, and verification code in this directory are released under the **MIT License** (see `LICENSE`).  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), Sección 2a (`1905.12`, `1906.9`, and cross-witness `1904.11.61`). **No CEHM images are embedded or redistributed**; source scans are identified by shelfmark and SHA-256 digest only.

This directory consolidates issues **`#2985`**, **`#2998`**, and **`#3001`** into one self-contained extension beside `targets/limantour1905/` without modifying `key_frozen.tsv`, `key.tsv`, `pairs.tsv`, or `NOTES.md`.

Corrected at integration (PR #3036, 22 Dec 2026): `pachtkorn` (1906.9.13 p. 1, first given as pachthorn), `honening` = 26 September without the ambiguity mark, and a remark on 1906.9.54 taken out. The check on the images is in [`../speyer1905_1906/README.md`](../speyer1905_1906/README.md).

## Files

| File | Contents |
|---|---|
| `key.tsv` | **558** unique codewords (`557` from `#2985/#2998/#3001` + `salzhecht` cross-witness from `1904.11.61`). Columns: `code_word`, `value`, `telegram`, `decode_image`, `status`, `notes`. |
| `transcriptions.tsv` | Full verbatim ciphertexts and contemporary decodes of all **18** telegrams (`#2985`: 3, `#2998`: 10, `#3001`: 5). |
| `supplement_lists.tsv` | All **7 typed supplement lists** (**222** new codewords) + **3** typed amendments (List No. 12) + **7** page-level notes/alterations (Lists No. 7, No. 10 p. 621, No. 11) = **232** rows. |
| `replay.py` | Standalone zero-dependency MIT verification script (`REPLAY_OK: 0 errors`). |
| `LICENSE` | MIT License. |

## Summary of Review Adjustments

1. **Frozen-key corrections (`key_frozen.tsv` left untouched; recorded here with `status = CORRECTS_FROZEN`):**
   - `schrank` = **`quotation`** (frozen row had `will agree [quotation]`, `12.22`; matches `table_1904.tsv`).
   - `ravines` = **`French Government`** (frozen row had `French`, `12.22`; matches `table_1904.tsv`).
   - `subtenses` = **`we have written`** (fixes frozen split `we have`, `12.53`).
   - `suedpoles` = **`you`** (fixes frozen split `written you`, `12.53`; matches `table_1904.tsv`).
2. **`poemones` correction (`#3001`):** Corrected to **`correspondents'`** — `1906.9.59 p. 3` decode reads `"their and european correspondents' offices"`, matching `table_1904.tsv` (`correspondent's`). No difference to report.
3. **`12.31` accounting:**
   - **2** words attested as written: **`rogueship = meeting`** (`1906.9.51 p. 2`, `1906.9.59 p. 1`) and **`salzhecht = Paris`** (`1904.11.61 p. 1`; the code has two words for Paris: `outlast` and `salzhecht`).
   - **1** word supported through another ending: **`stralings`** via **`stralinged = refer to our wires of`** (`12.26 p. 1`).
   - **4** remaining candidates (so `12.31`'s reading share does not change yet).
4. **`1906.9.13 p. 7` overtypes:** `"section 6"` and `"II & J"` are typed over on the image and marked **unclear** rather than as clerk errors.
5. **Supplement sheet terminology:** All 7 supplement sheets are **typed lists / typed sheets**.

## Seven Typed Supplement Lists (`supplement_lists.tsv`)

| List ID | Date | Effective Date | CEHM Image(s) | Entries | Extra Notes |
|---|---|---|---|---:|---|
| Unnumbered (2 Mar 1905) | 1905-03-02 | 1905-03-02 | `CDLIV.2a.1905.12.16.0001.jpg` | 21 | pp. 32–341 |
| No. 6 | 1905-07-14 | 1905-07-14 | `CDLIV.2a.1905.12.77.0001.jpg` | 7 | pp. 92–132 |
| No. 7 | 1905-07-14 | 1905-07-14 | `CDLIV.2a.1905.12.77.0002.jpg` | 16 | + 4 page alterations (pp. 43, 67, 75, 602) |
| No. 9 | 1906-01-12 | 1906-02-01 | `CDLIV.2a.1906.9.2.0002.jpg` | 47 | — |
| No. 10 | 1906-04-12 | 1906-05-01 | `CDLIV.2a.1906.9.18.0002.jpg` | 28 | + p. 621 routing note |
| No. 11 | 1906-07-12 | 1906-08-01 | `CDLIV.2a.1906.9.41.0002.jpg` | 46 | + pp. 622–623 routing notes |
| No. 12 | 1906-12-11 | 1907-01-01 | `CDLIV.2a.1906.9.55.0002.jpg; 0003.jpg` | 57 | + 3 typed amendments (incl. `melodizing` -> `George W. Wickersham`) |
| **Total** | | | | **222** | **+ 3 amendments + 7 page notes/alterations** |

## Verification

Run from `targets/limantour1905/speyer1905_06/`:

```bash
python replay.py
```

Checks schema, row counts, duplicate keys, all 4 `CORRECTS_FROZEN` entries, `poemones = correspondents'`, `12.31` accounting, `9.13 p. 7` overtype markings, `9.59` wording, `11/11` `h*` dates/years monotonicity (`hawbuck`–`hidebound`, `highland 1904 < hilarating 1909 < hipocras 1926`), and read-only cross-checks against `../key_frozen.tsv`, `../key.tsv`, and `../speyer1904/table_1904.tsv` when run inside the repository tree.

## Source Image SHA-256 Manifest (72 Deduplicated CEHM-Carso Scans)

| CEHM Filename | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1904.11.61.0001.jpg` | 1,423,955 | `470f5cb3a4158e00ec74c531c19c5b64b0fee527c2c6b726a65f0a01532b5b8f` | #2998: Cross-witness: 1904.11.61 p1 (salzhecht=Paris, PR #2762 S1) |
| `CDLIV.2a.1904.11.61.0003.jpg` | 1,301,986 | `4c3655853e7ae13eb088bc6c26f277da11facb9c6700d2fab15b8d1b09b9a80b` | #2998: Cross-witness: 1904.11.61 p3 typed translation (S1) |
| `CDLIV.2a.1905.12.16.0001.jpg` | 1,011,481 | `31de094872e137fc74acd6144b51ac073e3a9f20b7b84299a03c115d6989b0d8` | #3001: Unnumbered Supplement List (2 Mar 1905, 21 entries, pp. 32-341) |
| `CDLIV.2a.1905.12.23.0003.jpg` | 1,131,239 | `ddefcb8601b3b8982cc392a78accd3fb30787ab1a1acc6741d2b5ed6d7bebb09` | #2985 scan (CDLIV.2a.1905.12.23.0003.jpg) |
| `CDLIV.2a.1905.12.24.0001.jpg` | 1,000,481 | `e395bf0fbd97196da35cea39bfdd7d920d029349c9513d6ab37f8f6ec9f06b60` | #2985 scan (CDLIV.2a.1905.12.24.0001.jpg) |
| `CDLIV.2a.1905.12.24.0002.jpg` | 992,288 | `eebc9aa14cf745c7e124fa26a13a8ff063c83069973891b5682a3613d2705d21` | #2985 scan (CDLIV.2a.1905.12.24.0002.jpg) |
| `CDLIV.2a.1905.12.24.0003.jpg` | 1,134,593 | `2fecd42a98ee5fcf64e0cf292cbafa7fb3b777cfba148f6e183312d7bde94422` | #2985 scan (CDLIV.2a.1905.12.24.0003.jpg) |
| `CDLIV.2a.1905.12.26.0001.jpg` | 1,384,107 | `c7326a626e0aa76863b8bc3489e76cce75da49ba8e9eca567a612d8dd1fe7848` | #2985 scan (CDLIV.2a.1905.12.26.0001.jpg) |
| `CDLIV.2a.1905.12.26.0002.jpg` | 1,170,904 | `c19bbec5b78fcc81b5a4fc2aa414388fdc88712c9ad4184712a7aeae0f9d73b5` | #2985 scan (CDLIV.2a.1905.12.26.0002.jpg) |
| `CDLIV.2a.1905.12.26.0003.jpg` | 1,166,557 | `e2cda075b478199f7c204c6ee6e70d0fa8df29061e564f6834c18985d3c1cce3` | #2985 scan (CDLIV.2a.1905.12.26.0003.jpg) |
| `CDLIV.2a.1905.12.26.0004.jpg` | 1,179,592 | `462e7af2333b004fd27888d813bde4afd47afa999066f4badc3b103fb9809ed4` | #2985 scan (CDLIV.2a.1905.12.26.0004.jpg) |
| `CDLIV.2a.1905.12.26.0005.jpg` | 1,048,104 | `92b4041642e0216146ac1457ff76f977e45589359b194725370700a167b6beaf` | #2985 scan (CDLIV.2a.1905.12.26.0005.jpg) |
| `CDLIV.2a.1905.12.26.0006.jpg` | 1,456,773 | `fbbb1d169aacb6523eac3ca295815421a4f4dc24bb5389a81cb40f098bda6e43` | #2985 scan (CDLIV.2a.1905.12.26.0006.jpg) |
| `CDLIV.2a.1905.12.53.0002.jpg` | 1,001,276 | `8e9b355edfece49a393184e45b96b814b0b8654a1acd1d6923f4924090ab0339` | #2998: Cross-witness: VX 19 (12 May 1905, boundary check) |
| `CDLIV.2a.1905.12.74.0002.jpg` | 900,632 | `17c473a6a76b671d977295fcc9b51acb8adab24dab24c7e0b3d9c2bcdcd85944` | #2998: Cipher telegram No. 92 (7 Jul 1905, 9w) |
| `CDLIV.2a.1905.12.74.0003.jpg` | 711,543 | `d31b319b1844d3a626a1331e10805e941e09624fa0de3696f9c89e91386c7b10` | #2998: Handwritten verso decode of No. 92 |
| `CDLIV.2a.1905.12.74.0004.jpg` | 810,809 | `2f65f8cacf489975872a3c64348c4a90385c1e83c82c944cdf416b064524b5e0` | #2998: Speyer & Co. confirmation letter (7 Jul 1905) |
| `CDLIV.2a.1905.12.76.0001.jpg` | 1,003,544 | `2d973368a76b0c1b3ed3e5d8d73942c5ffbdf4492cd2bea3738424f304143698` | #2985 scan (CDLIV.2a.1905.12.76.0001.jpg) |
| `CDLIV.2a.1905.12.76.0002.jpg` | 894,441 | `2e850720084533182f7ef1edaf0ecc6e67a3b0bf2dee9af465f16640bbac58a1` | #2985 scan (CDLIV.2a.1905.12.76.0002.jpg) |
| `CDLIV.2a.1905.12.76.0003.jpg` | 1,124,975 | `e85d56083046d1e838f899a585baba1732202c13873c5848afd8bfb4a30bb423` | #2985 scan (CDLIV.2a.1905.12.76.0003.jpg) |
| `CDLIV.2a.1905.12.76.0005.jpg` | 943,629 | `003d6483f2f6a6057d3ab0b6eb81d16aa1248e7e06235671e92a946841b52389` | #2998: Cipher telegram No. 80 + pencil decode (20 Jul 1905, 10w) |
| `CDLIV.2a.1905.12.76.0006.jpg` | 960,697 | `fbeded73cba274c0ec0bd32e8babfee27dbf6c1e7d18dbd7f56bd6e388e5df30` | #2998: Typed translation of No. 80 |
| `CDLIV.2a.1905.12.77.0001.jpg` | 825,832 | `d146ba8f097eaea3297d587aa2ec4e9e12145616c0a459ef270efc4dbcd5bc88` | #3001: Official Supplement List No. 6 (14 Jul 1905, 7 entries, pp. 92-132) |
| `CDLIV.2a.1905.12.77.0002.jpg` | 958,428 | `0b5fea5a133473c34e30b9fa1b8353dc5a6e864bd6883378bd26cf5e8502cce8` | #3001: Official Supplement List No. 7 (14 Jul 1905, 16 entries + 4 page alterations) |
| `CDLIV.2a.1905.12.98.0001.jpg` | 813,959 | `8f1f8604b7c18fd172d92359701321262dfbc2b26e2319989359507a1bb5dfa1` | #3001: Cover letter for List No. 8 (13 Oct 1905; enclosure sheet absent in folder) |
| `CDLIV.2a.1905.12.98.0002.jpg` | 1,043,754 | `7703ab055555e74cbd42fa5a8fd5c67b72b34f48549d992a821ac23d9ba9d4f0` | #3001: Acknowledgement of List No. 8 (21 Oct 1905) |
| `CDLIV.2a.1906.9.12.0002.jpg` | 1,489,537 | `12e34e32202ecbadc337be94156fc3d99d7dc2276c406c7fcce7861ce994a7c7` | #2998: Cipher telegram No. 252 (1 Mar 1906, 15w) |
| `CDLIV.2a.1906.9.12.0003.jpg` | 1,551,194 | `75a1f86984b7890241cad9a9a56592e4a9cde48c91542ec5540099458a9641fc` | #2998: Typed translation of No. 252 |
| `CDLIV.2a.1906.9.12.0006.jpg` | 1,444,496 | `2085be7b217f36068f77455bcee2b5e50af304d3c79e38491c08bad5820055e8` | #2998: Cipher telegram No. 199 (5 Mar 1906, 3w) |
| `CDLIV.2a.1906.9.12.0007.jpg` | 1,403,348 | `fca99858a4da9d1a5d73ced115b872905663e6baac4286f8c8be8ab14b9ff686` | #2998: Typed translation of No. 199 |
| `CDLIV.2a.1906.9.12.0008.jpg` | 1,620,528 | `9fe50c91083c25a3e549cb98505873b96199e874ef32110895b2e72ef4cec7ad` | #2998: Cipher telegram No. 215 p1 (5 Mar 1906, 90w) |
| `CDLIV.2a.1906.9.12.0009.jpg` | 1,645,906 | `da683724addcb9ae1172c7cc01738157debc4446e0dfb7760896898e05baa030` | #2998: Cipher telegram No. 215 p2 |
| `CDLIV.2a.1906.9.12.0010.jpg` | 1,467,650 | `0c500eeb808e3aeba0631ffab3267897d626fc24bbfefd51cad35d39edbec569` | #2998: Cipher telegram No. 215 p3 |
| `CDLIV.2a.1906.9.12.0011.jpg` | 1,689,672 | `96e350dbb0b04cb602d49470657e7a7a3fdd331e6601fd5d2f571162f7df4a90` | #2998: Typed translation of No. 215 |
| `CDLIV.2a.1906.9.12.0012.jpg` | 1,508,733 | `11dce98f042b8f36e13833f3ce17fb9ef37c9715fb0bb329d4e937b145c5934e` | #2998: Speyer & Co. confirmation letter (5 Mar 1906) |
| `CDLIV.2a.1906.9.13.0001.jpg` | 1,549,136 | `bb7e9ed31514dcf561cd2f51d51a6022c3abe3cf6fde326fc2d4697691125e4c` | #2998: Cipher telegram No. 201 p1 (6 Mar 1906, 54w) |
| `CDLIV.2a.1906.9.13.0002.jpg` | 1,452,202 | `1af44bf7e316070bbe688fbfdb94ec91f0fcab43d21e8d4da46f77e68cdd31af` | #2998: Cipher telegram No. 201 p2 |
| `CDLIV.2a.1906.9.13.0003.jpg` | 1,600,252 | `bb4998ec83a8d18a6a7c415c4a9d06a3a9556807d9196fd3472a72c00790ea32` | #2998: Typed translation of No. 201 |
| `CDLIV.2a.1906.9.13.0004.jpg` | 1,294,627 | `0b594d785d497201b58f24a27f34ff8a67c52266cadf3d368de0736f5dc25222` | #2998: Speyer & Co. confirmation letter (6 Mar 1906) |
| `CDLIV.2a.1906.9.13.0006.jpg` | 1,572,777 | `119b3d9ec1e15e0159089a20a6d67e99121f42dffe5c727ed321de8e32d8a1b0` | #2998: Cipher telegram No. 107 (7 Mar 1906, 30w) |
| `CDLIV.2a.1906.9.13.0007.jpg` | 1,590,922 | `de73159329fbbfc3bbb58b26ff4abab6f140837e2cd25b6ec58fe9713d392f5f` | #2998: Typed translation of No. 107 |
| `CDLIV.2a.1906.9.13.0009.jpg` | 1,495,155 | `2a25b5fc3965edc22b846e09fb36fcc21a6775e98298f8b5dfca01b283c5f75f` | #2998: Speyer & Co. confirmation letter (7 Mar 1906) |
| `CDLIV.2a.1906.9.13.0011.jpg` | 1,433,161 | `31cabeae722f90bea98cc364455f988e0998dd16dfee3e815370a57cedc9dd9e` | #2998: Cipher telegram No. 292 (8 Mar 1906, 17w) |
| `CDLIV.2a.1906.9.13.0012.jpg` | 1,589,894 | `cfd2dc4fb5895b1dc5fe6ca0cdc9ee499f9123c8907e98ba4582501a14d72d7a` | #2998: Typed translation of No. 292 |
| `CDLIV.2a.1906.9.13.0014.jpg` | 1,640,413 | `efd5bfe8094eac18d1aa82331c2656c06e4b50de2dec46f1b69b4d023d5a5137` | #2998: Cipher telegram No. 71 (9 Mar 1906, 32w) |
| `CDLIV.2a.1906.9.13.0015.jpg` | 1,189,610 | `24f8441ee4febda48a070085a3384afbda37706222686ccafae1fbe3c1a4fe7e` | #2998: Typed translation of No. 71 |
| `CDLIV.2a.1906.9.15.0001.jpg` | 1,501,946 | `eae24a2d670591fbceb49d8fdb33257d159735ebb7efaf74f7b833fee838048d` | #2998: Cipher telegram No. 257 (23 Mar 1906, 23w) |
| `CDLIV.2a.1906.9.15.0002.jpg` | 1,189,696 | `6c63e359c27eb8c47fa94b1a1d3e129a664223e0ead4f420717685d580f62dcd` | #2998: Typed translation of No. 257 |
| `CDLIV.2a.1906.9.15.0003.jpg` | 566,658 | `4c7a9e1164168e1cb1ca08f46422aacb51cffbbf61cf5bda59a6fca929901218` | #2998: Speyer & Co. confirmation letter (23 Mar 1906) |
| `CDLIV.2a.1906.9.18.0001.jpg` | 1,120,552 | `15b039812c3a63ba580df245b45870099309ed73a0383729bfd3c0e43b57f7e0` | #2998: Cover letter, Supplement List No. 10 (12 Apr 1906) |
| `CDLIV.2a.1906.9.18.0002.jpg` | 1,954,251 | `f5a5092b5a49135fcaa18ef8c3f1ba9b675f3789bbda592fca01d2faca231c55` | #2998: Supplement List No. 10 (eff. 1 May 1906, 28 entries + p. 621 note) |
| `CDLIV.2a.1906.9.2.0001.jpg` | 1,108,661 | `9f42d1fe67eecf6f248d9f827705026e3e7699074f0ab3f90c716fce6c27b28b` | #2998: Cover letter, Supplement List No. 9 (12 Jan 1906) |
| `CDLIV.2a.1906.9.2.0002.jpg` | 2,314,032 | `a118271853777df62ecf9fa3c688c3260c551c7d26f9836b33f64a5c5879aafe` | #2998: Supplement List No. 9 (eff. 1 Feb 1906, 47 entries) |
| `CDLIV.2a.1906.9.41.0001.jpg` | 1,174,731 | `642f89a1b040486fd3b030cf6734a5514d7d24d1f094fed18d91b824c88eec70` | #3001: Cover letter, Supplement List No. 11 (12 Jul 1906) |
| `CDLIV.2a.1906.9.41.0002.jpg` | 1,948,819 | `5da8f73fcdad37e73174bf307b746b27d6fab492a2e4935844972d5ce17c5c85` | #3001: Official Supplement List No. 11 (eff. 1 Aug 1906, 46 entries + pp. 622-623 notes) |
| `CDLIV.2a.1906.9.50.0001.jpg` | 1,566,067 | `3c9ca9e1306ae5b4a145d0222c1ad6be518c77fc333d6b3a276b7f681926d3db` | #3001: Cipher telegram No. 301 p1 (14 Nov 1906, 64w) |
| `CDLIV.2a.1906.9.50.0002.jpg` | 1,369,744 | `591d2948a9c94b9183695809c6252fb2e2c054b8c195ef27f2a29f34dc424b14` | #3001: Cipher telegram No. 301 p2 |
| `CDLIV.2a.1906.9.50.0003.jpg` | 1,673,077 | `6260146d902a291bdc51ed8ad1a7987bf3efe8b07e45704dd1597d20b29330b2` | #3001: Typed translation of No. 301 |
| `CDLIV.2a.1906.9.51.0001.jpg` | 1,502,014 | `fb9a550eaa92b4d779eade95e5b77d45d2923420a44fac8cb02d958d1a502415` | #3001: Cipher telegram No. 156 p1 (17 Nov 1906, 99w; highland=1904) |
| `CDLIV.2a.1906.9.51.0002.jpg` | 1,472,296 | `b0d3c9e6932e0796bc037adb664a2bfd9fdf244e102042976b01c7a95c9b90a9` | #3001: Cipher telegram No. 156 p2 (rogueship=meeting, 1st witness) |
| `CDLIV.2a.1906.9.51.0003.jpg` | 1,759,386 | `7544e7b8f7bf7258f7887eb2c34d6676caa27532227d3ea1461544f9d27a6427` | #3001: Typed translation of No. 156 |
| `CDLIV.2a.1906.9.54.0001.jpg` | 1,506,775 | `18236d862d7f58f106d5ef86b9bfcfb0a9a5222e8e80f2399781fb2e9b00002f` | #3001: Cipher telegram No. 239 p1 (30 Nov 1906, 64w) |
| `CDLIV.2a.1906.9.54.0002.jpg` | 1,322,653 | `a8c9563732c2eec23e37499fd660c276b370de3ba948ddaabbacc565988c360e` | #3001: Cipher telegram No. 239 p2 |
| `CDLIV.2a.1906.9.54.0003.jpg` | 1,655,994 | `07660484060c453d52cfe29d0ae555560d2c7b03d279a808f49e252a0111e616` | #3001: Typed translation of No. 239 |
| `CDLIV.2a.1906.9.55.0001.jpg` | 1,160,009 | `774caa0686b805b7c1643db97d754b25cfdd3d377652b0e04d31f6af9449ef94` | #3001: Cover letter, Supplement List No. 12 (11 Dec 1906) |
| `CDLIV.2a.1906.9.55.0002.jpg` | 1,565,987 | `b76fa3937bc9d71a210e273de586652e107b2e0bb05b99337bb63107b31d9586` | #3001: Official Supplement List No. 12 p2 (eff. 1 Jan 1907, 43 new + 3 amendments [46 rows]) |
| `CDLIV.2a.1906.9.55.0003.jpg` | 1,357,032 | `9755aa59be2d488c78ba7ba0394ec3b7c2bd59abc628b1baf25a43f8007f9e28` | #3001: Official Supplement List No. 12 p3 (14 entries) |
| `CDLIV.2a.1906.9.58.0001.jpg` | 1,408,182 | `0d36db08130625b6bee040a14cf3cce90a1cc8b58b7204eb92bad214847fae9b` | #3001: Cipher telegram No. 253 (14 Dec 1906, 19w) |
| `CDLIV.2a.1906.9.58.0002.jpg` | 1,573,645 | `da25135aaa348c9410efbd3fea115929812791bff78ec24097a287feeb5d8dae` | #3001: Typed translation of No. 253 |
| `CDLIV.2a.1906.9.59.0001.jpg` | 1,476,452 | `183bd822203f88c27bac1a1f6ca06455d66c82c95dcbeb033f2201c9a39c82dd` | #3001: Cipher telegram No. 224 p1 (21 Dec 1906, 74w; rogueship=meeting, 2nd witness) |
| `CDLIV.2a.1906.9.59.0002.jpg` | 1,536,853 | `10ed4ab23e41996fb2cc06aa315b72ec76e58f12c89d69acd4fdabb365be75c3` | #3001: Cipher telegram No. 224 p2 |
| `CDLIV.2a.1906.9.59.0003.jpg` | 1,656,006 | `ece3f3a2035e55661d20c3eb62dcc4370421286a05a29fef89959be04b175119` | #3001: Typed translation of No. 224 |
