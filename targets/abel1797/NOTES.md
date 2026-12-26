# abel1797: Christoph Konrad Abel (Wuerttemberg minister in Paris) to Duke Frederick II, 1797-1799: nomenclator rebuilt and validated

Status: in progress (17 Nov 2026 update by the contributor: read in part, 18 of 24 words of the unglossed passages sure = 75.0 % by the strict rule, 23/24 with the probables; six codes found with glosses of the time in Bü 700-701, glossed_codes.tsv; one code, ut, still open. Integration check of 14 Nov 2026: 14/24 = 58.3 %, the first reading's figure before the 17 Nov glosses; the current strict figure is 18/24 = 75.0 % (reconciled 20 Dec 2026, below). Catalogue lead 2037 points to this folder.)

Contributor's status: read in part (contributed by Brice Dudout, Europe chiffree, with Claude Opus 5.5 agents; 28 Oct 2026). Not in catalogue.json (only Wolzogen 1792-93 for Wuerttemberg: nos 525, 578, 579), not in leads.json, no target, no DECODE record.
Every enciphered passage seen has a contemporary decipherment in the file, so the content is EXISTING. What is new: the key K3 as a validated table, 24 words read from passages with no clear text, and one correction of a later gloss.

## Documents
Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte) Buendel 696 (Paris, Oct-Dec 1797, 50 images; Talleyrand, Rastatt, Campo Formio, indemnities, secularisations), 699 (1798, 149 images), 701 (1799, 173), 702 (Jan-Jun 1799, 39), 706 (Normann 1801, 16). Landesarchiv Baden-Wuerttemberg online viewer, images under Public Domain Mark 1.0 (plink http://www.landesarchiv-bw.de/plink/?f=1-515046 and ?f=1-515052); no image is reproduced here.

## System and key
Mixed nomenclator: (a) groups 1-99 = letters with homophones (a 3/9, n 70/67, f 1/7, d 10/11, i 31/30, e 15/sigma); (b) two-letter lower-case codes = words (cc die, cb der, hh ich, gw dem Herzog, cl Directorium, dt Frieden, hs Indemnisationen, hf Kayser, dr Frankreich ...), with flexion exponents; (c) groups >= 100 = nulls; (d) "90" alone = und. Doubled letters are often written once (not always: 54 54 = ll in the held-out piece); the score collapses doubles on both sides. In the held-out transcription the sign σ (e) was written 8, and 8d stands for 0d (82 = 02 = t, 81 = 01 = s): the normalisation 8 -> σ, 8d -> 0d is fixed in frozen/PROTOCOLE-v3.md. Open in K3: 00 is r by a tie broken mechanically (i in 1798-99 is likely), 5 = c and 6 alone = als are not in the frozen table. Same table in 1797 and 1799 with extra homophones in 1799 (4 = b, 21 = u, 23 = m, 26 = h, 33 = y, 72 = o, 01/03 = s). A second system (groups 60-89 only, strongly homophonic) appears in 1798 (Bue 699 Bild 20, 22, 53); Normann's reports of 1801 (Bue 706) use another table. The original keys (A 11 Bue 66, L 6 Bue 1392, A 74 i Bue 24) are not online.

## Validation
K3 validated on a held-out piece (Bue 702 Bild 17): 0.963 characters / 0.792 words against 0.306 / 0.167 for 200 permuted keys. The 1797-only key (0.621 words) and K2 (0.367) were not validated: stated in validation.txt.

## Reading
Passages without clear text (Bue 699 Bild 75, 86, 90): 24 words. First reading (28 Oct): 14 sure, 6 probable, 4 unresolved (58 % strict). Update (17 Nov, reviewed 29 Nov): 18 secure words, five probable ({Nach}, {Geist}, {wollte}, {sicherer}, {hier}) and one unresolved (‹ut›). The single Bild 157 gloss behind ld and 33 has 01 where Spanien requires e. K3 has 01 = s and σ = e. The contributor’s grouping remains on file pending an independent image check. The main-clause gloss for vf = wollte does not settle its role in the subordinate clause of Bild 75. The reading gives these three words as probable. A later pencil gloss "Georgi" on Bue 696 Bild 50 is wrong: the key reads "albert" and the next clear paragraph is about Albert.

## Prior art
Web search (Abel / Konradin Abel, Paris 1797, Chiffre; Cryptiana): no edition or study of the cipher. Obser, Politische Correspondenz Karl Friedrichs von Baden, vol. 3: Abel cited in passing only. Hoelzle, Wuerttemberg im Zeitalter Napoleons (1937): not seen. Nothing in this repository (checked 12 Nov 2026).

## Remaining gaps

- Code ut in Bü 699 Bild 75 (1 word) - blocker: not-attempted; not found glossed in Bü 700 (42 images) or Bü 701 Bild 35-173 (17 Nov 2026); Bü 701 Bild 1-34 only partly examined at reading size; 20 Dec 2026, two attempts blocked: first the cloud allowlist, then www2.landesarchiv-bw.de itself down (connect timeout from curl and Chrome, refused from WebFetch). Next place to look besides Bü 701 Bild 1-34: A 16 a Bü 703 (Cabinet letters to Abel, 1797-1799, plink ?f=1-515053), not opened
- hb ("hier") probable by sense and its place in the code list; ending of oi ("sicher-") not marked in Bild 75 - blocker: not-attempted
- No unglossed passage of 300 signs or more found in Bü 696-702 (every enciphered passage opened carries its decipherment of the time): K3 cannot be re-tested on new unglossed text - blocker: no-key-material
- Bü 706 (Normann, another table): read on 24 Dec 2026 with the table of A 16 a Bü 402, see `targets/normann1801`; that table is not Abel's (0 of 8 known codes agree) and gives nothing for ut or hb. The 1798 second system (Bü 699 Bild 20, 22, 53; Bü 700 Bild 3, 10) has its clear everywhere, see "The second system of 1798" below; its key is recovered in part for one letter only - blocker: no-key-material
- The keys: A 74 i Bü 24, A 17 Bü 77,4 (Auflösung von Chiffren 1737-1806), E 70 a Bü 469 (Chiffre 1801-1811, for Bü 706) found in the finding aids, not opened - blocker: not-attempted (LABW viewer down 20 Dec 2026)
- Hoelzle 1937 - blocker: not-attempted; not seen

## Escalation

- [x] siblings: Bü 696, 699, 702 sorted piece by piece (contributor); Bü 700 all and Bü 701 Bild 35-173 searched on 17 Nov 2026 (all glossed); Bü 706 not
- [x] clear-pages: every glossed passage seen used to build K1-K3
- [ ] known-keys: the chancery's own keys not seen. 20 Dec 2026, second pass, Archivportal-D copy of the LABW finding aids (the OLF itself was down): A 74 i Bü 24 is the cross-reference the finding aid gives for Bü 696, 702 and 703 (no unit record online); A 17 Bü 77,4 "Auflösung von Chiffren" 1737-1806 (2 manuscripts and some sheets, plink ?f=1-2953910) and E 70 a Bü 469 "Chiffre der Gesandtschaft, ihre Ablösung und Verbesserung" 1801-1811 (Normann's period, plink ?f=1-705345) found; A 11 Bü 66 not found; L 6 Bü 1392 is "Salz- und Weinhandel mit Bayern und der Kurpfalz", so its citation as a key file is doubtful. Whether any is imaged could not be checked
- [ ] print: Obser only; Hoelzle 1937 not seen
- [x] key-rebuild: K3 rebuilt from the glosses and tested on a held-out glossed piece
- [x] retry: the four codes and six probable words searched in Bü 700-701 (17 Nov 2026): candidate meanings found in period glosses, with the doubtful applications marked in the reading

