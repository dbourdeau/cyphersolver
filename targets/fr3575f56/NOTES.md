# Ventadour → Montmorency, December 1593 or later, BnF Français 3575 — f56r

Status: no write-up of our own (result by George Lasry, presented on docs/fr3575f56.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3575 — f56r): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: Transcribed; Deciphered
- Ciphertext-only: Yes
- Sender: Unidentified
- Recipient: Unidentified
- Date: Undated
- Key: 43 codes, 43 letter codes
- Ciphertext: 782 elements, 774 identified (99.0%)
- Contents: The proposed surrender of the château of Clermont to the comte de Montgomery, the danger of alienating the religious party, and a recommendation for a judicial appointment.
- Method category (our classification): key recovered from ciphertext-only; extent: complete

## Writer, recipient and date (f. 56v)

The back of the leaf (BnF Français 3575, f. 56v; Gallica view 117) carries the address "Monsieur / Monsieur le duc de Montmorency, pair et connestable de France" and a docket along the margin, "Mr de Ventadour", with an old number ("n° 8 … 845"). The recipient is therefore Henri I de Montmorency as Constable of France, an office he held from December 1593, and the docket names the Duke of Ventadour as the writer. Both were checked on the image on 14 December 2026. The letter is accordingly dated December 1593 or later; the earlier guess of c.1560s-70s does not fit. The exact year is not fixed: the letter's reference to electing a first president suggests the Toulouse parlement, whose first presidents changed in 1597 and 1600, but that is an inference.

Lasry's reading is unchanged. A letter-by-letter comparison with an independent transcription of ours (two readers, November 2026) agrees with his text except at two groups both our readers had missed ("Leedict", line 5; "l'es[l]ection", line 14), where his reading is right; three letters he gives in brackets (the final t of "n'es[t]", "rvineroi[t]" and "escrip[t]", groups 35, 35 and 57) are legible on the image. The two cipher runs on f. 43r (fr. 3575 no. 29) are a different system, as Brice Dudout showed in issue #1123, and remain unread.

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3575 — f56r
Contents: The proposed surrender of the château of Clermont to the comte de Montgomery, the danger of
alienating the religious party, and a recommendation for a judicial appointment.
Transcribed; Deciphered
Ciphertext-only: Yes
Sender: Unidentified
Recipient: Unidentified
Year: Undated
Key: 43 codes, 43 letter codes
Ciphertext: 782 elements, 774 identified (99.0%)
Gallica Gallica — f56r
Excerpt and Translation
Excerpt
f56r, L07–L09 — 56r
…pas dans sa lettre et pretend ne povvoir obeir. Vovs scaves de qvelle importance est Clermont
et ez [m]ains de qvi il entrera. C’est à vovs, Monsi…
Translation
…not in his letter, and claims that he cannot obey. You know how important Clermont is and into whose
[hands] it will fall. It is for you, Sir…

Excerpt
f56r, cipher lines L09–L13
ez [m]ains de qvi il entrera. C’est à vovs, Monsievr, à y povrveoir, ce qve vovs povvez faire
librement car vovs estes av dessvs de l’envye, et ne me mettre en bvtte parce qve cela me
rvineroi[t] envers cevx de la religion. Il i a avssy vn afa…
Translation
into whose [hands] it will fall. It is for you, sir, to attend to this, which you can do freely since you are above
envy; and not expose me to attack, because this would [ruin] me in the eyes of those of the religion. There is
also a matt…
Excerpt
f56r, L19–L22 — 56r
[b]on essient. C’est à vovs à adviser sy vovs lvy vovlez procvrer ce bien car ie tiens qv’il en est
digne et ce cera chose profitable av service dv roy, à vovs et à moy.
Translation
in [good] earnest. It is for you to decide whether you wish to obtain this favour for him, because I consider him
worthy of it, and it would benefit the king’s service, you and me.
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b90605406/f116.item>

## Images

- `lasry_p010_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p010_2.png, p011_3.png, p011_4.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b90605406/f116.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f56r line 20: "27 58 60 36 52 58 27 44 61 53 55 30 42 36 33 22 55" = l u y v o u l e z p r o c u r e r = "lvy vovlez procvrer", matches his L19-22 excerpt
- Verdict: **confirmed** (method key recovered from ciphertext-only, extent complete). The check is a sample, not a re-solution.
- Notes: Page is all-cipher numeric (two homophones per letter, 18-61). Sender/recipient/date unknown; mentions Montgomery and Clermont (Wars of Religion, c.1560s-70s).

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.965 (v10_relabel.measure), deciphered passages 1.0 (bare ? counted as unread). His status: Transcribed; Deciphered. Outcome: read.

## Earlier reading and identification: Cabinet Noir (found 26 Dec 2026)

Descifrado's Cabinet Noir (https://github.com/el-descifrador/cabinet-noir, folder `ventadour-1595`, result no. 8; CC BY 4.0)
read this page first. It was in version 1.0 of 29 September 2026 (Zenodo 10.5281/zenodo.23039567, by the project's own
changelog), before George Lasry's report of 10 October 2026, which does not cite it. Whether his work drew on it is not known
here. Cabinet Noir found the key from the structure of the cipher (one alphabet of 22 letters numbered 18-39 and again
40-61) and read the whole page; its text agrees with Lasry's in substance, down to the same restored letters.

It also named the writer and the recipient first: "M. de Ventadour" from the docket on f. 56v and "Monsieur le duc de
Montmorency, pair et Connestable de France" from the address. The identification of 14 December 2026 above was made
from the same two lines without knowledge of it; we first opened Cabinet Noir on 26 December 2026. Cabinet Noir dates the
letter late 1595 to 1596, from its place in the volume (between no. 35, Cazères, 16 October 1595, and no. 37, the truce of
Savoy, October 1595) and the volume's span of 1595-1598. That is narrower than "December 1593 or later" here; it rests on the
order of the binding, and is left to the maintainers to adopt.
