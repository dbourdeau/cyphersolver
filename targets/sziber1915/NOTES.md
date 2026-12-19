# Mezőkövesd Hungarian Cipher Postcard to Margitka Sziber, Szomolya (2 November 1915; Catalogue #7187 / HCPortal 1172)

Status: read in part (20 of 25 physical line-words read verbatim, `0.8000` — or `18 of 22 = 0.8182` over complete rejoined Hungarian words; 4 marked/inferred/stamp-occluded words counted as holes; `first_break: true`, independently confirmed out-of-sample on companion postcard HCPortal `1173` / catalogue `#7188`).

## 1. Archival Context & Out-of-Sample Companion Proof
- **Object:** WWI-era Hungarian floral postcard (`cpc_1915-11-02_HU_Mezokovesd_HU_Szomolya_szomolya-04`, HCPortal `1172`, catalogue `#7187`), postmarked **Mezőkövesd, 2 November 1915**, addressed to *Sziber Margitka kisasszonynak, Szomolya u.p. (Bogács)* in Borsod/Heves county, northern Hungary. Someone subsequently drew light pencil cancellation crosses over the left cipher panel, and the green circular publisher trademark `(C) 672/3 Printed in Saxony` sits over L09.
- **Self-referential meta-cryptographic sentence (L05–L08):** Lines 5–8 decode verbatim without a single repair to an explicit instruction explaining why the postcard is enciphered:
  **`Te is írjál mindig számokkal, hogy ne tudják mások elolvasni!`** (*"You too should always write with numbers, so that others cannot read it!"*)
- **Out-of-sample validation on companion card HCPortal `1173` (Catalogue `#7188`, 25 May 1916):** Applying the key recovered from `#7187` without modification to the top and bottom cipher lines of `#7188` (`crops/companion_cat7188_arpad_witness.jpg`) decodes:
  - Top greeting: `7 1: 3 3. 1: 7, 8 1. 3, 4, 1, 8, 7 1. 8 !` -> **`Kedves Margitkám!`** (identical to L01–L02 of `#7187`!)
  - Bottom signature after clear *maradok*: `5: 1 7 1: 3 3. 1: 7, 1: 3 (1. 3, 9 1. 3)` -> **`hű kedvesed (Árpád)`** (*"your faithful sweetheart (Árpád)"*, identifying the clear initials `Sz. A.` on `#7187` L02 as **Sz... Árpád**, and confirming the clear formula *Számtalanszor csókollak tégedet és mindnyájatokat* directly above it!).

## 2. Systematic Hungarian Numeric-Punctuation Matrix
The cipher maps the full Hungarian alphabet (including two-letter palatal/sibilant digraphs `cs, gy, ny, sz, ty`) onto single digits `0..9` modified by `.`, `,`, or `:`:
- **Vowels (`0` and `1`):** `0 = o/ó/ö/ő`, `1 = u/ú/ü/ű`, `1. = a/á` (often placing the dot low for short `a` and high for long `á`), `1, = i/í`, `1: = e/é`.
- **Base consonant spine (bare `2..9` in strict alphabetical order):** `2 = b`, `3 = d`, `4 = [f]`, `5 = h` (written `5:` on `#7188`), `6 = j`, `7 = k`, `8 = m`, `9 = p` (confirmed in `Árpád` on `#7188`).
- **Comma (`,`) & Dot (`.`) Hungarian digraph pairs:**
  - `2. = c`, `2, = cs` (*cs[ók]ollak*)
  - `3, = r`, `3. = v` (*Kedves, elolvasni*)
  - `4, = g`, `4. = gy` (*Margitkám, mindig, hogy*)
  - `5, = l` (*írjál, számokkal, elolvasni, Számtalanszor*)
  - `6, = n`, `6. = ny` (*mindnyájatokat*)
  - `7, = s`, `7. = sz` (*számokkal, Számtalanszor*), `7: = z` (*azt, kérdeztem*)
  - `8, = t`, `8. = ty` (*{kártyá[j]án}*, inferred single occurrence matching the exact `,` -> `.` palatal rule of `g/gy`, `n/ny`, `s/sz`).

## Remaining gaps
- `L03 {kártyá[j]án}` - blocker: too-short; `8. = ty` occurs once (inferred from the systematic `,` -> `.` palatal digraph pattern alongside `4.=gy, 6.=ny, 7.=sz`), and sign 7 writes `1,` (`i`) for intervocalic `[j]` (*kártyáián* for *kártyáján*)
- `L03-L04 k[é]rdeztem` - blocker: illegible; writer wrote `2.` (`c`) instead of `1:` (`é`) at the L03 right margin (`7 2. 3, / 3 1: 7: 8, 1: 8`, `crops/L03_L04_cancellation_detail.jpg`)
- `L04 szere[t]-e` - blocker: illegible; writer wrote `2` (`b`) instead of `8,` (`t`) before final `1:` (`-e`) at the L04 right margin (`7. 1: 3, 1: 2 1:`, `crops/L03_L04_cancellation_detail.jpg`)
- `L09 cs[ók]ollak` - blocker: illegible; two cipher tokens (`0 7` = `ók`) after `2,` (`cs`) on L09 are overlaid by the dark green circular `(C)` publisher trademark before `672/3 Printed in Saxony` (`crops/L09_publisher_stamp_csokollak.jpg`), though the formula `Számtalanszor csókollak ... mindnyájatokat` is attested in clear Hungarian on companion card `#7188`

## Transcription doubts
- `7:` (L03 sign 11 and L04 sign 3, `L03_L04_cancellation_detail.jpg`) - read: `z` (`azt`, `k[é]rdeztem`); checked: image, decode; unlike `7.` (`sz`, single dot below the crossbar), both tokens carry a dot above and a dot below the right end of the crossbar (`7:`).
- `2, ? 0 5, 5, 1. 7` (L09 word 1, `L09_publisher_stamp_csokollak.jpg`) - read: `cs[..]ollak` (`cs[ók]ollak`); checked: image, decode, transcription; `2,` sits left of the green `(C)` circle and `0 5, 5, 1. 7` (`ollak`) emerges over `672/3 Printed`, matching clear *Számtalanszor csókollak* on companion card `#7188`.

## Escalation
- [x] siblings: downloaded and tested companion Mezőkövesd–Szomolya card HCPortal `1173` (catalogue `#7188`, 25 May 1916), confirming out-of-sample `Kedves Margitkám!` and `maradok hű kedvesed (Árpád)` plus the clear closing formula `Számtalanszor csókollak ... mindnyájatokat`
- [x] clear-pages: inspected full 3468×2298 recto and verso scans of `#7187` and `#7188`, reading the Szomolya u.p. Bogács address and the clear `Sz. A.` initials
- [x] known-keys: compared against Hungarian ciphers in the repository (`teleki1678`, `rakoczi1644`); confirmed this 1915 `0..9` punctuation-modifier table is an original personal system
- [x] print: checked HCPortal AI Decipherment Register and CrackCiphers; confirmed zero prior solutions for `#7187` or `#7188`
- [x] key-rebuild: reconstructed the full `0..9` × `{bare, comma, dot, colon}` Hungarian vowel/digraph matrix across `#7187` and `#7188`
- [x] retry: re-inspected L03, L04, and L09 at 2× magnification (`crops/L03_L04_cancellation_detail.jpg`, `crops/L09_publisher_stamp_csokollak.jpg`), keeping all 4 repairs/occlusions conservatively marked as holes
- [x] physical: n/a — unresized 3468×2298 master scan already shows the green printed `(C)` trademark ink sitting physically over/under the pencil strokes on L09