## Integration check (14 Nov 2026)

Verified for the maintainer before merging PR #563 (Brice Dudout). The PR carries no scripts; the checks below were made with a decoder written for the check from key.tsv.

- **Held-out test reproduced.** Decoding the held-out set (Bü 702 Bild 17 and the end of Bild 16, 24 words) with key.tsv, the normalisation 8 = σ = e and 8d = 0d, doubles collapsed: 19 of 24 words exact (0.792) and about 0.963 of characters, as stated. The word figure of the 200 shuffled keys (0.167) is the four "und" (90 alone), which score whatever the key; without them the key gets 15 of 20 (0.75), exactly the bar. The SHA-256 of key_K3.json is the one frozen (ec57a044...); the protocol files hash as listed. The order of events (key frozen at 20:48, Bild 17 transcribed after) rests on self-recorded times: by the contributor's record.
- **Earlier keys failed, as reported.** The 1797 key (words 0.621) and K2 (words 0.367) failed the declared word bar; both are recorded as failed tests in profile.json.
- **Images.** The Landesarchiv viewer serves full images with curl (`https://www2.landesarchiv-bw.de/ofs21/bild_zoom/bild.php?...&originalBilddatei=/data/bildcms/internetbilder/archiv_1/olf/bestand_0000008115/titlaufn_0000NNNNNN/01_0000NNNNNN_BBBB_1-NNNNNN-B.jpg`; Bü 696 = 515046, Bü 699 = 515049, Bü 702 = 515052). Bü 702 Bild 17: about 55 groups of the held-out words compared (helvetische, ihrem, ganzen, oestreich, angegriffen, sollte): agree, except that "angegriffen" has one 20 after 67 on the image (a first sign, 9 or 3, then 67 20 15 20 ...) (the transcription's "9 67 20 20 15 20" has an extra 20; the score is unchanged because doubles collapse). The marginal gloss is the held-out clear text, as stated. Bü 699 Bild 75: both passages (13 and 33 tokens) agree with the transcription at the size viewed. The header of Bild 75 reads "Paris d. 1[2 or 5]. julii 1798": NOTES' 12 Jul not settled.
- **Reading.** Decoding the three unglossed passages with key.tsv gives "[ld] dem was ich [sw] [oi] [ut] weiss" / "dass [ka] [sw] [hb] den geiyt der revolution in [ps] [vf] gehalten" / "taleirand" / "nach baras antrag", as reading.md says. Strict count 14/24 = 58.3% reproduced (the contributor's own strict figure); with the probable words 20/24 = 83.3% (contributor's). Read in part.
- **Prior art and duplicates.** The PR says the correspondence is not in leads.json: it is lead 2037 (Landesarchiv BW sweep, A 16 a Bü 696, 699, 701, 706), closed "read" on 3 Nov 2026 because every passage opened there had its decipherment written over it. The unglossed passages found here go beyond that vetting; the lead's status now points to this folder (the lead stays closed: its verdict is the glossed bulk; the unglossed passages are worked here).
- **Outcome method.** "Key recovered based on adjacent plaintext" kept (K3 rebuilt from the glosses in the same file).
- **Checkers.** `_check_profile.py abel1797`: valid. `_check_catalogue.py`: valid.

## 14 Nov 2026: full-texts pass, bu702 and bu696 listed

- **bu702.** Its material was in the folder but not listed: the 30 words of Bild 16 that trained K3
  (`frozen/train_k3_b702_16_v2.tsv`) and the 24 held-out words (`transcription.txt`), each a ciphered word with its
  gloss of the time. `decode_k3.py` decodes them with `key.tsv` (8 = σ, 8d = 0d as in PROTOCOLE-v3; doubles not
  collapsed in the output) and writes `bu702_decryption.txt` (tokens, decode, gloss) and `bu702_gloss.txt`. 38 of 54
  words agree with the gloss letter for letter once doubles are collapsed, with no other normalisation; this is a
  stricter comparison than the protocol's score and over both sets, so it is not the 0.792 of the held-out test.
  Listed as `not prose`: a list of ciphered words, the reports themselves are in clear and not transcribed. Bild 19
  (named in documents[]) is not in the folder.
- **bu696.** Nothing of its text is in the folder: the contributor's transcription files are present only as hashes
  (`frozen/GEL-CLE.sha256`). Listed with `transcription_missing`; `bu696_held.md` says what the folder records.
  Blocker: the contributor's files, or the images (the request rebuilt from the abbreviated address above returned
  "Es konnte keine Verbindung zum Datenbankserver hergestellt werden" today).

