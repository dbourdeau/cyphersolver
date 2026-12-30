# Prior Art Search — bayonne1937 (AHE 0001/027942 f. 50 and 034/05237 f. 1)

**Documents covered:**
- `027942_f50`: Archivo Histórico de Euskadi (AHE), `signatura 23.6 (1)`, Badator `3431673`, digital folder `0001/027942`, frame `50` (13 January 1937, Bilbao Presidency to Bayonne delegation, 62 five-digit groups = 155 pairs, *Clave Bayon*).
- `034_05237_f1`: AHE, Fondo especial Beyris, `LEG 302 DOC 109 ARCH 23`, Badator `3456743`, digital folder `034/05237`, frame `1` (19–20 January 1937, Hacienda / Eliodoro de la Torre and Bayonne delegation, 32 five-digit groups = 79 pairs + 2 trailing `0` pads, *Clave Bayon*).

**Date checked:** 29–30 December 2026.

## 1. Key Prior Art: Mikel García Larragan (`mikelgarcialarragan.blogspot.com`)

**Method:** Downloaded the public Blogger JSON feed (latest 135 of 928 total posts, December 2025–December 2026) and ran live sequential Blogger JSON search queries across all **928 posts** (`2012–2026`).

- **Published key (credited as primary key source):** On **18 November 2026**, Mikel García Larragan published [*Criptografía (CDXXXVI): Guerra Civil Española - Clave Bayon*](https://mikelgarcialarragan.blogspot.com/2026/11/criptografia-cdxxxvi-guerra-civil.html), deciphering `0001/027942` frames 48–49 (9 January 1937, *Izaurieta*, which has clear text on frame 48) together with a reconstructed *Clave Bayon* table of **84 filled cells** (`83` valid pairs plus `87 = R`, contradicted at all six occurrences of `87` in `0001/027942` f. 50 where `87 = C`, and leaving `84`, `30`, and `74` blank).
- **Zero-hit queries across all 928 posts (confirming neither `027942_f50` nor `034_05237_f1` was published):**
  - `q="Federico Llano"` (`0`), `q="Asarta"` (`0`), `q="cuchillas"` (`0`), `q="billetes preparados"` (`0`), `q="remitiremos"` (`0`).
  - `q="Bayon"` (`1`: `CDXXXVI` of 18 November 2026, covering `027942` ff. 48–49 only).
  - `q="Mauser"` (`2` unrelated posts: August 1936 Defence telegram `CDXXXVII` on steel for Mauser magazines, and *Mar Cantábrico* `CCCLXII`).
  - `q="Eliodoro"` (`5` posts, none covering `034/05237` f. 1).
  - `q="Euzkadi"` (`21` posts) and `q="Euskadi"` (`50` posts, 20 May–December 2026 GCE posts + 30 earlier non-1937 posts): zero hits for `0001/027942` f. 50 or `034/05237` f. 1.

## 2. Cipher Catalogues, Repositories, and Archive Neighbours

| Source checked | Query / scope | Result |
|---|---|---|
| Cyphersolver (`catalogue.json`, `results.json`, `targets/`, December 2026 research sweeps) | `027942`, `05237`, `3431673`, `3456743`, `Clave Bayon`, `bayonne`, `euskadi`, `lizaso`, `bilbao1936`, `carrasco1937`, `santander1937` | Neither `0001/027942` f. 50 nor `034/05237` f. 1 is in the catalogue or any existing target (`targets/lizaso1937` and `targets/lizaso1937b` use dictionary codes from `001/01059`; `targets/bilbao1936` is an August 1936 telegram; `targets/carrasco1937` is a Pelligero book code). |
| DECODE, Cryptiana (S. Tomokiyo), George Lasry's lists, Zenodo, and GitHub | `Clave Bayon`, `0001/027942`, `034/05237`, `Federico Llano` + `Asarta`, `billetes ya preparados` + `Euzkadi` | Zero prior readings or solutions outside García Larragan `CDXXXVI`. `ww1ciphers.com` was not opened. |
| AHE neighbouring frames (`±5`) | Visual inspection of `0001/027942` frames `45–49` and `51–55`; `034/05237` visor check + adjacent `DOC 108` (`3456742`) and `DOC 110` (`3456744`) | Zero clear copies of `027942_f50` (`48–49` is 9 Jan *Izaurieta*; `51–52` is 12 Jan `Nr 62` transposition; `53` is 13 Jan `Nr 74`). `034/05237` is a 1-frame folder; `DOC 108` (Carta 39 of 19 Jan) and `DOC 110` (22 Jan cable for 1,085 fr) are unrelated. |

## 3. Spanish and Basque Web and Historiography Searches

| Query | Result |
|---|---|
| `"Federico Llano" "Asarta" OR "Severiano Asarta" 1937 Bilbao Bayona` & `"Federico Llano Eguía" Portugalete 1937 maquinista` | Independently corroborates Federico Llano Eguía (Portugalete councillor and *Maquinista de la Draga Euskalerria*, Archivo Foral de Bizkaia) and yacht *Severiano Asarta* on 1937 Bilbao–Bayonne voyages; zero hits quoting `027942_f50`. |
| `"Mauser Spezial" "816" "815" Messer OR knife "JA" OR "JAB"` & `"Mauser Especial" máquina "cuchillas" OR coser España 1930..1940` | Confirms Spanish commercial name *Mauser Especial* and *Mauser Spezial* cutting-knife part numbers `JA 815` (`96-706651-05`) and `JAB 816 A` (`96-707786-05`); zero hits for `027942_f50`. |
| `"billetes ya preparados" OR "De momento no es necesario recibir billetes" Euzkadi 1937` & `"Eliodoro de la Torre" "billetes" "Bayona" OR "Baiona" Enero 1937` | General historiography on Basque emergency banknotes (*eliodoros*); zero hits quoting `034_05237_f1`. |
| `"Eusko Jaurlaritza" OR "Euzkadiko Jaurlaritza" 1937 Baiona telegrama "Asarta" OR "Torre"` | General Basque historiography; zero hits quoting either telegram. |
| `site:liburuklik.euskadi.eus` and `site:hemerotecadigital.bne.es` queries | Tool error returned; recorded as **unknown**, not "not found". |

## 4. Unchecked Sources (`prior_solution.exists = "unknown"`)

1. Unindexed or offline 1937 Basque and Spanish newspapers (*Euzkadi*, *Eguna*, *El Liberal*, *La Gaceta del Norte*, *Euzko Deya*, Bayonne press; plus `liburuklik.euskadi.eus` and `hemerotecadigital.bne.es` where site queries errored).
2. Offline print monographs not full-text indexed online (Juan Carlos Jiménez de Aberásturi, Gregorio Arrien *¡Salvad a los niños!* [2014], Jesús J. Alonso Carballés, Juan Pardo San Gil *Historia de la Marina de Guerra Auxiliar de Euzkadi*, Sabino Arana Fundazioa print inventories).
3. Unfetched AHE Beyris neighbours `LEG 302 DOC 104–107` and `DOC 111–113` around `034/05237` (AHE timed out on an unrelated `getFicha` request; fetching stopped immediately).
4. Paywalled journals and `ww1ciphers.com` (not opened).
