# How Penn LJS 51 is dated and described (check of 29 Nov 2026)

Question: if the manuscript itself were dated after 762 AH (Dec 1360/Jan 1361), it could not be Ibn al-Durayhim's own
working copy. Text and metadata only; no manuscript image was looked at. Nothing sent, no existing file edited.

## 1. Stated date and its basis

| Source | What it says | Basis given |
|---|---|---|
| OPenn TEI, https://openn.library.upenn.edu/Data/0001/ljs51/data/ljs51_TEI.xml (also html page https://openn.library.upenn.edu/Data/0001/html/ljs51.html; identical to the local copy `C:\Users\dbour\cypher\output\ljs51\TEI.xml`) | `origin`: "Possibly written in Syria, in the 15th century."; `origDate`: "14--"; `origPlace`: "Syria?" | None stated. No watermark, hand, colophon, scribe or foliation statement in the msDesc. Notes: "Ms. codex." and "Title supplied by cataloger." Subject heading "Manuscripts, Arabic--15th century". |
| Penn Libraries catalogue (Franklin; bibid 9958166863503681) | Same record. The Franklin URL redirects to find.library.upenn.edu, which was not read; the OPenn record is the same cataloguing. | Not seen separately. |
| Schoenberg Database SDBM_MS_15170 (https://sdbm.library.upenn.edu/manuscripts/15170) | Not reachable today (connection refused). From `targets/ljs51corpus/prior_art_2.md` l.120-122: Christie's 1996 (entry 55241) "Syria, c. 1450", 106 ff.; *Transformation of Knowledge* 2006 (entry 196171) no. 51, "xv cent", Syria; OPenn 2018 (entry 252191). | Not seen again here; none names an author (prior_art_2.md l.122). |
| Schoenberg Center catalogue text as reprinted at https://muslimheritage.com/islamic-manuscripts-in-the-schoenberg-collection-at-pennsylvania-university/ (read through a summarising fetch tool, so wording is second hand) | "Syria?, XVth century". States there is no colophon and that neither author nor copyist is named. Notes a passage in the text from "the 730s" H (1330s CE) and says that date is consonant with the script and format. Black naskh; Arabic letter equivalents written above in red "possibly at a later date"; 13 lines; catchwords lower left of each verso; half-leather binding over stamped varnished wood, paper endsets; lacks beginning and end. | The 15th c. date is a catalogue estimate with no stated evidence. The 730s remark is about the text, not the copy. I did not see the page itself, so the quoted wording is unverified. |
| Christie's 1996 and Sam Fogg 1996 catalogues | Not found online (prior_art_2.md l.125-126, 183). | Not seen. |

Summary: the date is a catalogue-style palaeographic/codicological guess ("14--", "15th c.", "c. 1450"), with no colophon
and no dated evidence. Penn says "possibly", and puts a question mark on Syria. Nothing in the records says how the 15th century
was reached (no watermark study, no hand comparison). Paper is "mixed" in the TEI `supportDesc material`, with "paper" as
the support; no watermark is recorded.

## 2. Scribe and hand

- No scribe or copyist is named anywhere in the Penn/OPenn/Schoenberg records (TEI: none; Muslim Heritage text: none;
  NOTES.md l.177: "Penn/Christie's/Schoenberg descriptions name no compiler").
- No colophon (Muslim Heritage). The book lacks its beginning and end (TEI summary), so a colophon and title page would be
  among the lost parts.
- Hand: described only as naskh, 13 long lines. The cataloguers do not say whether it is a professional or an author's hand,
  and do not say whether there is more than one hand. Repo notes record a second hand at 46r (العاشر "the tenth" at the top outer
  corner, "in another hand", `identity_readings.md` l.281-283), red letters of the glosses (possibly later, per
  Muslim Heritage), and two ciphers on 12v "each in a different pen" (identity_readings.md l.274-275). Whether the main
  hand is autograph-like cannot be decided from text or metadata. I did not look at the images.

## 3. Internal dates

Searched `translation_*.md`, `texts/arabic_*.md`, `identity_*.md`, NOTES.md for years, month names, 7xx/13xx and
`سنة`. Only one explicit year formula was found.

| Item | Where | What | Value |
|---|---|---|---|
| Earliest | f. 86r l.7-8 (`translation_0174_0197.md` l.667-681) | «في سنة بضع وثلثين وسبع[مية]»: a pupil of Shaykh Taj al-Din Ibn 'Ata recited something "at the port of Alexandria in the year thirty-odd and seven hundred" | AH 731-739, AD 1330-1339. It dates a recitation, not the writing. The repo notes: "it shows that the compiler wrote this part after the 730s" (l.680-681). The hundreds are abbreviated on the page (record). |
| Latest, by reference | f. 62r l.6 (identity_readings.md l.347; identity_ibn_durayhim.md l.125-132) | «بعد وفاة اخيه الامير صلاح الدين تغمده الله برحمته»: a cipher of the patron written after the death of his brother the emir Salah al-Din. Safadi (*A'yan* 5:490-491, as read in identity_ibn_durayhim.md) puts that brother's death in Safar 760 and gives him as brother of 'Ala' al-Din Ibn Fadl Allah | terminus post quem for 62r: Safar 760 (Jan/Feb 1359). It gives no upper limit. The link of al-'Ala'i to Ibn Fadl Allah is an identification, not stated in the book. |
| Other relative dating | f. 101r-v (translation_0198_0217.md l.708, 724) | Zayn al-Din al-Safadi is "al-marhum" (the late) when the compiler wrote; his son Shihab al-Din is alive. Taqi al-Din Muhammad b. Ja'far al-Husayni is "rahimahu Allah" at 85v and 40v. | Not dated. The "late Zayn al-Din al-Safadi" is not identified in the repo (identity_ibn_durayhim.md l.175-177: not checked). |
| Other anchors in the dossier | identity_ibn_durayhim.md l.155-159; NOTES.md l.64-107 | Qasida to vizier Muwaffaq al-Din (69v-70r), d. 22 Rabi' II 755; al-Mutarjim seen last in Damascus 745 by Safadi | Anchors only via third-party biographies, not internal year formulae. |

There is no internal date later than the Safar 760 anchor, and no date after 762 AH in anything the repo records. No date
is given for the copying. I found no hijri year other than the 730s formula. 62r is not a written year; it is a relative reference.

## 4. What window the evidence allows

- Text (compilation): c. 1330s at the earliest for the oldest material mentioned (86r), and 62r after Safar 760 (1359) for
  at least one piece. Whether the book was assembled in one run or in layers is not settled by the metadata; the repo
  describes displaced quires and several break points (identity_readings.md l.304-339), which fits a volume that has been
  rebound and has lost leaves, but says nothing about its order of writing.
- Manuscript (the copy): Penn's "14--"/15th c. is the only dating of the copy, and it is an unargued estimate. If the 15th
  century is right, the volume is a copy made 40+ years after 762 AH and cannot be Ibn al-Durayhim's own working copy. If the
  copy dates from the 14th century (the "14--" Penn also gives; Muslim Heritage says the 730s fit the script and
  format), a copy made in his lifetime or soon after is possible. The records do not exclude either. They do not offer
  any test between the two.
- Consistency with a compiler who died in Safar 762: yes for the text. The latest anchor (after Safar 760) falls before 762,
  and no internal date or event after Safar 762 is recorded. This leaves a window of about two years (Safar 760 to Safar 762) for
  the 62r piece and anything after it in the book, consistent with identity_ibn_durayhim.md l.131-132 (he was in Egypt from
  late 759/760 for two years or more). It also leaves the pieces without internal anchor undated.
  The converse does not follow: absence of any date after 762 is weak evidence, as the book lacks its end.

## 5. Author's draft or copy?

Evidence read in the repo, with its limits:

- For a copy (or a fair copy): catchwords on every verso (TEI collation), a regular 13-line layout, naskh with a uniform
  look in the descriptions, the red letter glosses (possibly added later), and the second-hand quire signature at 46r. A
  displaced quire is a binding fault and says nothing about authorship. NOTES.md calls the volume the compiler's
  casebook, and the cataloguers' title is "supplied by cataloger".
- Scribal-error evidence: `errata.md` rows 33 (25r.4), 96 (74r.3) and 118 (102v.11) are labelled "the copyist's" slip, but the
  file's own verdict key (l.11) is "compiler's or copyist's own variant or slip", so the label is a guess, not a finding. The
  same text, the f. 21r riddle, appears once in clear and once enciphered on 20r/48r, and the cipher readings differ from the
  clear riddle in five places (NOTES.md l.132-134; `solve_48r/REPORT.md`, not opened). A copyist or an author who
  re-enciphered it would both produce such differences, so this is not decisive.
- For the author's own voice: the narrative is first person throughout ("I solved it", "my book", "I have written works
  on it", `identity_readings.md` l.122-125). The reported speech "he said that it was by the vizier Ibn Zuhr" (101v l.7-8) is
  a correspondent's remark reported by the compiler, not a separate redactor. I found no "he said"/"qala" redactor framing
  of the compiler himself, no third-person compiler, no "the author said" formula in the repo's translations (grep for
  redactor wording returned nothing; the translations were not read in full). A copyist of an author's casebook would keep
  the first person, so this only shows the voice is the compiler's, not that the hand is.
- Inference, not a finding in any source: some 150-200 invented alphabets are copied with very high internal
  consistency (by-eye keys fit 96-99% of signs, NOTES.md l.116-117, 132-133, 188). A copyist who did not understand the signs would be expected to make
  more sign-level slips than that; so the copy is either careful or the author's own. This does not decide between them.
- Corrections/additions: the records note marginal insertions (e.g. لك in the right margin of 44v l.4, an inserted
  ر in the outer margin on 87v, `واهي السبب` inserted at 23v). These are ordinary scribal corrections. Whether they are in
  a second hand was not recorded. No struck-out text or erasure was noted anywhere I looked. None of this tells a draft from a
  copy.

Conclusion on this question: the text-and-metadata record cannot show an autograph. Penn's metadata does not call it one,
and no source says who wrote it down.

## 6. Not seen

SDBM records (server refused connections today), the Franklin catalogue page, Christie's and Fogg 1996 catalogues,
*Transformation of Knowledge* (2006) p. 43, the Schoenberg Center catalogue page itself (only the reprint at Muslim Heritage, via
a summariser), any palaeographic or watermark report, `solve_48r/REPORT.md`, and the manuscript images. The Voynich forum thread
https://www.voynich.ninja/thread-4685.html adds nothing (it repeats the Penn summary; replies were behind a login).

## Bearing on the identification

The dating evidence does not contradict the identification, and does not support an autograph claim either. The only stated
date of the manuscript is Penn's "14--" / "possibly 15th century, Syria?", an unargued cataloguer's estimate with no colophon, no named
scribe and no recorded watermark. The text's own datable anchors run from the 730s AH (86r, a recitation) to after Safar
760 (62r), and nothing in the repo is later than that, so a compiler who died in Safar 762 fits the text, with about two
years of room for the latest piece. But if the 15th-century estimate is correct, the volume is a later copy, and the
identification can only be of the compiler of the text, not the owner of this copy; the book also lacks its beginning and
end, which is where an author's name and a copy date would normally stand. The identification therefore rests on the content
(102v, 50r, 80v and the rest, in identity_ibn_durayhim.md), not on the manuscript's date, and the write-up should say
"compiler of the text" and "copy dated by Penn to the 15th century (unargued)", not "his own working copy". Datable
evidence on the copy itself (watermarks, a palaeographer's comparison, the SDBM and Christie's 1996 descriptions) is what
would settle it.
