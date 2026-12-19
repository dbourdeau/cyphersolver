# Code E in 1870: Napoleon III's draft of 2 August 1870 (Craig Vander Galien)

The 2 August draft fits code E, the one-part alphabetical book of the 1859 telegrams in this folder.
This alignment supplies seven probable values. Contributed by Craig Vander Galien, 12 Dec 2026, with
AI tools (see `../NOTES.md`, section "2 August 1870: code E in use in 1870", for the evidence, the limits and the AI
disclosure).

Jozef Krajčovič published the draft, its groups and their pairing with a clear copy in the same fonds
in [“Imperial code”, 27 November 2026](https://github.com/kjfriedo/fr-1870-ciphers/blob/a54d513a3f47c61c4e201ec12947c20e499d62ec/README.md#imperial-code-emperor--empress). He reads 781 for the sixth group.
The contribution here is the identification with code E and the syllable alignment using Bapst’s printed text.

The document: Archives nationales (Paris), Fonds Napoléon, 400AP/68, dossier 3, frames DAFANCH97_MIC018002957-2958.
The Emperor's draft of a telegram from Metz to the Empress at Saint-Cloud, 2 August 1870, 3.55 p.m., headed twice
"Chiffre spécial à traduire". It is in clear except one clause of eleven code groups:

    Je saurai [tenir, struck out] 1255 658 30 1352 785 181 1265 708 705 549 552 qu'il convient.

Germain Bapst printed the telegram in clear (*Le maréchal Canrobert*, IV, 1909, p. 199): "Je saurai tenir à Vimercati
le langage qu'il convient." With code E the groups read ten-ir à Vi-mer-ca-ti le lan-ga-ge: four groups have exactly
this value in the published key (30 à, 785 mer, 1265 ti, 708 le) and the other seven are new values that each fall in
the alphabetical place their syllable needs (1255 ten, 658 ir, 1352 vi, 181 ca, 705 lan, 549 ga, 552 ge).

| File | What it is |
|---|---|
| `draft_1870-08-02_transcription.txt` | the draft as written: clear text, struck-out words, the eleven groups |
| `draft_1870-08-02_ciphertext.txt` | the eleven groups alone, in the draft's lines (the count in `profile.json` is measured on it) |
| `draft_1870-08-02_decryption.txt` | the key applied group by group (written by the check script) |
| `key_1870_additions.tsv` | the eleven values, seven new and four confirmed, with status and the neighbouring entries |
| `check_draft_1870.py` | the checks: each group against the key; every cut of the printed words into eleven pieces (one passes); the decryption file; the hashes |
| `check_expected.txt` | what `check_draft_1870.py` prints |
| `replay.py`, `replay.json`, `replay.tsv` | `python docs/_replay.py eugenie1859/vandergalien --check` |
| `validation.tsv` | the eleven groups with their values, for `python docs/_validate.py eugenie1859/vandergalien` (verdict "too short": 11 tokens, under its 40-token floor) |
| `PRIOR_ART.md` | the searches for an earlier identification |
| `SHA256SUMS.txt` | hashes of the files above (carriage returns removed before hashing) |
| `../texts/napoleon1870_0802_reading.md`, `../texts/napoleon1870_0802_en.md` | the reading and its English translation |

Run (standard library only): `python3 targets/eugenie1859/vandergalien/check_draft_1870.py --check`.

The images are not copied here: their reuse is under the conditions of the Archives nationales, and the frames are
open in its online reading room (finding aid FRAN_IR_053754,
https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_053754/c-abwtr6ykc--w5kuyaziezu7). Bapst's page:
https://archive.org/details/lemarchalcanrobe04baps (p. 199; page image
https://archive.org/download/lemarchalcanrobe04baps/page/n212.jpg).
