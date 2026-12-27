# BnF Archives et manuscrits, Oriental fonds (Arabe, Persan, Turc) sweep (30 Nov 2026)

Run with the `/sweep` skill (lead harness, `research/harness/`) by Daniel Bourdeau with Claude Opus 5.5 (planner and
checks), Claude Haiku (triage, prior art) and Claude Sonnet (rank, leaf). In all: 8 agents, about 0.8M subagent
tokens, and about 160 requests to archivesetmanuscrits.bnf.fr (search pages and notices), with no block.

**Result: no new ciphertext lead.** BnF's Oriental notices that use cipher vocabulary turn out to be riddle
collections, lettrist and occult works, or treatises. The two cryptographic treatises are alphabet tables, as far
as the sampled pages show. The sweep adds 7 key and alphabet leads, and it closes the transliterated-term route for
these fonds.

## What was already done (not repeated)

- 6 and 15 Nov 2026 (`sweep_2026-11_arabic`, `sweep_2026-11-15_arabic/part_C.md`): Archives et manuscrits with French
  descriptive terms (cryptographie, cryptogramme, écriture chiffrée/secrète, alphabet secret, caractères de convention,
  en chiffres, lettre chiffrée …), and De Slane's catalogue in full text (41 hits). Those passes produced
  Arabe 1966 (`targets/arabe1966`) and Arabe 2562.
- 24 Nov (`sweep_2026-11-24_arabic_treatises`): copies of the Arabic cryptology treatises, through other libraries and
  YEK. Gallica SRU was 403.

## Route

- `POST https://archivesetmanuscrits.bnf.fr/resultatRechercheSimple.html` (`TEXTE_LIBRE_INPUT`, `DOC_NUMERISE_INPUT_RADIO=all_docs`)
  in a cookie session, then `GET resultatRechercheSimple.html?nbResultParPage=100&pageEnCours=<n>`; notices at
  `/ark:/12148/cc…`. Adapter: `research/harness/adapters/bnf_am.py`. Hits outside the Oriental fonds, and the pages of
  the Vajda index, are dropped in code without fetching the notice.
- The search appears to ignore diacritics: `muʿammā` also finds the nisba Muʿammāʾī.
- Paging: a few result pages parsed fewer hits than the total shown (for example 136 of 172 for "écriture inconnue").
  This was an adapter bug, and some of the lost hits were Oriental: see "Re-run of 25 Dec 2026" below.
- Page images: Gallica IIIF through `openapi.bnf.fr` (`gallica.bnf.fr` is 403 to scripts).

## Terms and hits (all BnF collections; Oriental-fonds rows in brackets)

`muʿammā` 8, `mu'amma` 5, `rumūz` 43, `aqlām` 3, `Ibn Waḥšiyya` 3, `Šawq al-mustahām` 2, `Ibn al-Durayhim` 1,
`Qalqašandī` 2, `ʿilm al-ḥurūf` 12, `chiffrée` 181, `cryptographique` 15, `cryptogramme` 2, `alphabets` 103,
`caractères inconnus` 12, `écriture inconnue` 172, `énigmes` 214, `logogriphe` 4. Oriental rows after the rules:
126 (Arabe 76, Persan 42, Turc 25, before the index drop). Left out: `chiffré` (9,775 hits, foliation),
`talisman` (72, magic), and `taʿmiya` (0).

## Funnel

