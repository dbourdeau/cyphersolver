# Imre Thököly to István Szirmay and Zsigmond Jánoky, Dobronyva, 12 October 1682 (HHStA Wien, Ungarische Akten, Verschwörerakten VII, Fasc. 327 Konv. C, fol. 41-42; part of catalogue 1230)

Status: read in part, open avenues (84 of 102 cipher words, 82.4%; key recovered from the ciphertext alone; two code words inferred from the clear letter of the same day). Deciphered by Attila Kormos (aiasz) with Claude Code, issue #3035. The maintainers replayed the key on the transcription but have not seen the images. Written up 22 Dec 2026: https://cyphersolver.com/thokoly1682.html.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Letter of Imre Thököly to his envoys at the imperial court, István Szirmay and Zsigmond Jánoky, dated Dobronyva (Dobrá Niva, Slovakia), 12 October 1682. Signed autograph, Hungarian with a few Latin words in clear. 556 cipher groups in 31 lines: 23 on fol. 41r and 8 on fol. 41v, followed by the date and signature in clear.

- Original: HHStA Wien, Ungarische Akten (Hungarica), Specialia, Verschwörerakten VII, Fasc. 327, Konv. C, fol. 41-42. The calendar of the Hungarian National Archives (mnlscope 3460947) has "X 897 – Fasc. 327 – 3 – Fol. 41-42. 1682-10-12. Thököly Imre – Szirmay István. orig. sifrír, feloldás nélkül" (original, in cipher, without decipherment).
- Images the contributor worked from: MNL OL microfilm of the Vienna Hungarian files, HU-MNL-OL-W 271-MF, roll 55844, on eleveltar.hu: frame 602 (fol. 41r, SHA-256 c71a842080a8cd9465fe0f05809f4c7512f0315ee5561c42d564a92e30860aa4) and frame 603 (fol. 41v, SHA-256 98e7b4a5adc463c114c8fbe751eb342687688c816a5758095308fecec5cf56ff). Frame 599 (fol. 37) is Thököly's clear letter to the same envoys of the same day; frame 600 (fol. 38) is a Latin translation of it made at the time.
- **No image is in this folder and none may be added.** The MNL says that publishing its digital material needs the content provider's permission. eleveltar.hu refused every request from here; the contributor says that it answered only from Hungarian networks (21 Dec 2026).
- Not covered: the Konv. D part of catalogue 1230 ("Chiffres 1664-1668", DECODE R676-R709), which stays open.

## The system and the key

Homophonic substitution with two alphabetical number series over 24 letters (i = j, v = w). Series I: a-i = 10, 20 ... 90, then k-z = 11 to 26 without 20, which is b (so s = 19, t = 21). Series II: a-z = 39 to 62. Three numbers fall in both series: 40 = d or b, 50 = e or m, 60 = f or x (always f here); the sense decides, in 18 groups. Seven signs stand outside the series: 27 = ö or ü, 35 = the conjunction s, 9 = s and 28 = v (once each, probably slips for 19 and 23), 400 = Érsek-, 3000 = the vizier of Buda, and 36, unread. No nulls were found. Full table: `key.tsv`.

## How the key was found (contributor's account)

1. Frequencies: 43 occurs 76 times, 10 42 times, 14 33 times and 39 28 times. In Hungarian e and a lead, so 43 was taken for e, with 10 and 39 both for a.
2. A first key came from short words between the points (az, ha, hogy, meg, nem).
3. Put in order, the letters found formed the two series. A first guess of t = 20 gave "tetegsesere"; with 20 = b and t = 21 it is "betegsesere".
4. The rule gave values to signs the first key did not have (20 b, 41 c, 44 f, 45 g, 48 k), and each made a word (betegsesere, secundalni, felesegunknek, vamig, kuldven).
5. The signs outside the series were set from context. 3000 and 400 rest on the clear letter of the same day (fol. 37): "az Budai Vezér nagy erővel megindult, nyomulván Érsek Újvár felé".

