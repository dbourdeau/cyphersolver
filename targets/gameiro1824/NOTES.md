# gameiro1824: Brazilian legation in London to the Marquês de Resende in Vienna, 1824-1827 (catalogue 4298, 4316, 4296, 4297), and two more pieces in the same key (AHI 271-4-3 (18), London 1825; AHI 233-1-3 (23), Vienna 1829)

## Result first
- **The registered key test missed.** The key built from 4298 alone was frozen and applied to the other three letters (test 2). It missed both bars: coverage 0.831 against 0.85, and word share 0.556 against 0.70 (shuffled-key 99th percentile 0.235). The test was also not blind, because 4316 had been decoded by eye before the freeze. The miss does not rule the key out. It comes from signs that have no agreed pencil value in 4298 and were dropped, which breaks words. Counted after the freeze, every group the frozen key does cover agrees with the final reading (162 of 162).
- **The key is not an independent solution.** It was rebuilt from a later pencil decipherment written letter by letter above the cipher of 4298 (hand and date unknown). It was then completed from readings of 4316 and 4296 that agree with the 1922-25 print. Test 1 passed: the key from p. 3 of 4298, scored against the pencil of p. 4, gave 0.983 on 68 groups (coverage 0.882) against a shuffled-key maximum of 0.267.
- **Three of the four passages were already read in print.** The *Arquivo Diplomático da Independência*, vol. 2, Grã-Bretanha (Ministério das Relações Exteriores, Rio de Janeiro, 1922-25; FUNAG facsimile, Brasília 2018) prints them with the cipher deciphered in small capitals:
  - 4298 (no. 8, 2 Nov 1824): pp. 136-137, cipher passage on p. 137;
  - 4316 (no. 11, 7 Feb 1825): p. 201;
  - 4296 (no. 13, 18 Apr 1825): p. 248.
  For these three, our readings are read from existing decipherments (the pencil and the print). The edition also confirms the date of 4298 as 1824 (the archive title says 1826).
- **What is new here:**
  - **A first reading of 4297** (no. 48, 30 Oct 1827, Itabayana, that is Gameiro Pessoa): "... o seu Collega, *Tatischeff*, estou em vespera de ultimar o negocio *com o Principe de Lieven*". The edition does not print this letter. 22 of its 30 groups take their value from the frozen key, and all 22 agree with the reading. The other 8 rest on values fixed after the freeze (see below).
  - **One correction to the print of 4298.** The cipher has "de Portugal; emfim, Portugal quer guerra"; the print has "de Portugal. Quer guerra".
  - **The key table**, `key/key_v1.tsv`.

## The documents
Arquivo Histórico do Itamaraty (AHI), Rio de Janeiro, Secretaria dos Negócios Estrangeiros do Império, Legação em Londres, 271-4-3. The digitized originals are on atom.itamaraty.gov.br, PDF files 271-4-3__51_, __10_, __12_ and __59_ (links in the catalogue entries).

| Catalogue | Dispatch | Writers | Cipher | Groups | Printed reading |
|---|---|---|---|---|---|
| 4298 | no. 8, London, 2 Nov 1824 | Brant and Gameiro Pessoa | PDF pp. 3-4, 16 lines | 268 | ADI vol. 2 p. 137 |
| 4316 | no. 11, London, 7 Feb 1825 | Gameiro Pessoa and Brant | postscript, PDF p. 3, 3 lines | 35 | ADI vol. 2 p. 201 |
| 4296 | no. 13, London, 18 Apr 1825 | Gameiro Pessoa | PDF p. 3, 8 lines | 130 | ADI vol. 2 p. 248 |
| 4297 | no. 48, London, 30 Oct 1827 | Gameiro Pessoa (Visconde de Itabayana) | two short passages, PDF p. 1, 4 lines | 30 | none; the vol. 2 index lists Itabayana to Resende from 1 Dec 1827 only |

## The system
The cipher is a homophonic substitution of Portuguese letters.
- **Signs.** Most letters have three or four signs: a one- or two-digit number, a pair of Latin letters, and a drawn symbol. For example, a = 7, rx or a bar; o = 6, xx or a crossed f; e = 4, or, or a bar ending in a curl.
- **Separators.** A dot stands between groups, and a comma or semicolon at many (not all) word ends.
- **Spelling.** ç is written with the s signs. ão is written a + o, and in 6 places it is followed by dx or 11, which mark the nasal.
- **Padding.** Some groups are read by neither the pencil nor the print: 8 at the start and 7 at the end of 4298, and the final group of 4296 (20). We take them as padding nulls, which is an inference.

