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
chapter on the making of silver and gold, three talismans, and the poison *bīsh* — material that the printed
editions carry in clear. Nothing in it needed a cipher to be learned. The encipherment marks the status of the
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

**Three corrupt words in the Hebrew and Latin versions are recovered.** Gaster's Hebrew text and Steele's Latin
both transliterate Arabic technical terms they no longer understood. The enciphered Arabic gives them plainly:

| Gaster (Hebrew) | Steele (Latin) | LJS 456 | |
|---|---|---|---|
| "Hadwn Ktag" / "Harus Katag" | `ros chasag` | `الروسختج` | *rūsakhtaj*, burnt copper |
| "Paras" / "Akab" | `peres` / `achavo` | `العقاب` | *al-ʿuqāb*, "the eagle" |
| "Shsbuzag" | `sciavzag` | `شبا وزاجا` | *shabb wa-zāj*, alum and vitriol |

The last is the clearest: two ordinary Arabic words, "alum and vitriol", were run together into one unreadable
name in both the Hebrew and the Latin. The enciphered copy separates them.

## How it was read

The key was rebuilt by matching the ciphertext against the printed text, not from the ciphertext alone.

1. The red heading on p. 197 is four signs, then a longer word beginning with the same two signs — the shape of
   `علم العلوم`, "the science of sciences", which is where the *Sirr*'s alchemical chapter opens in the editions.
   That gave ع ل م و س.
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

## Orthography

The copy is not in classical orthography, and the reading files keep what is written:

- tāʾ marbūṭa is written as a plain tāʾ throughout (`فضت`, `صورت`, `المدينت` for فضة، صورة، المدينة);
- hamza is not written (`جزا`, `شا`, `اسما`, `هاولا` for جزءا، شاء، أسماء، هؤلاء);
- `هاذا` and `ذالك` for هذا and ذلك;
- alif maqṣūra and yāʾ share one sign, so `الي`, `حتي`, `علي` stand for إلى، حتى، على.

`reading.md` normalises these; `lines.txt` does not.

## Transcription doubts

- `ض` in `سقوضها` (199.11) — read: ط, giving `سقوطها`, "her dejection" (Venus); checked: image, decode. The sign
  as written is the plain barred rectangle (ض); ط differs only by a tail at the right, and no tail is present.
  The shape is clear, so this is recorded as the scribe's error, not a damaged sign, and the reading marks it
  `سقو[ط]ها`. No astrological sense can be made of ض here.
- `المستان` (203.13) — read: `المست[ع]ان`, the standard closing formula `وهو المستعان`; checked: image, decode.
  The ʿayn sign is absent, not faint. Whether a sign was omitted by the scribe or lost to the cipher's
  exemplar cannot be told from one copy; the reading marks the supplement.