Control reported by the contributor and not rerun here: the two series shifted along the alphabet give 576 keys of the same form. With a character 5-gram model of early 18th-century Hungarian letters this key scores -2.12 per letter and the best other key -4.34. The script is in the Zenodo record. The 17 alphabet tables among the keys of Konv. D were compared by the contributor: none is this key.

Checked at the review (22 Dec 2026): the key rebuilt from the rule decodes all 31 lines to the output given in the issue, with no difference: 556 groups, of which 521 have one value, 18 two values and 17 are special signs (`python decrypt.py --check`).

Statistical test run here (22 Dec 2026, `docs/_validate.py`, pairs from `mk_validation.py`, model hu-modern, order 4): the reading scores -2.709 per letter; the best of 200 random keys of the same structure -5.486 (z 8.1); the best key fitted to shuffled copies of the ciphertext -3.789 (six shuffles, z 11.2). Verdict: pass. The model is of 19th-century Hungarian. No held-out test was made: the whole letter was used to find the key.

No key replay (`docs/_replay.py`) was made: `reading.md` is in modern spelling, so it differs from the key's old spelling (szal/száll, kölömben/különben, visza/vissza) in many words that carry no mark. "As the key gives them" in the word count means the same word in the old spelling; `decrypt.py --check` compares the key with `decryption.txt`.

## Reading

`reading.md` (Hungarian) and `translation.md` (English). 102 words are in cipher. 84 read exactly as the key gives them. 18 carry a mark: 8 rest on inference ({budai vezér}, {vezér}, {vezér}t, {Érsek}újvárh[o]z, [36], {tért meg}) and 10 on a slip of the writer, where a letter is supplied or corrected. Strictly counted this is 84 of 102, 82.4%, under the 95% bar.

The letter: the vizier of Buda will move to Érsekújvár within three days; Thököly sets out for Léva the next day, may hurry back because of his wife's mortal illness, and would then leave his troops to Petrőczi. The envoys are to press for the return of Árva and Likava with the counties and are not to cede the mining towns outright, so as not to make the vizier suspicious.

## Transcription doubts

Checks made by the contributor's AI assistant on enlarged crops, 21 Dec 2026. No person has transcribed the letter independently.

- 9 (41r01, end of word 1, *bizonios*) - read: 9; checked: image, decode; a single digit with no 1 before it; read s, probably a slip for 19
- 36 (41r09, *smy[36]felesegunknek*) - read: 36; checked: image, decode; the 6 is closed and differs from the 5 of the 35 just before; value unknown, left as [36]
- 28 (41r20, *arva*) - read: 28; checked: image, decode; clearly 28; v expected (23), probably a slip
- 46 39 13 10 42 51 10 16 (41r02, *hamadnap*) - read: as written, no group for r; checked: image, decode; the writer left out r (harmadnap)
- 58 25 59 39 18 80 26 (41r03, *uyvarhz*) - read: as written, no group for o; checked: image, decode; Érsekújvárhoz száll, written as one word
- 56 (41r10, eighth group of *betegsesere*) - read: 56 = s; checked: image, decode; g expected (betegségére); the writer's slip
- 12 43 80 57 14 43 (41r12, *lehtne*) - read: as written, no e between h and t; checked: image, decode
- 57 43 57 13 43 50 (41r15, *tet mee*) - read: as written; checked: image, decode; no group for r or g; read {tért meg} from the sense, a probable word
- 23 10 50 90 45 (41r19, *vamig*) - read: as written; checked: image, decode; read va[la]míg; the sense of the clause is uncertain
- 41 21 43 18 (41v02-03, *simplicter*) - read: as written, no i between c and t; checked: image, decode
- 40 15 40 18 52 51 59 39 (41v07, *dobronva*) - read: as written, no y; checked: image, decode; Dobronyva, the place of the clear letter of the same day
- 14 (41r23, *urgealni*) - read: 14 = n; checked: image, decode; the digits look written over, the sense wants n
- ; after 90 (41r14, *ki ; silesiabul*) - read: semicolon, transcribed as a word point; checked: image, decode; the same mark as after 10 in 41r06 (*ma ; kuldven*); the dot after 11 is taken for the start of the flourish under 90, since a point there would split *k-i*; no letter changes

