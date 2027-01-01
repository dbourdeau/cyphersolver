# Le Matin, Petite correspondance, the "B. B." notices, 1 February - 19 August 1895 (catalogue 9648-9658)

Status: read in part (14 Dec 2026; recounted 17 Dec 2026 with the 9 March notice): 74 of 93 cipher words read from the key unchanged (0.796, strict count of the read bar); 15 more read after a marked correction of a printing slip, 2 unread, 2 blotted. Key recovered from ciphertext-only; key state: recovered (Caesar shift 15).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Twenty-one notices in the *Petite correspondance* column of *Le Matin* (Paris), page 4, from 1 February to 19 August
1895, written in the same cipher by two lovers (the 21st, 9 March, added 17 Dec 2026 from issue #2577). Most are headed or signed B. B. (printed B. B., B.B., Bb. or BB;
the BnF OCR often reads it "8.8." or "88."). One, 3 August, is headed T. F. 19 but uses the same cipher and the
same phrases (*onze et demi*, *Tout à vous*). The folder started on 13 Dec 2026 with the 19 August notice alone
(catalogue 9658, "Auffay"); on 14 Dec 2026 the other nineteen were read with the same key and joined to it, since
one key belongs in one entry (writeup skill, "One key, one entry"). The slug keeps its first name.

Eleven of the twenty notices are catalogue entries: 9648 (11 May), 9649 (19 May), 9650 (8 Jun), 9651 (11 Jun),
9652 (16 Jun), 9653 (1 Jul), 9654 (3 Aug), 9655 (17 Aug), 9656 (23 Mar), 9657 (4 May), 9658 (19 Aug). The other
nine (1 Feb, 24 Feb, 16 Mar, 13 Apr, 23 May, 1 Jun, 3 Jun, 22 Jun, 29 Jun), and the tenth found later (9 Mar), had no entry. A B. B. notice of
10 August is all in clear (*Très triste. Comprends pas lettre ...*) and is not counted. Catalogue 9646, 9647
(M. M. and M., January 1895) and 9659 (L. 13, December 1895) use other ciphers and are not part of this target.

## Credit

