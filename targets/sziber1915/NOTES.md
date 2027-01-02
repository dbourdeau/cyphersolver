# Árpád to Margitka Sziber Hungarian Cipher Postcards (1915–1916; Catalogues 7187 & 7188)

Status: read in part (28 of 32 cipher words = `0.875` exact in replay across both cards; cat. 7187 has 3 marked slips and 1 stray sign unread, cat. 7188 is 6/6 exact).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Prior work & differences from Pavuk
- **Prior solution:** Tomáš Pavuk published earlier readings of both cards in `JOPPA5/hcsolve` (`ciphers/hcp-1172` for cat. 7187 and `ciphers/hcp-1173` for cat. 7188). Both cards are therefore recorded here with `first_break: false` and `outcome.method: "read from existing decipherment"`.
- **Key & transcription corrections:** On the scans (linked in `sources.tsv`; `crops/` removed), plain `1` is `i`, `.1` (dot on the left) is `u`, `:1` (colon on the left) is `ű` (in `hű`, cat. 7188), `1.` (low dot) is `a`, and `1'` (high dot) is `á`. Earlier draft transcriptions added commas after `1`; both cards are now transcribed faithfully to the marks on the paper.
- **Differences from Pavuk (`hcp-1172`):**
  - **L03**: `kártyá[j]án` — Pavuk notes the missing `j` (`6`) and reads the locative; our transcription marks `{kártyá[j]án}` explicitly.
  - **L04**: `szere[t]-e` — card writes bare `2` where `8,` (`t`) is expected; marked as a slip.
  - **L05**: `8, 1: 1 7, 1 3, 6 1' 5,` reads *te is írjál* ("you write too"), improving on Pavuk's tentative reading of that span.
  - **L07**: `8, .1 3 6 1. 7, 1: 7 1 1. 0 5, 3. 1. 7,` agrees sign-for-sign with Pavuk (`hcp-1172`, uncertainty 3): `tudja se[n]ki [a] olvas-` (*seki* for *senki* plus a stray `1.` before *olvasni*).
- **Corrections of 1 January 2027 (write-up, one AI reader, from the enlarged HCPortal scans; no person has checked them):**
  - **The second card is from 25 November 1916, not 25 May.** The writer's own date after *(Mezőkövesd)* reads `1916 XI 25`; the month of the postmark is faint but fits XI; the clear text says the mud was frozen hard (*jól meg volt fagyva a sár*). A second AI reader who had not seen this reading put November at about 90% and May as excluded. HCPortal and its file name have 1916-05-25; the record name is kept here as an identifier.
  - **The struck-through opening of the first card** reads *Kedves Angyika! Tisztelettel értesítem, hogy már van szén [Pótá?]nál* ("Dear Angyika! I respectfully inform you that there is coal now at ..."). The name in the last word is uncertain; *van* and *szén* are fairly sure. *Ángyika* is an aunt or a brother's wife; no accent is seen on the A.
  - **The clear text of the second card** was read: home safely at ten past six, no cart, no living soul on the way, writing at a quarter to ten at night, and four lines of verse (*Itt, benn e szívbe lész te zárva / S itt senki másnak nincs helye, / Hő szerelmem sugarába / Senki más nem fürödhete*).
- **Struck-through clear opening on cat. 7187 (earlier state):** Above L01 sits a struck-through clear Hungarian opening reading *"Kedves Angyika! Tisztelettel értesítem ... / hogy már [... ...]"*; `"hogy már"` is legible at the start of the third line, leaving only the two struck-out words after it as the gap and recorded under `## Remaining gaps`.

## Remaining gaps
- Cat. 7187 L09 `?` (2 signs obscured by the green circular `(C)` publisher trademark before `672/3 Printed in Saxony`) - blocker: illegible; circular print overlaps the cipher marks in `cs[ók]ollak`.
- Cat. 7187 struck-through clear opening, the name in its last word (*[Pótá?]nál*) - blocker: illegible; heavy ink strokes. The rest was read on 1 January 2027.
- Cat. 7187 marked slips k[é]r (L03), szere[t]-e (L04), se[n]ki (L07) and the stray `1.` before *olvas-* (L07, unread) - blocker: too-short; isolated clerk slips in short postcard prose.

## Transcription doubts
- `4, 1 8, 7 1' 8` (cat. 7187 L02) - read: `gitkám` (plain `1` = `i`, comma belongs to `8,` = `t`, high dot `1'` = `á`); checked: image, decode, Pavuk `hcp-1172`.
- `1 7, 1 3, 6 1' 5, 8 1 6, 3 1 4,` (cat. 7187 L05) - read: `is írjál mindig` (plain `1` = `i`); checked: image, decode.
- `7 1' 3, 8. 1' 1 1. 6,` (cat. 7187 L03) - read: `{kártyá[j]án}` (`1` (i) written for `j`); checked: image, decode, Pavuk `hcp-1172`.
- `7. 1: 3, 1: 2 1:` (cat. 7187 L04) - read: `szere[t]-e` (card writes bare `2` where `8,` = `t` is expected); checked: image, decode, Pavuk `hcp-1172`.
- `8, .1 3 6 1. 7, 1: 7 1 1. 0 5, 3. 1. 7,` (cat. 7187 L07) - read: `tudja se[n]ki [a] olvas-` (agrees sign-for-sign with Pavuk `hcp-1172`: `seki` for *senki* and a stray `1.` before *olvas-*); checked: image, decode, Pavuk `hcp-1172`.
- `5 :1` (cat. 7188 L02) - read: `hű` (left-colon `:1` = `ű`); checked: image, decode, Pavuk `hcp-1173`.

## Escalation
- [x] siblings: grouped both Sziber cards (cat. 7187 / HCPortal 1172 and cat. 7188 / HCPortal 1173) into this single target (`targets/sziber1915/`).
- [x] clear-pages: inspected the clear initials `Sz. A.` (cat. 7187), clear Hungarian framing (`maradok`, cat. 7188), and the struck-through clear opening (*"Kedves Angyika! Tisztelettel értesítem ..."*) on cat. 7187.
- [x] known-keys: unified the shared Hungarian numeric-punctuation table (`key.tsv`) across both cards with `1 = i`, `.1 = u`, `:1 = ű`, `1. = a`, `1' = á`.
- [x] print: checked Tomáš Pavuk's `JOPPA5/hcsolve` (`hcp-1172`, `hcp-1173`) and HCPortal records (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py sziber1915 --check`) across all 12 cipher lines of both cards.
- [x] retry: re-checked every dot and comma position on L02, L03, L05, L07 of cat. 7187 and L01–L02 of cat. 7188 against the master scans.
- [ ] physical: remaining gaps (`illegible` — green `(C)` publisher stamp over L09 and heavy cross-out strokes over the clear opening on cat. 7187).
