# Árpád to Margitka Sziber Hungarian Cipher Postcards (1915–1916; Catalogues 7187 & 7188)

Status: read in part (cat. 7187: 23 of 26 cipher words = `0.8846`, 3 holes; cat. 7188: 6 of 6 cipher words = `1.0000`; combined 29 of 32 cipher words = `0.9062`).

## 1. Prior work & differences from Pavuk
- **Prior solution:** Tomáš Pavuk published earlier readings of both cards in `JOPPA5/hcsolve` (`ciphers/hcp-1172` for cat. 7187 and `ciphers/hcp-1173` for cat. 7188). Both cards are therefore recorded here with `first_break: false` and `outcome.method: "read from existing decipherment"`.
- **Key & transcription corrections:** On the scans (linked in `sources.tsv`; `crops/` removed), plain `1` is `i`, `.1` (dot on the left) is `u`, `:1` (colon on the left) is `ű` (in `hű`, cat. 7188), `1.` (low dot) is `a`, and `1'` (high dot) is `á`. Earlier draft transcriptions added commas after `1`; both cards are now transcribed faithfully to the marks on the paper.
- **Improvements over Pavuk (`hcp-1172`):** On L05 `8, 1: 1 7, 1 3, 6 1' 5,` reads *te is írjál* ("you write too"), improving on Pavuk's tentative reading of that span.
- **Struck-through clear opening on cat. 7187:** Above L01 sits a struck-through clear Hungarian opening beginning *"Kedves Angyika! Tisztelettel értesítem ..."*; the remainder of the cancelled clear lines is obscured by heavy cross-out strokes and recorded under `## Remaining gaps`.

## Remaining gaps
- Cat. 7187 L09 `?` (2 signs obscured by the green circular `(C)` publisher trademark before `672/3 Printed in Saxony`) - blocker: illegible; circular print overlaps the cipher marks in `cs[ók]ollak`.
- Cat. 7187 struck-through clear opening (*"Kedves Angyika! Tisztelettel értesítem ..."*, remainder cancelled by heavy ink strokes) - blocker: illegible; physical inspection or multispectral imaging would be required to read the cancelled lines.
- Cat. 7187 L03/L07 2 minor marked slips (`kártyá[j]án`, etc.) - blocker: too-short; isolated clerk slips in short postcard prose.

## Transcription doubts
- `4, 1 8, 7 1' 8` (cat. 7187 L02) - read: `gitkám` (plain `1` = `i`, comma belongs to `8,` = `t`, high dot `1'` = `á`); checked: image, decode, Pavuk `hcp-1172`.
- `1 7, 1 3, 6 1' 5, 8 1 6, 3 1 4,` (cat. 7187 L05) - read: `is írjál mindig` (plain `1` = `i`); checked: image, decode.
- `8, .1 3 6 1. 7` (cat. 7187 L07) - read: `tudnak` (left-dot `.1` = `u`, low-dot `1.` = `a`); checked: image, decode.
- `5 :1` (cat. 7188 L02) - read: `hű` (left-colon `:1` = `ű`); checked: image, decode, Pavuk `hcp-1173`.

## Escalation
- [x] siblings: grouped both Sziber cards (cat. 7187 / HCPortal 1172 and cat. 7188 / HCPortal 1173) into this single target (`targets/sziber1915/`).
- [x] clear-pages: inspected the clear initials `Sz. A.` (cat. 7187), clear Hungarian framing (`maradok`, cat. 7188), and the struck-through clear opening (*"Kedves Angyika! Tisztelettel értesítem ..."*) on cat. 7187.
- [x] known-keys: unified the shared Hungarian numeric-punctuation table (`key.tsv`) across both cards with `1 = i`, `.1 = u`, `:1 = ű`, `1. = a`, `1' = á`.
- [x] print: checked Tomáš Pavuk's `JOPPA5/hcsolve` (`hcp-1172`, `hcp-1173`) and HCPortal records (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py sziber1915 --check`) across all 12 cipher lines of both cards.
- [x] retry: re-checked every dot and comma position on L02, L03, L05, L07 of cat. 7187 and L01–L02 of cat. 7188 against the master scans.
- [ ] physical: remaining gaps (`illegible` — green `(C)` publisher stamp over L09 and heavy cross-out strokes over the clear opening on cat. 7187).