The follow-up key `key_K4.tsv` (SHA-256 `c39ef35b6c04ff6f87524e529a182b1b0d77683d9a0b1e30ec786ee6b2e35e65`) files the additions and disputed applications. The held-out result still uses the original K3 bytes.

## 20 Dec 2026: integration and escalation pass (this project)

Not the contributor's work; his files are unchanged.

- **The two strict figures.** 14/24 = 58.3 % (integration check of 14 Nov) counts the first reading of 28 Oct. The
  glosses the contributor found in Bü 700-701 on 17 Nov made sw (twice), ka and ps sure, giving 18/24 = 75.0 %. The
  right current figure is 18/24 = 75.0 % (fraction_read 0.75); the 58.3 % is superseded, not wrong.
- **Image work blocked.** The four planned steps (Bü 701 Bild 1-34 at reading size; ut and hb glosses in Bü 696-702;
  Bü 706; whether A 11 Bü 66, L 6 Bü 1392, A 74 i Bü 24 are digitised) all need www2.landesarchiv-bw.de (viewer, finding
  aids) or www.landesarchiv-bw.de (plink). Both were refused by this cloud session's network allowlist (proxy
  connect_rejected, not a bot check). No image was seen, so nothing moved. Next session: allow those hosts, or use a browser.
- **Web search for the keys.** DDB and Archivportal-D search (Gesandtschaft Paris 1797, A 11): no digitised key found. The A 11
  hit returned is "Kabinett: Landschaft". This is not conclusive without the Landesarchiv's own finding aids.
