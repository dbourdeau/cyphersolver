# Arquivo Histórico Ultramarino, Timor 1703 sweep (19 December 2026)

Run by Brice Dudout with Claude agents (Opus and Sonnet), from the contributor's own network. This is a one-lead sweep: it puts into the format asked for in [issue #218](https://github.com/dbourdeau/cyphersolver/issues/218) a lead reported on 2 November 2026. It does not cover the AHU.

## Found

One row in [candidates.json](candidates.json): Coelho Guerreiro to Pedro II, Lifau, 29 September 1703, AHU_CU_TIMOR Cx. 1 D. 15, Anexo 2 ([digitarq](https://digitarq.arquivos.pt/documentDetails/8c14754c2f4642ca8351cc3540cc7048)), class A. It is an **existing decipherment**: the archive filed a contemporary clear copy of the whole letter with it and a marginal hand deciphers part of the opening page. It is a lead for the key and the system (homophonic, two homophones per letter, three-digit nulls), not for an unread text. The key was rebuilt from the clear copy and measured once on a held-out part: 0.940 characters against 0.338 for the best of 200 shuffled keys. The freeze did not leave the contributor's machine, so the measure is not a vetted result. A target folder with the key and its replay script is in the pull request `timor1703`.

## Searched

- digitarq public JSON API (`/api/docs/details/<id>` for the record, `/api/rdigital/<id>` for the list of the 218 images of the dossier), one request every 3 to 4 seconds, no error, no block. The images were looked at in reduced copies: ciphered original m0073-m0089, clear copy m0091-m0100, consulta m0001-m0051. The other annexes (m0059 on, m0101 on) were only identified, not read.
- Repository, checked again on 19 December 2026 against origin/main: no row for this piece in `catalogue.json`, `research/leads.json` or `targets/` before issue #218. It appears afterwards only in raw harvest files of 14-15 November ([africa_portugal](../sweep_2026-11-14_africa_portugal/), [chrome_wave8](../sweep_2026-11-15_chrome_wave8/)) and in the exclusion list of [india2](../sweep_2026-12-02_india2/d_european_in_india/NOTES.md), which leaves it out as read (clear translation filed) and as Timor being outside its area. This row does not contradict that note; it records the piece as a key lead.
- DECODE keyword search ("Timor", "Coelho Guerreiro"): 0 records (2 November, repeated 19 December). Weak evidence, as SWEEP.md says.
- Cryptiana and web search: nothing on this letter or this cipher.

## Blocked or not done

- Boxer 1940, Leitão 1952, the "Livro de Rezão" (1956, a book of accounts) and Vilas Boas Tavares 2018 are not online; the letter's contents may be printed there. Not consulted.
- About 60% of the cipher pages (m0078-m0081, m0084-m0089) are not transcribed; the clear copy already gives their text.
- No complete `vetting` block, hence none in the row: the print editions above are the open point.
- No licence for the digitarq images is stated, so none are in the repository.

## Left

The rest of the AHU is not swept by this folder. Pieces of the same cipher without a clear copy would be the real targets (AHU Timor Cx. 1-2, 1702-1705; Macau; Índia 1703-1705); none has been found yet.

Prepared with Claude agents
