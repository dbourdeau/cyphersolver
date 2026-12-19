# NARA slice L, `neg_rest.txt` (360 items, RG 165/38/65/94/109/107/84/242/76): triage

Agent pass of 27 Oct 2026. Input: `research/nara_triage_l/neg_rest.txt` (negative-phrase contexts: undecipherable,
could not decipher, no key, cryptogram, secret/invisible ink). Dedup: `known.py`, `catalogue.json` (entries 628-756),
and every file in `research/nara_triage_a` ... `nara_triage_k`. 249 of the 360 item naIds were already in those
earlier triage files; the 111 unseen were RG 38 war diaries (89 of them), RG 94, RG 107, RG 242 T586 and RG 76.
Fetches: 2 (146440850, 143048904; both already cached).

## CONFIRMED candidates

None. No frame in this slice carries a filed ciphertext that was not read and that is not already in the catalogue
or already judged by an earlier slice.

## Card-only leads already set aside by slice E (not re-proposed)

These MID index cards (M1194) say "unable to decipher" or similar, but the card has no ciphertext and the MID
1917-41 case file is not digitised. Slice E (`research/nara_triage_e/README.md`, "Further card leads") already lists
and declines them, and nothing in this slice changes that:
- Strover alias Pringle → G. Minko, NY, 1 Jul 1918 (PF 11872; M1194 roll 225 fr. 1296, naId 118456786).
- W. Kulbachi (32nd Div. AEF) → 332 Lincoln Ave, Milwaukee, numerical code, Apr 1918 (M1194 roll 124 fr. 1457,
  naId 118201474). Outcome: none.
- Number series on soldier mail to Geo. F. Frey, Barberton OH, Aug 1918 (61-396/61-513; M1194 roll 84 fr. 1512 and
  roll 231 fr. 0779). Outcome: none.
  Retrieval: the case files for both numbers are in RG 165 entry A1 65 (NAID 305261, College Park); not digitised;
  check the memo, enclosure/transcript and later correspondence there (suggested by minimumnz, issue #2028, 12 Dec
  2026). WWI prior-art search (ww1ciphers.com, Lasry repository) not done.
- Carmen Ornelas → Luz Navares, Mexico, code passage, Oct-Nov 1918 (M1194 roll 170 fr. 1494). Outcome: none.
- Carrier pigeon killed in the Chocó with a message "not yet deciphered" (Panama Canal report; M1194 roll 81
  fr. 0689, M1474 rolls 1 and 3). This is a report, and no text is filed.
- 10020-117: a cipher letter returned as "so short it is undecipherable", Camp Upton, Dec 1917. Too short.
- Japanese code letter (1766-904, Mar 1919), Gregson telegram (10511-84), and the 'Ciclo' telegram (10640-1790).
  Slice E lists all three.

## Rejected, by group (counts are items)

| group | items | why rejected |
|---|---|---|
| RG 165 M1194 (personal name index cards) | 155 | Secret-ink tests, mostly negative or developed (Victorica, Goetzman/Altberger, Benson, Krupen); invisible-ink sellers; inventors offering "undecipherable" systems (Coleman, Witt, White, Lasl, Minor, Daniell, Coffeen, DeMetz); training and admin; postal-censor letters found harmless or translated (Luna, Batlle, Fernandes); US garbles (IO Manila, 92nd Div.). Explicitly unread ones are already in the catalogue (675, 676, 684, 685, 688-691, 695-702) or set aside by slice E (above). All 155 items were already in the slice E reading files. |
| RG 165 M1024 (WCD correspondence) | 17 | US attaché traffic garbles later re-sent (Ketcham circular 1917, Roumania 1916, Colombia "awyvx ayax"), spy-training manuals on invisible ink, Swiss Colonels' affair (Langie, read), code-word admissibility letters. Tampico/Riverbank 10020 file = entry 674. |
| RG 165 M912 / M1474 / M1080 / M1443 / M1444 | 30 | Gulick/Honytre = 683; Selfridge Field card = 691; 1941-42 Chief of Staff index (US cipher garbles, Panama "undecipherable code message" from ship, Iceland); Russian map legend; 1927 Peking raid Soviet invisible-ink reports (no text). |
| RG 38 (war diaries, patrol reports, ONI) | 89 | All own-side or Allied traffic that could not be deciphered at the time (wrong tables, garbles, SYKO, Hagelin settings), no ciphertext filed; ONI secret-ink formula sheets (1918); M1332 attaché index cards (secret-ink letters, no text). |
| RG 65 (M1085 Bureau of Investigation; JFK files) | 31 | Already covered by slices C and E: Sacramento I.W.W. pigpen, read at the time (case 193804); Ononion letter, deciphered; Portland book, not on the film; Cortland code is part of 678; shorthand tracing 1917, identified; invisible-ink sellers; post-1950 DGI training texts. |
| RG 94 (AGO letters, M698 cards) | 23 | Inventors' systems with no unsolved sample: Fuller's Signal and Cipher Board, 1878 (fetched: a description with worked examples); O'Neill/McManus telegraph cipher, 1884 (fetched: no ciphertext on the frames). Wherry 1878 "no key", but deciphered by ingenuity; US Army cipher key admin; illegible signatures and tombstones. |
| RG 109 (Confederate) | 6 | Own-side "cannot read your dispatch" notes in Telegrams Sent books, with no ciphertext. Confederate ciphers are handled elsewhere (681). |
| RG 107 | 2 | A 1861 offer to spy with invisible ink; an index entry. |
| RG 84 | 4 | US consular code telegrams with a corrupt group, resolved by the Department. |
| RG 242 T586 | 2 | Summary of an Italian POW letter of Jan 1944 with an invisible-ink passage, already developed and summarised. |
| RG 76 | 1 | Water-damaged claim papers, not cipher. |