The key table, `key/key_v1.tsv`, has 70 signs: 60 letter signs, 2 nasal marks, 7 nulls and 1 unread. Each row gives the sign's occurrences, the letters it occurs in and its value in the frozen key, if it has one. Two occurrences disagree with their sign's value:
- hr = n six times, but it stands under the m of "recebemos" (4298 L02);
- the curl-ended bar = e eleven times, but it stands for the ã of "Constituição" (4298 L10).

The polyphony rate is 0.022.

In `validation.tsv` (the sign-by-sign pairs) every place where the reading departs from the sign's value in `key/key_v1.tsv` is marked in brackets: the two occurrences above as `[m]` and `[a]`, and the eight padding groups of 4298 that use letter signs (lb, 55, db, nl at the start; 55, pl, 22, hl at the end) as `[-]`, read as nothing although the key gives them a letter. The nasal marks dx and 11 add no letter; their key value is written `-`. Decoded with the key, those eight padding groups give "f m g r" and "m h d p", which is not Portuguese; that they are padding remains an inference.

## Readings (spelling normalised as in the edition; cipher words in ⟦ ⟧ in `decryption/<catalogue>.txt`, English in `translation/`)
- **4298:** "As noticias que recebemos de Lisboa são taes que nos tirão a esperança de reconciliação; El Rei quer ser Imperador do Brasil; que o nosso amo passe a ser Regente; que se destrua a Constituição, e que o Brasil tome a si metade da divida public[a] de Portugal; emfim, Portugal quer guerra, e o Brasil lhe fará a vontade." The final a of "publica" is beyond the edge of the scan.
- **4316:** "P.S. Contamos de romper amanham a negociação." The print has the same text.
- **4296:** "Resta-me dizer que as Potencias do Continente estão mui ciosas da grande influencia que a Inglaterra vai ter na America; e he por isso que desejão agora a amisade do nosso amo. [20]" The print has the same words, spelled "vae" and "amizade".
- **4297:** "… as difficuldades que suscitou ahi o seu Collega, Tatischeff, estou em vespera de ultimar o negocio com o Principe de Lieven."
  - Tatishchev was the Russian ambassador in Vienna, and Prince Lieven the Russian ambassador in London.
  - This fits the next dispatch, which the edition prints: Itabayana's no. 51 of 1 Dec 1827 to Resende (ADI vol. 2 p. 417) sends him copies of the notes exchanged with Prince Lieven on the recognition of the Empire, the first dated 12 Nov 1827. This is consistent with the reading; it is not proof of it.