The clear word at the end of 41v07 is read Datum (checked on the image).

## Prior art

None found by the contributor (19-21 Dec 2026): DECODE, this repository, Zenodo, OpenAlex and Crossref, Internet Archive, HistoCrypt 2018-2024, MTMT, MAMUL, Arcanum, Cryptiana and web searches; and in the literature Angyal 1888 (uses only the clear letter of the same day), Deák 1882, Thaly 1868-1873, Varga 2005 and 2007, Láng 2011-2018, Lehofer 2018, Kardos 2012, Kármán 2019. The review found nothing on Thököly in Tomokiyo's list or Lasry's GL.htm. At the write-up (22 Dec 2026) the HCPortal AI decipherment register (2,184 records) had no Thököly, Szirmay or Kormos entry, and four web searches found neither a decipherment of this letter nor the text of Vámos and Vadai 2013. A news report on Vámos's and Vadai's work (eduline.hu) speaks of about thirty deciphered documents, mostly diplomatic letters of the 16th and 17th centuries, without naming Thököly.

Not seen by anyone here: Hanna Vámos and István Vadai, "Kuruc titkosírások megfejtése", in *Kuruc(kodó) irodalom* (Nyíregyháza 2013), pp. 216-228, whose authors said that they had read Thököly letters, and Gábor Szirmay, *Gróf Szirmay István* (Budapest 2018). So no claim is made that this is the first decipherment.

## Remaining gaps

- 36 (41r09, before feleségünknek), perhaps an article or a null - blocker: too-short; it occurs once.
- {tért meg} (41r15, written "tet mee") - blocker: illegible; garbled by the writer, read from the sense.
- va[la]míg obtineál[j]a a földet (41r18-19): the subject and the exact sense of the clause are uncertain - blocker: workable (a reader of 17th-century Hungarian).
- 3000 and 400: inferred from the clear letter of the same day - blocker: no-key-material; no key sheet is known.
- Vámos and Vadai 2013 and Szirmay 2018, not seen - blocker: workable (a library copy).
- The transcription has not been compared with the images by the maintainers - blocker: workable (from a Hungarian network, or with copies from the HHStA).

## Escalation

- [x] siblings: the clear letter of the same day (fol. 37) gives the sense of the two code words. Not tried: catalogue 2480 (MNL OL G 15, Caps. A1, Fasc. 20, fol. 40-41 and 42-43), a Thököly letter and an anonymous one, both wholly in undeciphered signs, not online.
- [x] clear-pages: fol. 37 and 38 are the clear letter and its Latin translation; they are another text, not a copy of this one.
- [x] known-keys: the 17 alphabet tables among the keys of Konv. D, compared by the contributor; none fits.
- [x] print: see Prior art. Two works not seen.
- [n/a] key-rebuild: every letter value follows from the two-series rule.
- [x] retry: the doubtful groups were looked at again by the contributor's assistant (Transcription doubts).

## Credit and licence

Attila Kormos (aiasz), https://aiasz.hu/thokoly-1682/. Attila Kormos chose the letter, directed the work and approved the result; Claude Code (Claude Opus 5.5) transcribed, recovered the key, decrypted and translated. Texts CC BY 4.0 (Zenodo 10.5281/zenodo.25509118); the contributor's scripts, not copied here, are MIT. `decrypt.py` was written here from the key rule.

Files: `transcription.txt`, `key.tsv`, `decrypt.py`, `decryption.txt`, `reading.md`, `translation.md`, `mk_validation.py`, `validation.tsv`, `profile.json`.
