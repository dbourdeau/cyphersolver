# Prior-Art Audit: VOC Secret Committee Wartime Sign Keys (1737, 1749) and Recognition Signals (1744–1756)

Source under review: Nationaal Archief, The Hague, `1.04.02` (Verenigde Oostindische Compagnie, VOC), `inv. 4532` (*Minuut- en kopie-uitgaande stukken van de commissie tot de secrete zaken*), scans `0020–0076`.

## 1. Searches Run and What They Returned

| Database / Literature | Exact Query / Scope | Result |
|---|---|---|
| **Cyphersolver merged targets** (2,254 `profile.json` files) | Regex across all 2,254 targets for `1.04.02.*4532`, `sleutel der caracters`, `zeijnbrieven`, `seijnbrieven`, `nicolaas hartman`, `cornelis van der hoop`, `commissie tot de secreete` | **0 matches.** Existing VOC/Batavia targets in Cyphersolver cover only 1623–1643 Batavia dispatches (`vocbatavia`, `inv. 1079–1080, 1108, 1111, 1134, 1141`) and an 1800 letter (`batavia1800`, `2.01.27.02 inv. 209`). |
| **Cyphersolver catalogue & merged results JSON** (8,046 entries) | Same regex across all catalogue and result entries | **0 matches.** |
| **Cyphersolver open pull requests** (`https://api.github.com/repos/dbourdeau/cyphersolver/pulls?state=open&per_page=100`, unauthenticated HTTP 200) | Title + body scan of latest 100 open PRs for `4532`, `1.04.02`, `VOC`, `Sleutel`, `Hartman`, `Van der Hoop` | **0 open PRs** upstream. *(Note: our companion target `voc1782`, submitted separately, holds three 1782 letters from `inv. 4537` read with the same 1749 key.)* |
| **Cyphersolver public pages** (`search_web`: `"cyphersolver" "1.04.02" OR "4532" OR "voc" OR "Hartman" OR "seijnen"`) | Public `cyphersolver.com` and GitHub index | Returns only `vocbatavia` (1623–1643 Batavia letters) and unrelated numeric catalogue ID `#4532` (papal nuncio Spain); **0 matches** for `1.04.02 inv. 4532` or VOC recognition signals. |
| **DECODE database** (`search_web`: `"de-crypt.org" OR "DECODE database" "1.04.02" OR "VOC" OR "East India" OR "4532"`) | Cached public list and live web index of `de-crypt.org` | **0 matches** for `inv. 4532` or 18th-century VOC signal ciphers. The sole VOC `1.04.02` record in DECODE is **Record R1564** (`1.04.02 inv. 1292`, Rijckloff van Goens's 1674 Ramanacoil letter). |
| **HistoCrypt proceedings** (`search_web`: `HistoCrypt VOC OR "Dutch East India" OR "1.04.02" OR "secrete zaken" cipher`) | Linköping Electronic Conference Proceedings / ACL Anthology / `de-crypt.org` | Returns only HistoCrypt 2021 on `1.04.02 inv. 1292` (1674 Ramanacoil cipher); **0 papers** on `inv. 4532`, `Sleutel der Caracters`, or 1737–1756 Cape wartime recognition signals. |
| **Jörgen Dinnissen & Nils Kopal** (`search_web`: `"Dinnissen" "Kopal" cipher OR VOC OR "Oost-Indische" OR HistoCrypt`) | Dinnissen & Kopal publications (incl. *"Island Ramanacoil a Bridge too Far: A Dutch Ciphertext from 1674"*, HistoCrypt 2021, and Kopal's publications list) | Their VOC cipher paper treats the 46-page 1674 Ceylon/Ramanacoil graphic homophonic cipher (`1.04.02 inv. 1292`); **0 mentions** of `inv. 4532`, the 1737 or 1749 keys, or wartime recognition signals. |
| **Karl de Leeuw** (`search_web`: `"Karl de Leeuw" VOC OR "East India Company" OR "4532" OR "seijnen" OR "Hartman" cipher` and `"Cryptology and Statecraft in the Dutch Republic" "East India" OR "VOC" OR "signals" OR "1737" OR "1749"`) | Accessible web/bibliographic records of *Cryptology and Statecraft in the Dutch Republic* (2000) and articles | Focuses on Dutch Republic diplomatic Black Chambers (States General, Stadtholderate, Johan de Witt, Abel Tassin d'Alonne, Lyonet/Crousaz); **0 online hits** for `inv. 4532`, `Sleutel der Caracters`, `Nicolaas Hartman`, or `Cornelis van der Hoop`. Full print dissertation not open online (see below). |
| **General archival & web query** (`search_web`: `"Sleutel der Caracters" OR ("1.04.02" "4532" cipher OR cijfer OR seijnen)`) | Open web / Nationaal Archief EAD | Returns only the generic Nationaal Archief `1.04.02` finding-aid entry for `inv. 4532`; **0 published transcriptions or analyses**. |

## 2. Assessment of the First Worker's `"previously unrecorded"` Claim & What Stayed Closed

1. **Why `"previously unrecorded"` must be qualified:** Because relevant print monographs and Cape Town physical packets could not be inspected online, we state specifically what was searched and what stayed closed:
   - **Checked and clear (0 matches):** Cyphersolver merged targets (2,254), Cyphersolver catalogue (8,046), Cyphersolver open PRs (latest 100), Cyphersolver public pages, DECODE database (`de-crypt.org`), HistoCrypt proceedings, Jörgen Dinnissen & Nils Kopal (2021), and open-web / Nationaal Archief searches.
   - **Stayed closed:**
     1. Full print text of Karl de Leeuw, *Cryptology and Statecraft in the Dutch Republic* (PhD diss., University of Amsterdam, 2000).
     2. Print Dutch maritime historiography on VOC return-fleet and convoy instructions — notably J.R. Bruijn, F.S. Gaastra & I. Schöffer, *Dutch-Asiatic Shipping in the 17th and 18th Centuries* (Vol. I, 1987) and G.J. Schutte (1974).
     3. Cape Town Archives Repository (`KAB`, *Raad van Politie* secret incoming packets for 1737–1757) and printed *Kaapse Archiefstukken* / *Resolusies van die Politieke Raad* attachments.
2. **What is trivial in `inv. 4532`:** Both physical keys (`0021–0022` of 25 September 1737 and `0055–0056` of 20 August 1749), plus contemporary interlinear worked examples (`0029–0030` for 1737; `0059–0061` and `0067–0068` for 1749), sit directly alongside the five wartime signal sheets (`0033–0034`, `0037`, `0041–0042`, `0045`, `0073`) inside the same volume (`inv. 4532`). Reading these five signals is **reading with a known key in the same archival volume (`already solved` / `read with known key`), not a cryptanalytic break**.

## 3. Additional Cryptologic Repositories Checked

- **George Lasry's published lists / HistoCrypt surveys, Satoshi Tomokiyo's Cryptiana (Dutch ciphers), Zenodo historical cipher deposits, and GitHub code/repository search:** 0 matches for `NL-HaNA 1.04.02 inv. 4532`, `Sleutel der Caracters`, `Zeijnbrieven`, or the 1737/1749 VOC Cape signal keys.