- **ut, tried by the code order.** The code list runs roughly alphabetically (uh werden, ux Württemberg, vf wollte), so ut
  falls in we-/wi-/wu-. The idiomatic fillers for "von sicherer ... weiss" (Hand, Quelle, Seite) do not fit that place, and
  no we-/wi- word is forced. ut stays unresolved and nothing is added to the count.
- Status unchanged: in progress, read in part, 18/24 strict.

## 20 Dec 2026: second pass, image steps rerun (this project)

Not the contributor's work; his files and credits are unchanged.

- **Image host down.** The allowlist block is gone, but www2.landesarchiv-bw.de (viewer, image server `bild_zoom/bild.php`,
  online finding aids) did not answer: TCP connect timed out from this machine (curl, ports 80 and 443, several tries) and in
  the user's Chrome (ERR_CONNECTION_TIMED_OUT), and WebFetch's network got ECONNREFUSED. www.landesarchiv-bw.de answered
  (its plink redirects to www2). The Wayback Machine has no copy of the images. Steps 1-3 (Bü 701 Bild 1-34, the ut and hb
  glosses, Bü 706) could not be done; no image was seen and nothing in the reading moved.
- **Step 4 done through Archivportal-D** (it carries the LABW finding aids; its Anubis page clears by waiting, no CAPTCHA).
  Results in `## Escalation` (known-keys) and `## Remaining gaps`. New sibling: A 16 a Bü 703, "Schreiben des Kabinetts an
  den württ. Gesandten Christoph Konrad Abel in Paris", Nov 1797 - Jul 1799, contents include "Anweisung an Abel, geheime
  Meldungen zu chiffrieren"; the Cabinet's replies may carry the same nomenclator and so ut or hb. Bü 702's record says "Einige
  Berichte sind chiffriert". The DDB item records carry only a placeholder image; the images are served by LABW alone.
