# LJS 456, pp. 197–203 — the enciphered chapter of the *Sirr al-asrār*

Status: read

University of Pennsylvania, Kislak Center, LJS 456: *Kitāb al-Siyāsah fī tadbīr al-riyāsah*, the Arabic
pseudo-Aristotelian *Sirr al-asrār* ("Secret of Secrets"), presented as a letter from Aristotle to Alexander.
Copy completed A.H. 797 (1394), neat Maghribī script, perhaps Andalusia. Seven pages of the codex — modern
pagination 197–203, OPenn images `0346_0033`–`0346_0039` — are written not in Arabic script but in 29 invented
sign shapes. They are read here.

Work date: 22 December 2026. Images: OPenn, public domain,
`https://openn.library.upenn.edu/Data/0001/ljs456/data/{web,master}/0346_00NN{_web.jpg,.tif}`.

## The cipher

A simple monoalphabetic substitution. One invented shape per Arabic letter, 29 shapes in all: the 28 letters
plus a single sign (a cross with serifs on all four arms) for the lām-alif ligature. No homophones, no nulls, no
code groups. The direction of writing is Arabic's, right to left. Words are separated by a three-dot mark.

The headings are enciphered too, and are written in the display colours the rest of the manuscript uses for
headings: red on p. 197 (`علم العلوم`), red on p. 198 and p. 201 and p. 203, blue on p. 198 and for the
four-line heading on p. 199. A circle-with-a-dot closes the last line of p. 203; it is not one of the 29 letter
signs and is read here as a terminal mark, the ordinary end-of-text rosette of an Arabic manuscript.

The sign list, with a prose description of each shape, is in `key.json`. `transcription.txt` is the sign-level
transcription in ASCII sign codes; `lines.txt` is the same text as Arabic letters, one line per manuscript line.

Measured over the seven pages (`decode.py`): **2,029 signs, 29 distinct, 498 word pieces**; 72 signs damaged but
legible, 15 signs lost. 2,074 Arabic characters in `lines.txt` (the extra are the supplied letters).

## What the pages say

