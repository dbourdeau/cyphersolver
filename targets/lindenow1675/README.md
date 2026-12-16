# Lindenow Stockholm 1675 (`lindenow1675`, Catalogue #465)

Cipher instructions from Danish Chancery secretary **Conrad Biermann** (Copenhagen) to Danish Resident **Christopher Lindenow** in Stockholm, January–April 1675, on the eve of the Scanian War (*Skånska kriget*).

- **Archive:** Rigsarkivet (Copenhagen), TKUA Almindelig del, *Conrad Biermanns kopibog over udgående skrivelser til danske ministre i udlandet 1675* (Daisy `heid 2130515`, unit `S-1418`; Arkivalieronline `epid 15552891`, images `014R–015L`, `022L`, `071L–R`, `130R–131L`).
- **Catalogue entry & prior work:** Unsolved Catalogue `#465` (sibling family to `targets/biermann1675/`). First broken in part by **Tomáš Pavuk** in PR `#721` (issue `#679`, 16 Nov 2026: 56-code key and partial reading of 22 Feb 1675), building on **Daniel Bourdeau's** copybook survey and 20 Feb Meyercron clear parallel crib. This update extends `key.tsv` to **158 entries** with **7 substantive corrections** against PR `#721` (`10: l→s`, `22: z→s`, `26: y→c`, `564: de→du`, `578: et→dans`, `852: present→par`, `942: on→son`), adds readings and English translations for 11 Jan, 18 Jan, and 12 Apr 1675, and expands 22 Feb 1675 from `54/84` to `79/84` sure cipher words.
- **Coverage:** 379 / 390 cipher groups mapped (97.2%) across all 4 cipher-bearing Lindenow letters in the 1675 copybook; 176 / 193 cipher words sure (91.2%, read in part, open avenues).

## Historical highlights

- **11 & 18 January 1675 (`014R–015L`, `022L`):** Following Sweden's entry into Brandenburg, the Dutch Estates debate whether to send troops into Swedish German territory to live off the land just as the Swedes do in Brandenburg—or whether that remedy is not vigorous enough and they should enter at once into open rupture with Sweden.
- **22 February 1675 (`071L–R`):** Lindenow's intelligence on Sweden's military build-up in Germany and Count Niels Brahe's one-sided draft treaty (*"tout entier à l'avantage de la Suede, sans qu'il y ayt la moindre realité pour Sa Majesté"*).
- **12 April 1675 (`130R–131L`):** Swedish ambassador Count Niels Brahe raises Charles XI's marriage proposal to Danish Princess Ulrika Eleonora alongside the stalled Gottorp treaty talks, only to be told bluntly that the two matters have no connection and that *"cette maniere de faire l'amour n'estoit gueres galante"*—the Princess deserved a separate negotiation for her hand.

## Files

- `key.tsv` — 158 attested homophonic letter, 5-vowel French syllable, and word codes.
- `transcription_014_022.txt`, `transcription_071.txt`, `transcription_130.txt` — cipher transcriptions.
- `decryption_014_022.txt`, `decryption_071.txt`, `decryption_130.txt` — deterministic literal replay from `key.tsv`.
- `reading_014_022.md`, `reading_071.md`, `reading_130.md` — full French readings with clear text and explicit open codes.
- `translation_014_022.md`, `translation_071.md`, `translation_130.md` — full English translations.
- `verify_replay.py` — replays `key.tsv` over all three transcription files (`python3 verify_replay.py`).
- `validation.tsv` — token-to-plaintext alignment for `docs/_validate.py`.
- `verification/` — two-stage DigiCert RFC 3161 pre-registered blind holdout on `014R+015L+022L` (`0/200` controls, `z = 3.72`; honest `RESULT_v1.json` preserved verbatim; `tools/holdout/check.py lindenow1675` -> `result: valid`).
- `NOTES.md` — cryptographic analysis, crib alignment, holdout post-mortem, and transcription doubts.
