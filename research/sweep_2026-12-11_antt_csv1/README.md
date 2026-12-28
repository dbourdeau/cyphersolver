# Torre do Tombo, Colecção de São Vicente liv. 1 sweep (2026-12-11)

Run for Andrew Beling (ajbeling) by an AI agent (Claude Opus 5.5, in Claude Code) on 11 Dec 2026, 13:53-15:40 EST. The volume was paged image by image; its catalogue entry does not mention cipher. Result: **no cipher seen on any of the 816 images**. `candidates.json` is `[]`. The volume does hold the clear minutes of letters sent in cipher to the ambassador António de Saldanha in 1552, and the clause that gave him his cipher (key leads, below).

A second AI agent that built none of this re-checked it on 27 Dec 2026 (below).

## The volume

[PT/TT/CSV/1](https://digitarq.arquivos.pt/documentDetails/021ab8eac12a4f1d9e5df9bf16bb413d), Arquivo Nacional Torre do Tombo, Colecção de São Vicente, liv. 1: "Cartas várias sobre os negócios de Roma ... D. Sebastião e D. João III. Bispo de Viseu Miguel da Silva", 1540-1557, about 402 numbered folios (the catalogue notes that ff. 283-284 are missing). It opens with a 19th-century index (m0005). It holds minutes and received letters of João III's diplomacy:
- the Rome embassy of Cristóvão de Sousa (1540-41), with his long holograph despatches on the Inquisition and on the flight of Cardinal Miguel da Silva, bishop of Viseu;
- letters of the cardinal himself and of Cardinal Santiquatro;
- the embassy of António de Saldanha to Charles V (1552-54; endorsements of 1554 at m0624 and m0668), with the clear minutes of his instructions;
- Brás de Alvide's embassy in France (1550-55).

Languages: Portuguese, Italian, Latin, a little Spanish.

It was chosen because the Torre do Tombo catalogue sweep (`research/torre_do_tombo/README.md`) found that this collection's summaries never say whether a letter is in cipher. Its ciphers therefore cannot be found by search. Diplomatic correspondence of 1540-1557 with Rome and the Emperor is where Portuguese ciphers of the period should be.

## Route and method

- **Search terms:** none were run. This was a paging sweep of one volume, not a catalogue search.
- **Route that worked: DigitArq's open JSON API** (no login).
  - The scan list: `GET https://digitarq.arquivos.pt/api/rdigital/021ab8eac12a4f1d9e5df9bf16bb413d?fromIndex=0&max=3000`. It gives 816 files, m0001-m0818; m0027 and m0028 are not in the list.
  - Each scan: `GET /rdigital/dissemination?fileId=<id>`. The JPEGs are mostly about 1,300 x 1,860 px (median 1,307 x 1,866); widths run from 1,196 to 2,522 px.
  - One request at a time, with a 3 s pause (4-5 s between requests in practice) and an honest User-Agent.
  - Scan m0209 answered HTTP 500 three times. The first run stopped there. The second run, with a back-off of 60 s and then 300 s, was served. There was no 429 or 403.
- **Blocked routes:** none on this host.
- **Thumbnails.** Each scan was reduced at once to a 420 px wide greyscale thumbnail, and the full image was deleted (`antt_sweep.py`).
- **Near-blank pages set aside.** Pages with almost no ink inside the margins (dark-pixel share under 0.4%) were set aside: 272 of 816, being blank versos, covers, colour charts and versos with only a short endorsement.
- **Contact sheets.** The other 544 were laid out 12 to a contact sheet, and the agent looked at every sheet. The 544 include a few sides with only show-through or an endorsement (for example m0312, m0624 and m0778).
- **Full size.** Pages that looked doubtful were opened at full size: m0299 (a dense Cristóvão de Sousa despatch, plain Portuguese) and m0425 (below).

## Result

No page carries cipher: no runs of figures, invented signs or letter groups, no interlinear decipherment, no key.

## Key leads: clear texts of letters sent in cipher, not ciphers

These are recorded here rather than in `candidates.json` because none of them is ciphertext. Read on the full-size scans:

- **f. 188 (m0388), the instruction to Saldanha, Almeirim, 16 Feb 1552.** Its last item issues the cipher: "Item levareys huma cifra pela qual me screvereys aquelas cousas em que vos parecer que ha perigo ...".
- **ff. 209-210 (m0425-m0427), King João III to Saldanha, Lisbon, 13 Apr 1552.**
  - The minute is headed "Esta foy escripta em cifra a Ant.º de Saldanha e levou[-a] Boroa pela posta de Lixboa, 4.ª feira de trevas, xiij dias do mes de Abril de 1552". Boroa is presumably the courier.
  - It is endorsed on f. 210v (m0428) "[em] cifra ... [por] Boroa a xiij dias dabril de 1552 de Lixboa".
  - Almost every line of it is underlined.
  - It concerns the Emperor's request, made through his ambassador Lopo Furtado [de Mendoza], to join the Portuguese fleets to his against the French, and the hulks taken in the Channel.
  - m0426 holds a second minute that is not underlined: what Lopo Furtado said about the peace.
- **ff. 211-212 (m0429-m0431), a memorandum on the coastguard and convoy fleets.** It is endorsed on f. 212v (m0432) as going to Saldanha by Boroa on 13 April 1552, "e cifra" or "em cifra" (the reading is uncertain), so this paper probably went in cipher too.

If the cipher copies Saldanha received survive, these minutes are their plaintext, and they would rebuild part of the Portuguese embassy key of 1552.

A follow-up search on 11 Dec 2026 did not find them. It looked at ANTT Corpo Cronológico I maços 85-92, at ff. 183-336 of this volume at full size, at DigitArq search, at the BNP manuscripts and at DECODE. Simancas (PARES) could not be reached from our network that day.

## Cold check, 27 Dec 2026

A second AI agent, which built none of this, looked at 53 sampled scans at their native resolution (random seed 20261227):
- 25 written scans of m0366-m0680;
- 20 written scans fetched fresh, 10 of them in the dense Rome despatches m0265-m0364;
- 8 scans from the near-blank list.

It saw no cipher. None of the near-blank scans has text of its own; m0196 and m0808 carry only endorsements. It re-ran the ink rule on 338 scans, and the rule reproduced the near-blank list exactly.

The cold check also found the endorsements at m0428 and m0432 and the clause at m0388, which the thumbnails of the first pass had missed. They are now listed above.

## Limits

- The thumbnails were 420 px wide. A cipher run of a few words inside a dense cursive page could be missed, notably in the 1541 Rome despatches (m0265-m0364). Whole cipher paragraphs, tables and figure groups would not be missed.
- DigitArq's full-size scans are narrower than the 1,500 px that `research/SWEEP.md` asks for to rule out glosses. Some Rome pages with bleed-through (m0273, m0287, m0330, m0331) are hard to read even at full size.
- Endorsements on the near-blank versos were not read in the first pass. Headings such as "escrita em cifra" are small: the first pass noticed only the one on m0425, and the cold check found two more.

## What is left

- The other Colecção de São Vicente volumes (liv. 2-26 and later), by the same method. Liv. 3, 6, 7, 8 and 10 cover 1499-1568 and are digitised.
- The cipher copies of the Saldanha letters of 1552: Saldanha's papers, Simancas, Vienna.

Scripts: `antt_sweep.py` (harvest, thumbnails, contact sheets). No images are kept in the repository.