| Stage | Out |
|---|---|
| harvest | 598 hits |
| rules | 472 dropped (outside the Oriental fonds, Vajda index pages) → 126 |
| triage (Haiku, with a source note on *muʿammā*, lettrism and riddles) | keep 12, key 5, drop 109 (all 109 read by hand; none wrong: *muʿammā* riddle treatises and divans, the *Rumūz-i Ḥamza* romance, Qur'an-reading sigla, alchemical *rumūz*, the nisba Muʿammāʾī, "raison inconnue" artefacts) |
| dedup | 0 known |
| rank (Sonnet) | A 0, B 2, C 10 |
| stages 4–7 (tier B, since A was empty) | 2 → reclassified as key and alphabet material by the main session |

## Finds: key and alphabet leads (7)

- **Arabe 6805**, *Šawq al-mustahām fī maʿrifat rumūz al-aqlām*, attributed to Ibn Waḥšiyya (Gallica
  btv1b52501944j and btv1b10884823x). The leaf agent saw alphabet tables (signs over red Arabic values) and prose
  on 6 of 276 canvases. No running ciphertext was seen; worked examples elsewhere in the volume are not excluded.
  The second ark was not opened.
- **Arabe 2703**, *Ḥall al-rumūz wa-fakk al-aqlām* (btv1b10884388r, btv1b110018991): sign tables on 6 of 65 spreads.
  The main session checked f. 20: named sign families (*ḥurūf al-dhālāt, al-hāʾāt, al-wāwāt, al-bāʾāt, al-jīmāt*)
  **with no letter values**, i.e. lettrist sign inventories, not a key. Its siblings Arabe 2676 and 2657 were not
  opened.
- **Arabe 6134**, "Recueil d'alphabets cryptographiques, recueillis à Zanzibar, par M. de Vienne, consul de France"
  (18th-c. hands per the notice; Gallica btv1b10031475k, microfilm, 55 views). **Opened in full by the main session.**
  The volume holds about 45 alphabets, one per page, each headed "qalam <name> ʿalā tartīb abjad" (f. 6: *qalam
  al-barāwī*, the script of Barawa/Brava on the Somali coast), with each invented sign written over its Arabic
  letter: substitution keys with their values, some of them numeral alphabets. There is no ciphertext in it. It
  reads nothing in the repository: the only Zanzibar lead (1613, Mackinnon papers) is English commercial telegraph
  code. Kept in `key_leads.json` for any Swahili-coast Arabic-script cipher that turns up.
- Arabe 4651 (calques of Samaritan, Hebrew, Greek and "cabalistic and hermetic" alphabets with Arabic explanations),
  two "Recueil d'alphabets magiques", and a "Pièces … alphabets magiques" lot (talismanic).

## Re-run of 25 Dec 2026 (hits the adapter had lost)

The site puts neighbouring hits of one volume or finding aid under a single heading, and `bnf_am.py` kept only the first
of each group. It now reads them all and logs a warning when the rows read differ from the total shown. The 17 terms were
run again: every term reads its full total ("écriture inconnue" 172, "alphabets" 103, "chiffrée" 181), 763 distinct hits
against 598. Of the 165 new ones, 152 are in other fonds and 13 are Oriental: 6 catalogue rows (4 Arabe, 2 Persan, no
Turc) and 7 pages of the Vajda index. All 13 notices were read by the main session (Claude Opus 5.6); no page image was
opened. Rows and verdicts: `missed_rows_2026-12-25.json`. `funnel.json` is left as it was. About 80 requests, no block.

**Result unchanged: no new ciphertext lead.**

- **Key and alphabet lead (1):** Arabe 2595, 7°, ff. 136v-148v, a treatise on natural magic with "un grand nombre de
  signes cabalistiques et d'alphabets de convention" (notice). Not opened. Another treatise in the same volume states the
  dotted-digit rule used in `targets/qusuny1700`.
- **Dropped (5):** riddle treatises and collections (Persan 46 ff. 87-94v, Persan 285 ff. 351-360v, Arabe 3417 f. 13v,
  Arabe 4446 f. 80v) and al-Nābulusī's predictions (Arabe 1627 ff. 107-204v).
- **Index pages (7):** the adapter drops these because the manuscripts they list should be hits of their own. That does
  not always hold. Arabe 2698, 2718, 2728, 2680, 2716 and 2307 were not in the funnel. One of the lost index rows, Arabe
  2698 ff. 74-78, is the treatise whose enciphered page (f. 75v) was found by another route and decoded on 23 Dec 2026
  (`targets/arabe2698`); 2718 and 2728 are read in `targets/qusuny1700`. The notices of 2680, 2716 and 2307 name no cipher.
  The 17 index rows that the first run did have were dropped by the same rule, and their shelfmarks were not followed up.

## What is left

- Page two letter-science treatises, Arabe 2680 ff. 16-47 and Arabe 2716 ff. 151v-167 (both 17th c., digitised; no
  record in the repository of either having been opened). Their notices name no cipher, but neither does the index entry for Arabe 2698, which has one.
  Also Arabe 2595 ff. 136v-148v (alphabets).
- Follow the shelfmarks in the 17 Vajda index rows of the first run (`funnel.json`, dropped by rule).
- Page through Arabe 6805 in full (both arks) for worked examples of the alphabets. Most likely there are none.
- Blochet's catalogue of the Arabic *nouvelles acquisitions* (Arabe 4666–6753) and Vajda's index, in print: not
  grepped. Most of their notices are on Archives et manuscrits, which this sweep searched, but the printed index
  entries are terser and may use other words.
- The 10 tier C rows stay unqueued (`review.md`).