- **Count unchanged:** 18/24 sure (0.75); 6 holes ({Nach}, {Geist}, {wollte}, {sicherer}, {hier}, ‹ut›). Short-text floor
  (at most 2 holes) not met; open-avenues tier (80 %) not met. Status stays in progress.

## Transcription doubts

Not re-checked on 20 Dec 2026 (image host down); listed for the next image session, to be settled enlarged, no overlay:
- Bü 701 Bild 157: the group recorded 01 in "nach Spanien" (Spanien needs e = σ); affects ld = nach and 33 = s.
- Bü 699 Bild 75: date "1[2 or 5]. julii 1798"; oi has no flexion mark there (ending of sicher- not given); ut not seen glossed.
- Bü 702 Bild 17: "angegriffen" has one 20 after 67 on the image, two in the transcription (score unchanged, doubles collapse).

## Maintainer decisions, 20 Dec 2026

- The strict count stays 18/24: hb, oi's ending, ld, 33 = s and vf's role are not settled on an image, so they stay holes
  (conservative reading, doubtful-signs rule not applicable without the images).
- L 6 Bü 1392 is kept in the key list only as the contributor's citation, marked doubtful: the finding aid's title for it
  is a salt and wine trade file. Not corrected in his files.
- The image host being down is recorded as `not-attempted`, not as a blocker from outside the text: the steps are workable
  once www2.landesarchiv-bw.de answers.
- No page; target stays `Status: in progress`.

## The second system of 1798 (25 Dec 2026, contributor)

Folder `second_system`. **Nothing here is unread.** All five passages in groups 60-89 carry their decipherment of the time: Bü 700 Bild 3 and 10 and Bü 699 Bild 20 and 22 above the groups, Bü 699 Bild 53 on the slip of Bild 55 ("Sieyes misbilligt sehr das Verfahren gegen die Schweiz. Lezterer zahlt noch immer auf Treilhard"). The earlier entry in "Remaining gaps" could be taken to mean the opposite.

- **Pairs copied**: 210 groups, 191 with a letter of the gloss (`frozen/abel_syst2.tsv`), from Bü 700 Bild 3 and 10 and Bü 699 Bild 22, one copy by one AI agent with the gloss in sight.
- **Not a fixed table.** The same letter takes many groups. In Bü 700 Bild 10 (126 groups) the values repeat every 18 groups, counted through all the ciphered passages of the letter: of 28 pairs of equal letters at the same place in the cycle, 28 have the same group, and no group stands there for two letters. Best of 200 shuffles of the gloss: 28.6 %. So the letter was written with 18 alphabets in turn, each using the numbers 60 to 89. `table_may1798.tsv` gives the values seen, column by column.
- **That figure is not a blind test**: the rule was found on this same letter. The first announced test, for periods 2 to 30 with the count started again at each passage or word, did not meet its rule (best period 6, share 0.358, 0.80 required). The addendum with 18 columns was hashed before being tried on the two other letters: Bü 700 Bild 3 **fails** (4 pairs of 7, 0.85 required), Bü 699 Bild 22 is too short (1 pair).
- Seen after that failure: the first two passages of Bild 3 agree with each other (4 of 4), and the misses all involve the third, which may start again at the first column. This was not tested apart.
- Seen before any test, on small images: *der* is 66 76 84 twice in Bü 699 Bild 20, and *Sieyes* in Bild 53 begins 77 83 82 66 74 61. Every one of these letters that has a value in the first columns of `table_may1798.tsv` agrees with it. The letters of April 1798 (Bü 700 Bild 3, Bü 699 Bild 22) do not follow that table.
- To test the rule properly: Bü 699 Bild 20 and 53 copied from large images by someone who has not seen the clear.

The frozen files are in French. `GEL.sha256` also lists the two files of `targets/normann1801/bu405`, under their working names.
