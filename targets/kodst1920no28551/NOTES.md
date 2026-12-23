# kodst1920no28551: Polish General Staff (NDWP Division II) to Military Attaché in Riga, 9 July 1920: two-key Kod St I cipher telegram 28551 (Sz. No. 28580/II) pressing for a Latvian flank attack and announcing Envoy Arciszewski's departure to conclude a military convention in Riga (CAW-WBH I.301.8.640/4 p. 107, catalogue 7164)

Status: read in part (`59 / 98 = 60.2%` exact cipher words deducting all open-code and Grade-C holes; `59 / 70 = 84.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.85` key-permutation and `z = 8.74` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 107 (Sz. No. 28580/II, disp. 28551)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=107
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-07-09)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6179): 0-9 -> 0235687419 (fit score 115.18, margin 116.20), Part 2 (switch 4444): 0-9 -> 9142605783 (fit score 120.86, margin 147.11)
- **Measured length:** `142` four-digit groups (`138` distinct), `140` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...]. nr 14 [...] działa[ć] dalej pilnie w [...]u atak Łoty[...]w na [fl][an]kę bolszewicką i to [jak] naj[...]mi sił[a]mi, tłumaczjąc, że [...]o nasze jest niebez[...]enstw[m] dla [n][ch]. sisapo. [Wynik]i natychmiast [...]. [...] do [...] [...] a [...] do [Ryga] [...] wyjeżdża poseł [...]ie[...]i Arci[szef]ski z MS[...] z [...] [...] [...] [...][ami] w sprawie zawarcia konwencji wojskow[j] na konferencji w Rydze. Konwencję ze strony wojsk ma [...] Pan i pułkownik [...]rski, którego [...] się z [...]u. [...] [...] [...]em ne będą [...]e.

### English Translation (`translation.md`)

> In reply to [your] no. 14[...], continue acting urgently toward an attack by the Latvians against the Bolshevik [flank] and with the [largest] [possible] forces, explaining that our [danger] is a danger for [them]. [Check: sisapo.] [Report] [results] immediately. [...] Envoy [...] Arci[szew]ski from the Ministry of Foreign Affairs is departing [...] for [Riga] with [...] [instructions] regarding the conclusion of a military convention at the conference in Riga. On behalf of the army, the convention is to be [signed] by you and Colonel [...]rski, who is being [sent] from [...]. [...] will [not] be [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 28551 (Sz. No. 28580/II, switching digit permutation at marker 4444 after check word sisapo) to the Polish Military Attaché in Riga ordering continued urgent pressure for a Latvian attack in maximum strength against the Bolshevik flank and announcing Envoy Mirosław Arciszewski's departure for Riga to conclude a military convention at the Riga conference.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no28551`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no28551 --check`: `59/70` valued words exact (`84.3%`), `39` total holes (including `28` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no28551`: evaluated on Polish reading with English translation
- `targets/kodst1920no28551/control.py`: 5,000 random 10-digit keys (`z = 8.85`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.74`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Preamble: telegram number 28551 has final digit '1' overtyped over another character — read: as typed/inked on archival sheet; checked: image, decode.
- L8 G2: typed as '9133X' (X overtyped over an extraneous/mistyped 5th digit, transcribed as 9133) — read: as typed/inked on archival sheet; checked: image, decode.
- L8 G9: typed as 'b1253' (light stray lowercase 'b' immediately preceding 1253, transcribed as 1253) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 39 bracketed or open hole(s) (28 unvalued/Grade-C Kod St I code spans [...] and 11 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 28580/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 28551`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `28` unvalued code units.