minimumnz (with Gemini 4 Neon, an AI transcription; no person checked the facsimiles) sent ten of these notices (catalogue 9648-9657, PR #2303, 14 Dec 2026) transcribed from the same Gallica page-4 facsimiles and read with the same shift-15 key. The ten transcriptions are identical to ours group for group, so the PR was closed as a duplicate of this folder; it stands as an independent transcription check and is credited as transcription.

minimumnz (with OpenAI Codex and OpenCV; no person checked the facsimile) found the 9 March 1895 notice (issue #2577,
17 Dec 2026) by matching the column heading and envelope templates on 61 March-April page-4 scans, transcribed it and
read *samedi* with the shift-15 key. Credited as new cipher for that notice.

## Sources

BnF Europeana OCR export (`.archive850/le_matin.zip`, `1895/<date>/<date>.metadata.fulltext.json`,
`contentAsText[3]`) to find the notices; Gallica facsimiles (page 4 of each issue, `f4`) through
`openapi.bnf.fr` IIIF for the transcription. The arks are in `transcription.txt`. Crops are in `img/` (git-ignored:
`img/snip_x2.png` for 19 Aug, `img/series/crop<MMDD>.jpg` for the others; the 9 March crop is the issue's IIIF region `bpt6k556175g/f4/150,6446,877,219`). The notice moves around the page from
issue to issue; each was found by OCR-matching its own words on strips of the page (easyocr), then cropped.

## Text and reading

`transcription.txt` has the twenty notices as printed (one paragraph each); `cipher_words.txt` lists the cipher
groups of each; `texts/<date>.cipher.txt` the letters (for the length counts). `reading.md` and `translation.md`
give the reading and an English version of each. Examples:

- 23 Mar: *suis de **semaine**. Si **m'aimez**, écrire. Triste et **t'aime**.* ("I am on duty this week.")
- 11 May: *Supplie écrivez, **consigné**.* ("confined to barracks"); 1 Jul: *Avais **permission**, mais suis **consigné**.*
- 23 May: *dites à **vo[s] parent[s]** vos **sentiment[s]** bien arrêtés. **À toi ma vie je t'aime**.*
- 3 Jun: *J'écris à **mère**; serment. **Vous pour toujours**.*; 8 Jun: *Ai écrit **à oncle**. Parlez-lui. ... Pressée.*;
  11 Jun: *Ai fait exactement ce que **oncle a dit**.*
- 16 Jun: ***Venez dimanc[h]e minuit**, **[j]'ai** 2 **jours**. Voudrai **embrasser** BB avant **départ***.
- 19 Aug: *Tâchez **partir** bientôt. Serons à **Auffay jusqu'au** 26.*
- 9 Mar: *Bb. Sans doute **samedi**. onze heures. Attendrez-vous, vous verrai-je ? Pense à vous. Ecrire **[?je] [?t'aime]**.*
  The T. F. 19 notice of 3 August opens with the same words and the same switch to cipher, *Sans doute hpbtsx*:
  evidence that the two headings belong to one series, not an identification of either writer.

The correspondence reads as a courtship between a soldier (masculine forms *malheureux, fâché, inquiet, fou*;
*semaine, consigné, permission, inspection, manœuvre*) and a young woman (*Pressée*, 8 Jun; she is *gentille*,
*aimable*, 11 Jun) who are seeking their families' consent (*oncle, mère, parents, démarche, serment*). Which side
wrote which notice is inferred from these forms only. Not a cited source: no person is identified.

Counts (measured, `decryption.txt`, `reading.md`, `docs/_replay.py`; recounted 17 Dec 2026): 93 cipher groups,
492 letters, in 21 notices. 74 groups give French words directly; 15 give them only after a marked emendation of a
printing slip (below); 2 are unread; 2 (9 Mar) have a blotted first letter. Under the read bar (README Conventions) a corrected word is a hole when the key is rebuilt
here (the one-digit slip rule is for surviving period keys only), so the strict count is 74 of 93 words read:
0.796, read in part. With the corrections, 89 of 93. Per notice (the `reading_review` note in `profile.json`): 10 notices have no
hole; 7 more have one or two and are read under the short-text floor; 8 Jun (2 of 4 words), 16 Jun (5 of 8) and 1 Jul (4 of 7) are read
in part; 9 Mar (1 of 3) is read in part too, like 8 Jun: its two holes are most of its cipher. Key replay: every difference between the key output and the reading is marked; 476 of 492 letters are the
key's output unchanged.

## System and key

Each cipher word is a French word with every letter moved 15 places on (plain a = cipher p). Apostrophes are left
out (*taime*, *jusquau*); word division and capitals are kept, except that a few groups run two words together
(*pkdjh* à vous, *Pidx* à toi, *pdcrat* à oncle, *rthdxg* ce soir). `key.tsv` is the key table;
`decrypt.py` writes `decryption.txt` and `validation.tsv`; `replay.py` is the replay adapter.

## How the key was found

1. The notices of 1 Feb to 19 Aug 1895 form one correspondence, with recurring groups (OCR export first).
2. The 11 June notice ends *Tout à vous idjydjgh*: the pattern (letters 2 = 5 and 3 = 6, eight letters) fits
   *toujours*.
3. The closing *yt ipxbt*, which ends many of the notices, then fits *je t'aime* with the same letters.
4. The ten letter pairs from the two cribs are all at distance 15: a Caesar shift, so the key is complete.

No plaintext and no existing key was used (Lasry's ciphertext-only category).

## Checks

- Facsimiles: every notice transcribed from the image. The OCR is often wrong in this column (4 May: OCR *et; plus
  tard ... Aussi, à vous*, print *et ctjuivtjgt. Aussi, plus tard ... Pense à vous*; 19 Aug *yjhijpj* for *yjhfjpj*).
- Statistical validation (`docs/_validate.py`, fr-modern; rerun 17 Dec 2026 with 9 Mar): 492 letters, reading -2.529
  per letter against random keys -7.932 (z 7.3); verdict pass (recorded in `profile.json`).
- Key replay (`docs/_replay.py`): reproduces, every difference marked.
- Sense: the clear words of each notice fit the deciphered ones (*Pas de manoeuv[res], venez, onze et demi*; *Voyez
  par [f]ene[t]re onze et demi*).

## Transcription doubts

- wjvd (1 Feb) - read: v in third place; checked: image, decode, transcription; the letter is damaged in the print; v gives Hugo, paired with wdrwt Hoche (read as street names; not checked).
- ctjuivtjgt (4 May) - read: neuf heure; checked: image, decode, transcription; printed iv where the plain needs w (h): ctjuwtjgt; a compositor's misreading of a handwritten w.
- idydjgh (19 May) - read: to[u]jours; checked: image, decode, transcription; one letter (j) left out; idjydjgh elsewhere.
- Kdepgtci and htcixbtci (23 May) - read: vo[s] parent[s], sentiment[s]; checked: image, decode, transcription; the s of the plurals is missing in all three places; "votre parent" is the other possible reading of Kdepgtci.
- paats (3 Jun) - read: alle[z]; checked: image, decode, transcription; printed s where the plain needs o (z).
- hteitbt (8 Jun) - read: septem[br]e, a conjecture; checked: image, decode, transcription; the group gives septeme; septembre would be hteitbqgt.
- Utnspj (8 Jun) - read: Feyd[e]au, a conjecture; checked: image, decode, transcription; gives feydau; Feydeau (a Paris street) needs one more t; the n is not sharp.
- sxbpcrut (16 Jun) - read: dimanc[h]e; checked: image, decode, transcription; printed u for w, as on 4 May.
- upx (16 Jun) - read: [j]'ai; checked: image, decode, transcription; printed u for y (j); "j'ai 2 jours" fits a soldier's leave.
- atiige (16 Jun) - read: lettr[e]; checked: image, decode, transcription; printed e for t.
- RVH (22 Jun) - read: unread; checked: image, decode, transcription; gives cgs; capitals, perhaps clear initials; no reading found.
- bjg (22 Jun) - read: [s]ur; checked: image, decode, transcription; printed b (m) for h (s); "pas très sûr" fits.
- bpcdtjk (29 Jun) - read: manoeuv[res]; checked: image, decode, transcription; the group stops at manoeuv, an abbreviation or a cut.
- Tgpx (1 Jul) - read: [S]erai, a conjecture; checked: image, decode, transcription; gives erai; Irai (Xgpx) is the other candidate.
- Ddx (1 Jul) - read: unread; checked: image, decode, transcription; gives ooi; before idjy touj(ours).
- Ipxlt (1 Jul) - read: t'ai[m]e; checked: image, decode, transcription; printed l for b.
- qtctugt (3 Aug) - read: [f]ene[t]re, a conjecture; checked: image, decode, transcription; gives benefre; fenêtre would be utctigt (two look-alike letters).
- Yt / ipxbt (9 Mar) - read: [?je] [?t'aime]; checked: image (the issue's crop, PR review of 17 Dec 2026), decode, transcription (two AI readers in #2577: Yt ipxbt and Vi jpxbt); the first letter of each group is blotted; Y and i give je t'aime as on 16 Mar, V and j give gt uaime; not settled, marked ? in transcription.txt.
- hpbtsx (9 Mar) - read: samedi; checked: image, decode, transcription; the stop after it may be a comma.
- B. B. (19 Aug heading) - read: B. B.; checked: image, decode, transcription; the OCR's "88." is the drop-cap B and a B; clear text.

## Prior art

The catalogue vetting (13 Dec 2026) found nothing in DECODE, Cryptiana, Lasry's keys, HistoCrypt or Cryptologia for
9648-9658. Web searches (13-14 Dec 2026) for *Pjuupn*, *epgixg*, *ipxbt*, *htcixbtci*, *rdchxvct* and for ciphered
personal notices in *Le Matin* in 1895 found no reading; the studies found concern *Le Figaro*. Not checked: Didier
Müller's *Petite Correspondance* database (built for *Le Figaro*) and printed studies of French personal columns.
`prior_solution` is "unknown".

## Remaining gaps

- RVH (22 Jun) and Ddx (1 Jul) - blocker: too-short; three-letter groups (cgs, ooi) with no reading; single and double look-alike substitutions against the French lexicon give nothing that fits, and so little text cannot test a candidate.
- Yt and ipxbt (9 Mar) - blocker: illegible; the first letter of each is blotted on the Gallica print, the only witness online.
- 15 groups read only after a correction of the print (four of them conjectures: septembre, Feydeau, Serai, fenêtre) - blocker: needs-physical-access; the Gallica print is the only witness online; the slips are the compositor's, and only another edition of the issue (the BnF record of 19 Aug is a "2ème édition") or the copy handed to the paper could settle them.
Not cipher: the correspondents (B. B., T. F. 19, FF, D., P. R., P. L. 25) are not identified.

## Escalation

- [x] siblings: all twenty-one notices of the series read together; 1894, 1896 and 1897 searched for the recurring groups (none); the OCR search had missed 9 Mar, found by minimumnz's template search of March-April page 4 (#2577)
- [x] clear-pages: the clear words of each notice supplied the context for the emendations
- [n/a] known-keys: none needed
- [x] print: every notice checked against its facsimile; no other edition or copy known
- [n/a] key-rebuild: the key is a single shift and complete
- [x] retry: RVH and Ddx tried with single and double look-alike substitutions against the French lexicon; nothing fits the context
