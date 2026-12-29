# Prior work on SOLNZE C5 (catalogue 9219 and CAW 663/2 p. 15 middle)

## Existing modern decryptions (checked 28 December 2026)

**George Lasry** published modern decryptions of both telegrams under "SOLNZE table no. 5" on the WWI Cipher Repository (`ww1ciphers.com`), dated December 2026:
- Catalogue 9219 (CAW I.301.8.663/2 pp. 135–136, Funkspruch nr 43 of 8 March 1921): [https://www.ww1ciphers.com/m/2883](https://www.ww1ciphers.com/m/2883)
- Uncatalogued fragment on CAW I.301.8.663/2 p. 15 middle: [https://www.ww1ciphers.com/m/2821](https://www.ww1ciphers.com/m/2821)

Those decryptions were already online when we checked on 28 December 2026 after recovering the table independently from the figures of 9219 alone (`first_break: false` in `profile.json`). One table cell differs: `ww1ciphers.com` lists row 8 starting with `д`, whereas our row 8 starts with `т`, fitting all four occurrences in 9219 and both occurrences in 663/2 p. 15.

## Cyphersolver catalogue, repository and research notes

Checked `dbourdeau/cyphersolver` (the published SOLNZE C1–C4 studies at [kopp1921](https://cyphersolver.com/kopp1921.html), open and closed issues and PRs as of 28 December 2026), the catalogue, and public WBH research notes:
- No Cyphersolver target, issue or PR names catalogue 9219 or CAW 663/2 p. 15 middle.
- Catalogue 9219 is listed as open (`Four-digit radiogram 43, Viktor Kopp to Georgy Chicherin, 8 March 1921`, `CAW-WBH I.301.8.663/2 pp. 135–136`).
- Daniel Bourdeau's 23 December 2026 WBH research hunt note provisionally attached `CAW 663/2 p. 130` (Funkspruch 51 of 9 March 1921) to catalogue 9219 by form and correspondents; p. 130 is a separate telegram enciphered under SOLNZE C4.
- CAW 663/2 p. 15 middle is uncatalogued.

## Archives, print editions and other databases

- **Duplicate search (local records):** Checked CAW I.301.8.663/1, 663/2, 660/1–7, and local NARA M316 rolls 40–42 inventories and hunt notes for a second copy of 9219 (Funkspruch 43, 8 March 1921, Berlin nr 156, 341 words, opening `1837 1109 0067 8791`). Toruń sheet 1548 I (663/2 p. 132) is marked `odpis. Boniewicz` (fair copy of the same reception); no second copy was found.
- **Russian documentary editions:** Searched *Dokumenty vneshnei politiki SSSR* (DVP SSSR) vols. II–VI, *Moskva–Berlin*, and `docs.historyrussia.org` (*Кронштадтская трагедия 1921 г. Документы*, 2 vols., Moscow: ROSSPEN, 1999; *Кронштадт 1921*, Moscow: MFD, 1997). Document 271 in *Кронштадтская трагедия*, vol. 1, p. 329 ([https://docs.historyrussia.org/ru/nodes/76293](https://docs.historyrussia.org/ru/nodes/76293), 9 March 1921, Chicherin to Sklyansky, RGVA f. 7, op. 2, d. 530, l. 130) summarizes a more detailed Berlin report of 14 Allied warships (8 destroyers, four-funnel armoured ships, British cruiser *Castor*, and French small cruisers *La Marne* and *La Somme*) sailing 2–5 March from Copenhagen toward Reval and Kronstadt, with S. S. Kamenev's 10 March marginal note, but does not print Kopp's Funkspruch 43 (9219) and omits both the awaited reinforcements from other ports and the Finland support clause. No printed text of 9219 or 663/2 p. 15 was found.
- **Polish print and Bureau books:** Checked Nowik, *Bitwa o Ukrainę*, *Bitwa warszawska*, Pepłoński and CAW I.301.8.631/1–5 solved-cipher books: no match.
- **External cipher lists:** Searched DECODE (`de-crypt.org`), Cryptiana (`cryptiana.web.fc2.com`) and Zenodo for SOLNZE / 9219 / `пшибосутов`: no hits outside Cyphersolver and `ww1ciphers.com`.
- **Offline archives:** British Soviet decrypts in TNA HW 12/20–25, US War Department copies in NARA RG 457 6707N, and Russian foreign-ministry/intelligence archives (AVPRF, GARF, RGASPI) remain offline and unchecked.
