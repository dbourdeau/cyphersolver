# Dudout leads of 25 Nov 2026 (PR #971), revised 4 Dec 2026

`candidates.json` holds four leads from catalogue records, read on 13-14 Nov 2026 by Brice Dudout's AI agents. No
image has been seen for any of them (`"seen": "catalogue"`, `needs_archive_scan` "yes"), so none is claimed as a cipher
yet. Before writing each row we searched `catalogue.json` and `research/leads.json` (main of 25 Nov) by shelfmark and
names: no match.

| Lead | Shelfmark | cls | What the record says |
|---|---|---|---|
| Forstenheuser → Duke August, 1636-59 | HAB, Cod. Guelf. 90-92 Novi | B | cipher passages, most deciphered above the line |
| Beulwitz papers, 1785 | HAB, Cod. Guelf. 409 Novi | B | "dechiffrirte Depesche in chiffre" (may be printed: not checked) |
| Cipher treatise, 18th c. | HAB, Cod. Guelf. 389 Novi | C | a treatise, not a letter |
| Henri IV → Sobolle, 25 Jan 1593 | AD Moselle, D 9 | B | a copy "écrite en partie en chiffres" |

## Routes and search terms

- **HAB Wolfenbüttel**, manuscript database, `https://diglib.hab.de/?db=mss&q=<term>&perpage=100` (truncation `*`;
  results give shelfmark and catalogue excerpt). Terms: Geheimschrift (many hits, mostly medieval and alchemical),
  chiffr* 5, dechiffr* 4 (90-92 Novi, 409 Novi), Chiffre 1, entziffert; no hit for cifra, cipher, Nomenklator,
  Kryptograph*, Zifferschrift, Chiffren, Dechiffrierung. The records have no stable URL; the `links` field gives the
  search on the shelfmark. In Nov 2026 the project's own sweep could not reach the LBS OPAC, so these rows fill that gap.
- **AD Moselle**, online inventories (archives57.com), simple search: "chiffrée" 129 answers in 36 inventories, all
  opened. D 9 is the only candidate; D 1 (Henri IV, 26 Nov, same Sobolle correspondence) has no cipher mention; 29 J
  212-232 are population figures ("chiffre de la population"), noise. "déchiffrement" 1 answer (a note on the physical
  state) and "interception" 6 answers (road interceptions, série O): out of scope, as the archive confirmed on 14 Nov.
  "cryptographie" and "clef chiffre": no answer.
- **BNCF**, through Internet Culturale (`/it/16/search?q=<term>&__meta_typeTipo=manoscritto`): cifra 35, in cifra 30,
  cifre 89 (noise: foliation, Brindisi, Trani, Cava, Angelica), cifrata 1, cifrato 4, cifrate 2, cifrati 4, cifrario 1,
  decifrata 19, decifrate 9, decifrazione 2, decifrato 16, decifrati 1. It gave no lead that is left in this file.

## Left out, and why

- **Carte Machiavelli V/63** (21 Oct 1510, "Una frase è in cifra"): already known, printed (UTET 1984 n. 198), as
  `research/sweep_2026-11-15_wave17_chrome/README.md` and `research/chrome_pass_2026-11/README.md` say. Row dropped.
- **Carte Machiavelli I/80**: the ledger already cites it (entries 2910-2911).
- **Autografi Palatini, Pandolfini VI/73-85**: closed on our side (see our Machiavelli 1510 work); not a lead.

## Not checked

The catalogue records themselves beyond their online text; whether the Henri IV letter to Sobolle is printed in the
*Lettres missives de Henri IV*; whether the Beulwitz dispatch is printed. Images of a few leaves of 90 Novi and of
the 409 Novi dispatch have been ordered from the HAB (Nov 2026) and are not yet in hand. The AD Moselle has no
digitisation of D 9.

For each archive, `access_note` says: "AI analysis was not raised with the archive; the project's method was not
presented to it at the time."

Brice Dudout (with AI agents, Claude)