The enciphered text is not a secret of the scribe's own. It is a stretch of the *Sirr al-asrār* itself — the
chapter on the making of silver and gold, three talismans, and the poison *bīsh*. Apart from two of the talismans it is
in print in Latin (from Achillini's edition of 1500) and in Hebrew; no Arabic edition was checked for it. The encipherment marks the status of the
content (alchemy, talismans, poison) rather than concealing it.

Against Gaster's chapter numbers the pages run:

| Pages | Content | Parallel |
|---|---|---|
| 197.H–198.3 | heading `علم العلوم`; silver and gold; arsenic in vinegar, the mercury–silver amalgam | Gaster §125, first half |
| 198.R–198.13 | heading `عمل طلسم الملك`; the gold ring, red ruby, woman riding a lion, six men | Gaster §126 |
| 198.B–199.9 | heading `الطلسم الثاني`; burnt mouse, the buried figure, eight angel names | not in Gaster or Steele |
| 199.B–201.5 | heading `الطلسم الرابع`; the figure, Venus, the angels of terror | not in Gaster or Steele |
| 201.R–202.11 | heading `البيش`; the poison, and the closing exhortation on statecraft | Gaster §127 |
| 202.12–203.3 | the jar (*kūz*; the editions have a crucible), the projection on Mars and Moon | Gaster §125, second half |
| 203.R–203.11 | heading `صباغ القمر شمسا`; burnt copper; "the true alchemy is ploughing and sowing" | Gaster §125 end, §128 |
| 203.12–203.14 | the closing formula | — |

Two things follow from that table.

**The order is disturbed, and the manuscript says so.** The chapter on silver and gold breaks off at p. 198.3
with `وتمام هاذا الكلام فيما بعد هاذا` — "the completion of this discourse comes after this" — and its second
half duly appears on pp. 202.12–203.11, after the talismans and the poison. That sentence is the scribe's own
cross-reference, and it is itself enciphered. The talisman sequence is also incomplete: `الطلسم الثاني` is
followed by `الطلسم الرابع`, with no third, and the second talisman begins mid-recipe at p. 199.1 (`فار محرق`,
"a burnt mouse"), its opening missing. The enciphered pages are an excerpted and reordered selection, not a
continuous run.

**Two corrupt terms in the Hebrew and Latin versions are recovered.** Gaster's Hebrew text and Steele's Latin
both transliterate Arabic technical terms they no longer understood. The enciphered Arabic gives them plainly:

| Gaster (Hebrew) | Steele (Latin) | LJS 456 | |
|---|---|---|---|
| "Hadwn Ktag" / "Harus Katag" | `ros chasag` | `الروسختج` | *rūsakhtaj*, burnt copper |
| "Shsbuzag" | `sciavzag` | `شبا وزاجا` | *shabb wa-zāj*, alum and vitriol |

The last is the clearest: two ordinary Arabic words, "alum and vitriol", were run together into one unreadable
name in both the Hebrew and the Latin. The enciphered copy separates them. A third term, `العقاب` (*al-ʿuqāb*, "the
eagle"), was counted here at first and was not lost: Gaster prints "the Paras, which is called in Arabic 'Akab",
Steele's Latin has *peres, quod vocatur achav in Arabico*, and his introduction explains Achab as a sea-eagle.

**Steele knew this section in no Arabic text.** His introduction (1920) lists the alchemy (Gaster §§125, 128), the
magic ring (§126) and the poison (§127) among the additions of the Hebrew translator, Judah al-Harizi, and calls the
alchemy "plainly Hebrew"; his notes say that the alchemy and ring chapters "are not found in any Arabic text that I
know of". This Arabic copy of 1394 has all of them. That does not show which came first, since an Arabic copy could
draw on the Hebrew; later scholarship on the point was not searched.

## How it was read

The key was rebuilt by matching the ciphertext against the printed text, not from the ciphertext alone.

1. The red heading on p. 197 is three signs, then a longer word that has those three again after the article, with one
   more sign among them — the shape of `علم العلوم`, "the science of sciences", which is where the *Sirr*'s alchemical chapter opens in the editions.
   That gave ع ل م ا و.
2. Those values spread through the common words (`من`, `في`, `ثم`, `هاذا`, `الي`) and the definite article.
3. From there the printed parallel carried the rest: Gaster's English and Steele's Latin give the sense of each
   sentence, and the Arabic fell out word by word. The alchemical vocabulary (`الزرنيخ`, `زيبق`, `الخل`,
   `ياقوت احمر`) confirmed whole blocks at once.
4. The two talismans on pp. 199–201 have no printed parallel and were read on the key already fixed. They read
   as continuous Arabic, which is an independent check on the key: the key was not fitted to them.

Statistical check (`docs/_validate.py`, model `ar-mamluk`): reading −2.760 per letter; 200 random keys −5.564
(sd 0.407, best −4.395, z 6.9); 6 shuffled refits −3.624 (sd 0.027, best −3.587, z 31.9); an annealer from a
random start on the real text reaches −2.760, the same score as the reading. Verdict **pass**. The annealer
result also says the cipher is breakable from the ciphertext alone — but that is not how it was read here.

Round-trip: `transcription.txt` decodes back to exactly the letters in `lines.txt`.

Blind copy, 23 Dec 2026 (Brice Dudout, PR #3309): a separate AI agent copied the first eight lines of pp. 197, 200 and
203 by shape, without the transcription, the key or the reading. 471 of 484 signs agree (97.3%); the differences are
mostly on damaged or faint signs. He recomputed the counts (2,029 signs, 498 words, 13 of them with a lost sign), read
pp. 197-198 in Arabic with Claude, and graded the reading B. No Arabist has read it.

Our own reviewer's finding (AI agent, 23 Dec 2026, grade A; replaced in `profile.json` by Dudout's block): reads as
continuous Arabic with a full English translation; sampled lines of pp. 197 and 203 agree with the OPenn images, and the
alchemical chapter follows Gaster and Steele sentence by sentence. Holes: 13 words with lost signs and 5 with a scribe's
slip or no sense as written (199.5, 198.11, 199.11, 203.12, 203.13). No Arabist has checked it.

## Orthography

The copy is not in classical orthography, and the reading files keep what is written:

- tāʾ marbūṭa is written as a plain tāʾ throughout (`فضت`, `صورت`, `المدينت` for فضة، صورة، المدينة);
- hamza is not written (`جزا`, `شا`, `اسما`, `هاولا` for جزءا، شاء، أسماء، هؤلاء);
- `هاذا` and `ذالك` for هذا and ذلك;
- alif maqṣūra and yāʾ share one sign, so `الي`, `حتي`, `علي` stand for إلى، حتى، على.

`reading.md` normalises these; `lines.txt` does not.

Two places on p. 198 where the reading had changed the text without saying so, put right 23 Dec 2026 from the
transcription (neither has a damaged sign there; the image was not opened again):
- 198.11 `هاذه`, feminine, stands before the masculine `الخاتم`. A slip: marked `هذ[ا]` in the reading and counted as a
  hole.
- 198.12 `مهابا`, `مُهاباً`, "held in awe", is good Arabic and is kept as written; the reading had `مهيبا`. Not a hole.

## Transcription doubts

- `ض` in `سقوضها` (199.11) — read: ط, giving `سقوطها`, "her dejection" (Venus); checked: image, decode. The sign
  as written is the plain barred rectangle (ض); ط differs only by a tail at the right, and no tail is present.
  The shape is clear, so this is recorded as the scribe's error, not a damaged sign, and the reading marks it
  `سقو[ط]ها`. Counted as a hole. No astrological sense can be made of ض here.
- `المستان` (203.13) — read: `المست[ع]ان`, the standard closing formula `وهو المستعان`; checked: image, decode.
  The ʿayn sign is absent, not faint. Whether a sign was omitted by the scribe or lost to the cipher's
  exemplar cannot be told from one copy; the reading marks the supplement. Counted as a hole.
- `وتقا` (199.5) — read: `وتق[ر]أ`, "and you recite"; checked: image, decode (the line shows in `docs/ljs456_lead.jpg`). There is no
  rāʾ on the page and no sign is lost; the same word is written in full at 200.13 (`وتقرا`). A slip, marked in the reading and counted as a hole.
- `ترش` (203.12) — read: `ترش`, left as written; checked: image, decode. Context (`ترش وتغتبط`, beside Steele's
  `ipsis perficies et videbis gubernationem tuam` and Gaster's "through them shalt thou prosper") wants a verb
  of prospering, and `تُرْشَد` ("you will be rightly guided") would fit, but the three signs are undamaged and
  give only ت ر ش. Not emended, and counted as a hole; the translation renders the sense the parallels carry and says that it does.
- `لم تخف` (197.8) — read: `لم تخف`, as written; checked: image, decode. The parallels say the opposite (Steele
  `celatur dispositio eorum`, Gaster "though their inner nature may remain hidden") and LJS 456 negates it. The
  signs of `لم` are clear on the image. Recorded as a divergence of this copy, not emended.
- `حيت سود` (200.10) — read: `حية سود`, "black snakes"; checked: image, decode. The singular noun with a plural
  adjective is the manuscript's own and is kept; `حيت` for `حية` is this copy's ordinary tāʾ marbūṭa spelling.
- the eight angel names at 199.7–9 — read: as transcribed; checked: image, decode. The names are
  `عليان ناعكويا اعمال بمسلك مسايل بقال خبليل سرحل`. They are nonsense words in every version of this
  literature, so sense gives no check on them; every sign is undamaged except two inside `مسايل` (199.8), and
  the key is fixed from elsewhere, so they are transcribed with confidence but carry no internal confirmation.
- the six angel names at 201.1–3 — read: as transcribed; checked: image, decode. The names are
  `مضطرويل مككرويل …كويل عصصويل بريايل وفعصويل…ويل`. Same position as the eight above; two are broken across a
  line end and their word division is uncertain, marked `…` in the reading.
- the 15 signs lost to damage, in 13 words — read: supplied; checked: image, decode. They are listed under
  `## Remaining gaps`, and in each the surrounding signs, the sense and the printed parallel fix the word.
  Marked `_` in `lines.txt` and `[ ]` in `reading.md`, and counted as unread in the read share. At 203.1 the two signs
  lost at the end are the ي and ك of `يرض[يك]`; an earlier note here wrongly left one of them unplaced.
- the mark closing 203.14, a circle with a dot — read: an end-of-text rosette, not a letter; checked: image, decode.
  It is not one of the 29 letter shapes, it is not in `key.json`, and it is not counted among the 2,029 signs.
  Reading it as a letter gives no word. A mark of the same shape closes the second talisman after `سرحل` (199.9; it shows
  in `docs/ljs456_lead.jpg`), which supports the reading as a closing mark; `transcription.txt` leaves both out.

## Remaining gaps

- none — every sign is read. 15 signs in 13 words are physically lost and supplied from context and the printed
  parallel: 197.1 `وحقي[ق]ة`, 197.4 `غي[ر]`, 197.5 `متع[ذ]رة`, 197.6 `الض[ر]ورية`, 197.7 `والاع[ر]اض`,
  197.10 `[ح]تى` and `م[ن]`, 200.6 `و[ع]لى`, 201.14 `[ت]دعوك`, 202.7 `[م]ن`, 203.1 `[ف][ا]عده` and `يرض[يك]`,
  203.2 `م[ن]`. Five more words have every sign but are a scribe's slip or give no sense as written: 198.11 `هاذه`,
  199.5 `وتقا`, 199.11 `سقوضها`, 203.12 `ترش`, 203.13 `المستان` (Orthography, Transcription doubts). Counted strictly, with these 18
  words as unread, the reading is 480 of 498 words, 96.4%.

## Escalation

- [x] siblings: the two obvious neighbours were considered and neither supplies a key. LJS 459 is Penn's other
  *Sirr al-asrār* (Mosul, 1193); it breaks off during a discussion of magical alphabets, but it is a different
  recension and carries no key for this sign set. LJS 51, in the same collection, is a compilation of roughly
  150 cipher alphabets and is the one place a matching alphabet could plausibly sit; its sign inventories are
  recorded in this repository as image regions rather than as comparable shape descriptions, so no mechanical
  comparison was run, and **a systematic shape-by-shape match against LJS 51 has not been done**. It would not
  change the reading, which is complete, but it could name the alphabet's source.
- [x] clear-pages: the rest of LJS 456 is in ordinary Arabic script. Checked either side of the cipher: p. 196
  (image 0346_0032) carries the illuminated heading `المقالة الثامنة في علوم خاصية واسرار ناموسية وذكر خواص
  الاحجار وما اشبه ذلك` — "the eighth discourse, on the sciences of special properties and nāmūsī secrets, and
  an account of the properties of stones and the like". P. 197 (image 0346_0033) opens with four more lines of clear,
  vocalised Arabic, ending `ان شاء الله`, before the red heading in cipher: the cipher begins within that discourse,
  after four clear lines on p. 197, and the decoded p. 197.5 picks the word up again (`من جملة النواميس الضرورية`). p. 204 (image
  0346_0040) resumes in clear Arabic with a new red section heading. No key and no decipherment was
  seen in the codex. Notes in clear Arabic stand in the margins of p. 197 and beside the king's talisman on p. 198 (part
  of the latter shows in `docs/ljs456_cipher.jpg`); they have not been transcribed, so whether they comment on the
  enciphered text is not known.
- [x] known-keys: no key for this sign set is known in DECODE, in print, or in the manuscript.
- [x] print: the printed editions were used as the control, not merely searched — Gaster 1907–8 (Hebrew
  version with English translation) and Steele 1920 (Latin, with Ismail Ali's English). Badawi's 1954 Arabic
  edition was downloaded but its Internet Archive OCR of Arabic type is unusable and was not relied on.
- [n/a] key-rebuild: the key is complete; all 29 signs are fixed and every sign in the text is read.
- [n/a] retry: no unread group remains to retry.

## Prior art

No reading of these pages has been found.

- OPenn's record for LJS 456 and the Penn Libraries catalogue record (bibid 9958446673503681) describe the
  contents as "statecraft, astronomy, astrology, magic, and medicine" and note the script as "neat maghribī";
  neither mentions a cipher, a secret alphabet or unreadable pages, and neither names pp. 197–203.
- Digital Scriptorium DS693 and the Penn Digital Collections item repeat the same description.
- The manuscript was sold at Christie's, 14 Oct. 2003, lot 23, to Lawrence J. Schoenberg. The lot description
  was not found online and has **not been checked**.
- Penn's SIMS "video orientation" for LJS 456 (repository.upenn.edu/sims_video/196, dated 2022-12-16): the record was
  read through the repository's API in the review of 23 Dec 2026, and its description names no cipher; the video itself
  was **not watched**. The Schoenberg Institute blog post of 9 Sept 2024 **could not be read** (private-site gate).
  Whether either mentions the enciphered pages is unknown. If a Penn curator described them first, the credit belongs there and this note should be
  corrected.
- Searches for a published decipherment, a sign list, or a DECODE record for LJS 456 found nothing. Brice Dudout's web search of 23 Dec 2026
  found no description of the cipher either; he did not see the video or the blog post.
- Provenance and bibliography, taken from the Penn Libraries catalogue record (bibid 9958446673503681) and the
  OPenn record, not from any source seen here: "Sold at auction at Christie's, 14 Oct. 2003, lot 23, to Lawrence
  J. Schoenberg"; "Deposit by Lawrence J. Schoenberg and Barbara Brizdle, 2012"; and "Described in
  *Transformation of knowledge: early manuscripts from the collection of Lawrence J. Schoenberg* (London: Paul
  Holberton, 2006), p. 18 (LJS 456)". The 2006 volume was not seen.

So: the text was never unknown. This chapter is printed in Latin (from Achillini's edition of 1500; Steele 1920,
pp. 173-175) and in Hebrew (Gaster). No Arabic edition was checked for it. The cipher of this copy appears not to have
been read before. What is new here is the sign list, the transcription, the disturbed order, the two talismans with no
parallel in either edition, and the two Arabic terms recovered behind the corrupt transliterations.

## Files

- `lines.txt` — transcription as Arabic letters, one line per manuscript line (`x?` damaged, `_x` supplied,
  `^x` above the line)
- `transcription.txt` — the same in ASCII sign codes
- `key.json` — the 29 signs, their letters and a description of each shape
- `decode.py` — applies the key; `--tsv` writes `validation.tsv`
- `reading.md` — the text as continuous normalised Arabic
- `translation_en.md` — English, aligned against Gaster and Steele
- `profile.json` — the fixed-field record