- **AHI 271-4-3 (18)** (no. 16, 20 May 1825, not in the catalogue; added 9 Dec 2026 from PR #1642, see below): "Aventuro este Officio para noticiar a V.Exa a partida do meu digno Collega o Sor General Brant, ⟦e a resolução que tomou ElRei Fidelissimo de reconecer por hum diploma seu ao nosso amo como Imperador do Basil; dando a Sir Charles Stuart a commissão de entregar ao Imperador o dito diploma, e de reclamar algumas concessoens que Portugal pretende haver do Brasil ...; no mesmo diploma he o nosso amo reconhecido herdeiro da coroa de Portugal;⟧ e parece que ⟦esta peça, [d]e que ignoro as demais partes,⟧ deve somente ⟦ser publica depois da sua entrega no Rio de Janeir[o]⟧" (`reading/oficio16_1825.txt`).
- **AHI 233-1-3 (23)** (Secreto no. 1, Vienna, 8 Oct 1829, Maceió to Aracati, paragraph II; added from PR #1642): "A partida de S. M. F. para o Brazil muito ⸢chocou⸣ esta corte; e agora que tendo partido he mal ⸢sem⸣ remedio, poder ⸢servir⸣ ⸢sem⸣ risco de contrariar ideas de nosso amo, nem de o [separar] de S. A. F., pode [servir], digo, para fazer grandes promessas futuras, lançar a culpa ⸢sobre⸣ os agentes do Imperador ..." (`reading/vienna_1829.txt`; ⸢x⸣ = given by the period decipherment where the cipher departs from the key).

Count: 259 of 265 cipher words are read: 4298, 4316, 4296, 4297 99 of 100 (the hole is "publica"); AHI 271-4-3 (18) 83 of 85; AHI 233-1-3 (23) 77 of 80 (70 as the key gives them, 7 from the period decipherment where the cipher departs from the key; 70 of 80 counted strictly). The padding groups are not words.

## 4297: what rests on what
`scripts/check_4297.py` reproduces the figures below (output in `verification/CHECK_4297.txt`).
- **Transcription.** Three AI readers transcribed the 30 groups (the transcription files are in `transcription/check_4297/`):
  - the settled transcription (T1 and the blind T2, before the freeze);
  - C, the cold checker (after the freeze, not blind to H);
  - H, a blind reader given only the page images, the sign names and the frozen key.

  Agreement: settled and C share 29 of 30 groups; C and H share 28 of 30; settled and H share 27 of 30. The three differences are these:
  - L12 g1, lz against bz: both are t.
  - L13 g7, lb against bb: neither has a value in the frozen key.
  - L14 g8, the small box on a stem (n) against a plain 4 (e). H wrote 4 first, then BOXHASH on a second look. That second look was prompted by the decode, so it is not independent; but on the ink the sign has a closed top and a stem running up above it with a cross-tick, like the n-sign of 4316 L02, and unlike the open 4s of L13 and L15.
- **Frozen key.** Applied unchanged, the frozen key gives `tatisc_e__ comopr_n_ipedel_e_e_`. That is 22 of 30 groups, and all 22 agree with the reading.
  - Two of those values rest on a single agreed pencil vote in 4298: lz = t and 22 = d.
- **Values fixed after the freeze (8 groups).** Each value is listed with its other occurrences:
  - pl = h: 4298 L15 "lhe", 4316, 4296;
  - lb = f: once, 4298 L13 "emfim", the passage the print leaves out (there only one of the two pencil readers could read the pencil);
  - COMB = f: 4298 L15 "fará", 4296 "influencia";
  - CROSSY = i, twice: 7 times in 4316 and 4296, never in 4298;
  - 3 = c: once, 4296 "influencia";
  - rl = v: 4298 "divida", "vontade", and 4296 "vai";
  - hr = n: 5 times as n, and once under the m of "recebemos".

  The values from 4316 and 4296 come from readings written after the print had been seen. The values 3 = c and lb = f are each seen only once outside 4297.

## Correction to the print of 4298
- **Cipher.** 4298 L13 has "... dl ; 4 , 55 lb x HOOK , 32 HASH 1 | lz 8 45 rx 5 ,", which reads "Portuga**l;** **e mfim,** **por|tugal,**". The pencil above has "e", then "m f i m", then "por". The mark between the 4 and the 55 may be a comma or a stroke of the 4; "emfim" reads either way. Checked on the full-resolution image of PDF p. 4.
- **Print.** ADI vol. 2 p. 137 has "DIVIDA PUBLICA DE PORTUGAL. QUER GUERRA E O BRASIL LHE FARÁ A VONTADE". The words "emfim, Portugal" are missing, probably an eye-skip from one "Portugal" to the next.

## How it was done
1. **Transcription.** Two AI readers transcribed all four passages sign by sign from the full-resolution page images, and both read the pencil over 4298 separately:
   - T1, the lead agent;
   - T2, a blind second agent (Claude Opus), which saw only the images and a naming brief.

   Differences were settled on the image (`transcription/`, `scripts/settled.py`).
2. **Key.** `scripts/build_key.py` takes a sign's value from 4298 only where both pencil readings agree on the letter over that group. Ties give no value.
3. **Freeze.** The protocol, scripts, keys and word lists were hashed (`verification/freeze/brazil1825_v1.sha256`, sha256 015aee5d…cdf09). The hash was stamped by an RFC 3161 time-stamping authority (DigiCert) at 08:57:59 GMT on 9 Dec 2026; FreeTSA answered HTTP 500 twice at 08:57 GMT. `verification/check_freeze.py` checks the manifest against this folder.
4. **Measurement,** run once: `scripts/measure.py` gives `verification/RESULT_v1.json`.
5. **The edition.** The 1922-25 edition was found, downloaded and opened after the freeze, between 08:58 and 09:03 GMT on 9 Dec 2026. The readings in `scripts/reading.py`, and so the values of `key/key_v1.tsv` that are not in the frozen key, were written after that. These times rest on local file times.
6. **Disclosure.** While classifying the system before the freeze, the lead agent decoded 4316 by eye and glanced at 4296 and 4297.
7. **Statistical validation.** `docs/_validate.py` (pt-modern, order 4) on all four readings (`validation.tsv`, 462 tokens, 69 types): the reading scores -2.136 per letter; random keys score -7.05 (z 11.5); a key annealed onto shuffled text gets a best of -3.579; verdict: pass. Two limits:
   - the annealer reached only -3.127 on the real text, so with 6.7 tokens per type it is weak here;
   - the readings of 4316 and 4296 follow the print.
8. **Readability check.** `docs/_check_reading.py` scores these files low because its Portuguese word list lacks period words such as constituição, negociação, amanham and potencias. The readings agree word for word with the 1922-25 print wherever the print exists.

## Cold check (9 Dec 2026)
An AI agent (Claude Opus) that built none of the package did the following:
- reran every script twice from clean copies, with byte-identical outputs and the stated numbers;
- verified the manifest hashes and the DigiCert reply (imprint = manifest hash);
- re-read 4297 from the image, with one further blind AI reader (above);
- checked the 4298 correction on the image and on the printed page;
- checked that ADI vol. 2 pp. 137, 201 and 248 print the three passages deciphered.

It also restored one dropped word: `scripts/reading.py` had marked the "As" of "As noticias" (4298 L01 g9-10, read "as" by both pencil readings and by the print) as padding. This changes two exception notes in `key/key_v1.tsv` and nothing else.

## Maintainer review (9 Dec 2026)
- The DigiCert reply's imprint equals the SHA-256 of `verification/freeze/brazil1825_v1.sha256` (08:57:59 GMT); the
  seven repository files the manifest names still match it (the two word lists are fetched, not committed). The test is
  not in the `tools/holdout/` format, so `tools/holdout/check.py` does not score it.
- The four decryptions read as Portuguese sentences (reading reviews in the profile, grade A). Count: 99 read of 100
  cipher words (4298 58 of 59, 4316 6 of 6, 4296 29 of 29, 4297 6 of 6).
- Not rechecked here: the print (funag.gov.br) and the AHI scans (atom.itamaraty.gov.br) could not be reached from the
  review session, so issue #1584's page references rest on the contributor's citations and cold check. The four
  catalogue entries leave the catalogue on the readings themselves, which do not depend on the print.
- Outcome: `key recovered based on adjacent plaintext` (the pencil decipherment over 4298), with parts: 4298, 4316 and
  4296 read from existing decipherment (pencil and print), 4297 read with the key.

## Two more pieces in the same key (PR #1642, Brice Dudout, 9 Dec 2026; maintainer review round 32)
Contributed by Brice Dudout (with Claude Opus agents): `NOTES_addendum_0912.md`, `transcription/oficio16_1825/`,
`transcription/vienna_1829/`, `key/key_additions_0912.tsv`, `verification/oficio16_prereg/`, `verification/vienna_1829/`.
The images were taken at the AHI and are not published. The key is ajbeling's, applied unchanged with a few added values.
- **AHI 271-4-3 (18)**, no. 16, London, 20 May 1825, Gameiro Pessoa to Resende (not in the catalogue). 422 groups; two blind
  AI transcriptions (7 disagreements settled on the image). The registered word-share measure missed its bar (0.743 with
  the declared sign-name mapping, 0.635 raw, bar 0.85; best of 200 shuffled keys 0.20); one exploratory decode was made
  before the registration. The reading does not depend on that measure: the decode builds one Portuguese period.
  Review corrections: (1) the opening groups fm, 6, df rm WAVE, 14 (decode "o ... d") are taken as padding, as the
  opening of 4298 (lb fm oo, 55 df, db nl, 14 ...) shares fm, df and 14, and the text reads on from "e a resolução", which
  continues the clear "a partida do ... General Brant," (an inference, like the padding of 4298); the contributor counted
  them as ten unread groups. (2) The sign pe before "e que" is read d from the sense ("esta peça, de que ignoro as demais
  partes") and counted as a hole. (3) The key gives "ser publica", which reads as Portuguese ("be public"); the
  contributor's "publicada" was an unmarked change and is dropped. (4) `decryption/oficio16_1825.txt` is now the raw key
  output, with the contributor's annotated decode kept below it; the reading with its marks is `reading/oficio16_1825.txt`.
  Count: 83 of 85 cipher words.
- **AHI 233-1-3 (23)**, Secreto no. 1, Vienna, 8 Oct 1829, Maceió to Aracati, paragraph II (333 groups). The 1824 key
  decodes it; a period "Decifrado" of the same paragraph in the same file (PDF pp. 9-10), read after the decode, gives
  36 = v, 34 = f, 42 = z. So the Vienna legation still used the London nomenclator in 1829: one key, so this target.
  Where the cipher departs from the key, the decipherment gives the word: 4.44 (e s) where the sense wants s e (sem twice,
  servir), 9.6.4.44.6 for nosso, 36.26.3.6.8 for chocou, 44.6.1.9.1.4 for sobre and 18.4.3.6.4 for teve (1.9 and 3.6
  may be 19 = b and 36 = v split by a dot; not checked on the image). Holes: "separar" and the second "servir" (in a
  clause the decipherment leaves out) and group 41 (fiz..ão). Count: 77 of 80 cipher words.
  The contributor classed this part "read from existing decipherment"; the decode with the key came first and the
  decipherment only fills the departures, so it is classed with the target's method here.
- Not read: AHI 224-4-13 (24), Paris 1823, a numeric cipher with key markers; the 1824 key does not apply. Another key:
  not part of this target.
- Catalogue correction: AtoM `Lon-Ofic_271-4-3_1826-11-02` is catalogue 4298; its AtoM date 1826 is wrong (as above).

## Reproduce
From `scripts/`:
- `python3 fetch_lexicon.py` fetches the two word lists (not committed) to the path `lexicon.py` expects.
- `python3 build_key.py` rewrites `key_K0.json` and `key_p3.json`.
- `python3 measure.py` writes `RESULT_v1.json` here; it equals `../verification/RESULT_v1.json`.
- `python3 key_v1.py` writes `key_v1.tsv` and `decode_v1.txt` here; they equal `../key/` and `../decryption/`.
- `python3 exploratory.py` prints the same as `../verification/EXPLORATORY_after_freeze.txt`.
- `python3 check_4297.py` prints the same as `../verification/CHECK_4297.txt`.
- `python3 make_validation.py` writes `../validation.tsv`.

## Credits and earlier readers
- The legation's clerks who enciphered the passages.
- The unknown pencil decipherer of 4298. The pencil agrees with the 1922-25 print and may be the editors' working copy, which is not proven.
- The editors of the *Arquivo Diplomático da Independência* (1922-25), who printed the readings of 4298, 4316 and 4296; FUNAG for the 2018 facsimile.
- Daniel Bourdeau's catalogue sweep of AHI 271-4-3 (6 Dec 2026), which found and described the four cipher passages.
- Transcription, key reconstruction, tests and the 4297 reading: Andrew Beling (ajbeling), with AI agents. No person has checked the transcriptions or the readings.

## Remaining gaps
- 4298: the 15 padding groups (8 at the start, 7 at the end), and 4296: the final group 20. Neither the pencil nor the print reads them; we take them as nulls, which is an inference.
- 4298 L12: the last letter of "publica" is beyond the edge of the scan.

- AHI 271-4-3 (18): the sign pe (read d from the sense, once) - blocker: open-codes; the opening groups taken as padding are an inference.
- AHI 271-4-3 (18): the last letter of "Janeiro" - blocker: illegible; cut at the binding (contributor's note).
- AHI 233-1-3 (23): "separar", the second "servir", group 41 - blocker: open-codes; a clause the period decipherment leaves out, and a group with no value elsewhere.

## Not compared (untried)
- ADI vol. 2 was not checked for no. 16 of 20 May 1825 (AHI 271-4-3 (18)); funag.gov.br is not reachable from the review session.
- The other dispatches of AHI 271-4-3 were not paged for more cipher.
- The archive's separately catalogued translations in the same series were not compared.
- Resende's own papers and any decipherments made in Vienna were not looked for.
- ADI vol. 4 (Áustria) was checked by its index only.

## Transcription doubts
- 4297 L12 g1 (A1): settled bz; T2, C and H read lz. read: t (both signs are t); checked: image, decode, transcription (four readers).
- 4297 L13 g7 (A2): lb, or bb if the filled first letter is a blot. read: f; checked: image, decode, transcription (T1, T2 and C lb; H bb); bb has no value anywhere.
- 4297 L14 g8 (B1): BOXHASH, small box on a stem, against a plain 4. read: n; checked: image (closed top, stem above with cross-tick, as in 4316 L02), decode, transcription (T1, T2 and C BOXHASH; H 4, then BOXHASH on a second look prompted by the decode).
- 4297 L14 g14 (B1): curl-ended bar (DASHC = e) against bar with a block hanging below (HOOK = m); the blob is blotted. read: e ("de"); checked: image, decode, transcription (all four readers DASHC).
- 4297 L15 g2 (B2): rl, or nl, because only one minim stands before the l. read: v; checked: image, decode, transcription (all readers rl; H notes nl).
- 4298 L13 separator after g11: a comma or a stroke of the 4. read: e mfim (emfim either way); checked: image, decode, transcription, pencil.
- 4298, r against b and l against h after a tall first letter: L01 g10 lr{?hr}, read: s ("As"); L02 g17 dl{?db}, read: l ("de Lisboa"); L09 g6 bz{?lz}, read: t; L10 g12 lr{?hr}, read: s; L15 g1 nl{?nb}, read: r; checked: image, decode, transcription (T1, T2), print.
- 4298 ox against rx (L02 g1, L05 g2, L15 g13). read: a; checked: image, decode, transcription, print.
- nr against ur (4298 L09; 4316 L01). read: d (both signs d); checked: image, decode, transcription, print.
- Digits: 4298 L13 7{?9}, read: a; L14 45{?48}, read: g; L15 7{?y}, read: a; L11 last group 1 with a loop cut off at the edge (probably 18), read: t; checked: image, decode, transcription, print.
- Padding groups: 4298 L16 51{?54} and on{?om}; 4296 L08 20{?2o}. read: none (nulls); checked: image, decode, transcription; no reading in pencil or print.
- 4298 L10 zl (not zb; T2 corrected T1), read: c; 4316 L02 the i-sign (not +; T2 corrected T1), read: i; checked: image, decode, transcription, print.
- AHI 271-4-3 (18), 7 disagreements between the two blind transcriptions (P1L08 g and P1L16 g1 DASHC; NEW1/NEW2 = LBAR; dx/dv; ll/lb; xx/xa; br/lr) - read: as in `verification/oficio16_prereg/NORM-DECLARATION.txt`; checked: image (contributor, full resolution), decode, transcription (two readers).
- AHI 271-4-3 (18), b against l after a tall first letter (br/lr, bz/lz, zb/zl, db/dl) and n against u (nr/ur) - read: by the declared mapping (br = lr etc.); checked: image (the contributor settled br/lr on the full-resolution crops, NORM-DECLARATION.txt), decode, transcription (two readers); the mapping was chosen after one exploratory decode.
- AHI 271-4-3 (18) P1L17 pe (or fe) - read: d from the sense, a hole; checked: image (both AI transcribers on the full-resolution page, not seen by this review), decode, transcription (two readers); not on any other page.
- AHI 233-1-3 (23) C07 34.8.18.8.1 against 18.81, C10 41{?44}, C11 42{?12}, C02/C04 9{?3}, C01 19{?18} - read: as in CONS_23.txt (8.1 not 81, settled by the contributor on the image; 41 unread; 42 = z; 9 = n; 19 = b); checked: image (AI transcribers and contributor, not seen by this review), decode, transcription (two readers), period decipherment.
- AHI 233-1-3 (23) C08 1.9 and C12 3.6 - read: as transcribed (the reading takes sobre and teve from the decipherment); checked: image (both AI transcribers wrote the dot, no person has looked), decode, transcription, period decipherment; stays open.
- The pencil over 4298 is faint in L08, L12-L13 and L15. read: the cipher groups as transcribed (only groups where both pencil readings agree gave key values); checked: image, decode, transcription (T1, T2).