- `ترش` (203.12) — read: `ترش`, left as written; checked: image, decode. Context (`ترش وتغتبط`, beside Steele's
  `ipsis perficies et videbis gubernationem tuam` and Gaster's "through them shalt thou prosper") wants a verb
  of prospering, and `تُرْشَد` ("you will be rightly guided") would fit, but the three signs are undamaged and
  give only ت ر ش. Not emended; the translation renders the sense the parallels carry and says that it does.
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
- `يرض_ي_ك` (203.1) — read: `يرضيك`, "until it satisfies you"; checked: image, decode. The transcription marks two
  lost signs here, but only one can be placed inside that spelling, so the reading brackets one supplement and not
  two. The word itself is not in doubt (the sense and both parallels fix it); the position of the second gap is.
  Not resolved: re-reading this line on the master at higher magnification is the next step.
- the 15 signs lost to damage, in 13 words — read: supplied; checked: image, decode. They are listed under
  `## Remaining gaps`, and in each the surrounding signs, the sense and the printed parallel fix the word.
  Marked `_` in `lines.txt` and `[ ]` in `reading.md`, and counted as unread in the read share.
- the mark closing 203.14, a circle with a dot — read: an end-of-text rosette, not a letter; checked: image, decode.
  It is not one of the 29 letter shapes, it is not in `key.json`, and it is not counted among the 2,029 signs.
  Reading it as a letter gives no word.

## Remaining gaps

- none — every sign is read. 15 signs in 13 words are physically lost and supplied from context and the printed
  parallel: 197.1 `وحقي[ق]ة`, 197.4 `غي[ر]`, 197.5 `متع[ذ]رة`, 197.6 `الض[ر]ورية`, 197.7 `والاع[ر]اض`,
  197.10 `[ح]تى` and `م[ن]`, 200.6 `و[ع]لى`, 201.14 `[ت]دعوك`, 202.7 `[م]ن`, 203.1 `[ف][ا]عده` and `يرض[ي]ك`,
  203.2 `م[ن]`. Counted strictly as unread words, the reading is 485 of 498 words, 97.4%.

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
  an account of the properties of stones and the like" — so the cipher begins exactly where that discourse
  begins, and the decoded p. 197.5 picks the word up again (`من جملة النواميس الضرورية`). p. 204 (image
  0346_0040) resumes in clear Arabic with a new red section heading. No key, no gloss and no decipherment
  anywhere in the codex.
- [x] known-keys: no key for this sign set is known in DECODE, in print, or in the manuscript.
- [x] print: the printed editions were used as the control, not merely searched — Gaster 1907–8 (Hebrew
  version with English translation) and Steele 1920 (Latin, with Ismail Ali's English). Badawi's 1954 Arabic
  edition was downloaded but its Internet Archive OCR of Arabic type is unusable and was not relied on.
- [n/a] key-rebuild: the key is complete; all 29 signs are fixed and every sign in the text is read.
- [n/a] retry: no unread group remains to retry.

## Review

Brice Dudout reviewed the reading on 23 Dec 2026 (pull request 3309, on head 8a545d75a34) and graded it **B**,
replacing the write-up session's own grade A. What he checked:

- **Blind copy.** A second AI agent copied the first eight lines of pp. 197, 200 and 203 by shape, without this
  folder's transcription, key or reading: 471 of 484 signs agree (97.3%), the differences falling on damaged or
  faint signs.
- **Counts.** The 2,029 signs, the 498 cipher words and the 13 words with a lost sign (485 whole) were
  recomputed from `transcription.txt` and agree.
- **Method.** He confirms `key recovered based on plaintext from external sources`: the key was built from the
  printed chapter and the annealer is only a check.
- **first_break.** His own search on 23 Dec 2026 found no description of the cipher in this copy. He did not
  read the SIMS video or the 2024 blog post either (see `## Prior art`), and would keep the claim with the
  caveat the page carries.

His review was assisted by a model (claude-sonnet-5-6). **No Arabist has read the text**, by his record or ours.

## Prior art

No reading of these pages has been found.

- OPenn's record for LJS 456 and the Penn Libraries catalogue record (bibid 9958446673503681) describe the
  contents as "statecraft, astronomy, astrology, magic, and medicine" and note the script as "neat maghribī";
  neither mentions a cipher, a secret alphabet or unreadable pages, and neither names pp. 197–203.
- Digital Scriptorium DS693 and the Penn Digital Collections item repeat the same description.
- The manuscript was sold at Christie's, 14 Oct. 2003, lot 23, to Lawrence J. Schoenberg. The lot description
  was not found online and has **not been checked**.
- Penn's SIMS "video orientation" for LJS 456 (repository.upenn.edu/sims_video/196, dated 2022-12-16) and the
  Schoenberg Institute blog post of 9 Sept 2024 **could not be read**: the repository returns 403 to scripts
  and 500 in a browser, and the blog is behind a private-site gate. Whether either mentions the enciphered
  pages is unknown. If a Penn curator described them first, the credit belongs there and this note should be
  corrected.
- Searches for a published decipherment, a sign list, or a DECODE record for LJS 456 found nothing.
- Provenance and bibliography, taken from the Penn Libraries catalogue record (bibid 9958446673503681) and the
  OPenn record, not from any source seen here: "Sold at auction at Christie's, 14 Oct. 2003, lot 23, to Lawrence
  J. Schoenberg"; "Deposit by Lawrence J. Schoenberg and Barbara Brizdle, 2012"; and "Described in
  *Transformation of knowledge: early manuscripts from the collection of Lawrence J. Schoenberg* (London: Paul
  Holberton, 2006), p. 18 (LJS 456)". The 2006 volume was not seen.

So: the text was never unknown — it has been in print since the 19th century — but the cipher of this copy
appears not to have been read before. What is new here is the sign list, the transcription, the disturbed
order, and the three Arabic words recovered behind the corrupt transliterations.

## Files

- `lines.txt` — transcription as Arabic letters, one line per manuscript line (`x?` damaged, `_x` supplied,
  `^x` above the line)
- `transcription.txt` — the same in ASCII sign codes
- `key.json` — the 29 signs, their letters and a description of each shape
- `decode.py` — applies the key; `--tsv` writes `validation.tsv`
- `reading.md` — the text as continuous normalised Arabic
- `translation_en.md` — English, aligned against Gaster and Steele
- `profile.json` — the fixed-field record
