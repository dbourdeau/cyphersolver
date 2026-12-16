# Telegram B. Nr. 3376, Berlin to Marine-Division Brügge, 27 November 1914

Status: read (contemporary decipherment, confirmed by the recovered key). Catalogue 3147 (WWI Cipher Repository, listed as not deciphered).

The Admiralty Staff in Berlin tells the Marine Division at Bruges that **key A is compromised and reserve key A takes
effect at once**. A German clerk wrote the decipherment in two lines of Kurrent directly under the eight code words of
the telegram form, and the reply to Berlin is drafted on the back of the same form.

[Ciphertext and decipherment, frame 0513 (TIFF)](https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-1248/T1022-1248-00513.tif)
· [Reply on the back, frame 0514 (TIFF)](https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-1248/T1022-1248-00514.tif)
· [WWI Cipher Repository entry](https://www.ww1ciphers.com/message/nara-rg242-t1022-r1248-0513-vb)

## German plaintext

32 Vom Admiralstab der Marine. Reserveschlüssel A. Schlüssel A kompromittiert. Reserveschlüssel A tritt sofort in
Kraft. Bescheinigen.

## Translation

32. From the Admiralty Staff of the Navy. Reserve key A. Key A compromised. Reserve key A takes effect immediately.
Certify [receipt].

## The document

- NARA RG 242, microfilm publication T1022, roll 1248, frame 0513 (front) and 0514 (back). Belgian telegram form,
  stamped "Marine-Division", Eingegangen 27/11, B. Nr. 3376; handed in at Berlin at 5,50, N 566; addressed to
  "Marine Division Brügge". Note at top right: "v. 27. 11. 14".
- The code text is eight ten-letter words of the Verkehrsbuch (VB) in the older ten-letter form (WWI Cipher
  Repository: old Stamm/End table). Transcription in `transcription.txt`.
- Under the code words, two lines in German Kurrent give the decipherment (`decryption.txt`). It is the receiving
  office's own decipherment; the key below confirms it.
- Back of the form (frame 0514): "3376 / Ziffertelegramm / An Admiralstab der Marine Berlin. / Telegramm betreffend
  Reserveschlüssel A. erhalten. / Marinekorps", then four enciphered words (apparently struck through), "Ganz chiffrieren" and a
  dispatch note "Tel. an Gent 27/XI 10,15" (Claude's reading of the clear parts).
- Above the form on the same mount (frames 0513 and 0515) is a fair copy headed "Abschriften! Telegramm" to the
  Marine Division and the Marine Corps that appears to give a key change at noon on the 28th ("Am 28. Mittags zwölf
  Uhr neuer Schlüssel..."); reading uncertain, not used for the count.

## Key

Recovered 15 Dec 2026 (proposed by Google Gemini, re-run and checked by Claude). `python vbkey.py` checks all eight
rows of `reading.tsv`; `python docs/_replay.py brugge1914` reproduces the reading with every difference marked.

- Each word is a Verkehrsbuch number sent as two table words: a five-letter Stamm (first three figures) and a
  five-letter End (last two figures). Before that, the middle three figures went through Schieber I, the default
  slider (strips as in `targets/kz2208/deslide.py`).
- **Two settings in one telegram:** 376 (key A) for words 1-3, then 624 (reserve key A) for words 4-8 - the change
  the telegram itself announces. Both settings appear in other 1914 messages on the WWI Cipher Repository
  (376: r0579-0466, r1118-0724; 624: r1213-0246).

| # | Word on form | Word tested | Group | Setting | VB no. | Meaning | Evidence for the meaning |
|---|---|---|---|---|---|---|---|
| 1 | cavezathos | cavezathos | 22236 | 376 | 28986 | 32. | attested VB entry |
| 2 | cerotaleco | cerotaleco | 22616 | 376 | 28846 | vom Admiralstabe der Marine | attested VB entry |
| 3 | vbvagiform | [o]bvagiform | 59294 | 376 | 57954 | Reserveschlüssel A | inferred: 57955 = "Reserveschlüssel A sofort in Gebrauch nehmen" |
| 4 | ivannelard | ivannelard | 52458 | 624 | 59828 | Schlüssel A | page 598 = Schlüssel; entry not attested |
| 5 | igablacial | igabla[x]ial | 49042 | 624 | 48402 | kompromittiert | attested VB entry |
| 6 | inhabajemb | inhabajemb | 50614 | 624 | 57954 | Reserveschlüssel A | as word 3; Stamm INHAB inferred |
| 7 | ilnijigemo | ilnijigemo | 49997 | 624 | 48767 | tritt sofort in Kraft | page 487 only |
| 8 | fiuppepoga | fiuppe[g]oga | 38856 | 624 | 33526 | bescheinigen | same group, same setting = bescheinigen, r1213-0246 (16 Dec 1914) |

Why this is not chance: four words land on VB numbers whose meanings were published from other messages, and each
meaning is the one the clerk wrote. Words 3 and 6 are different groups under different settings and still give the
same number, 57954, which is what the plaintext (Reserveschlüssel A twice) requires.

Table entries and where each is attested are in `vbkey.py`. Not attested anywhere else: Stamm CAVEZ = 222 and
INHAB = 506, End AJEMB = 14 and IGEMO = 97. They fit the crib but are not independent evidence.

## Emendations

Three letters of the form are changed for the key, each to an attested table word, and each is marked in
`reading.tsv`. They are read as transmission or copying slips; none was chosen to make a word fit the plaintext.

- Word 3: first letter read v on the form (vbvag); attested Stamm OBVAG (592).
- Word 5: read c on the form (acial); attested End AXIAL (42). In this hand x and c are close.
- Word 8: read p on the form (epoga); attested End EGOGA (56).

## Context

Late November 1914 was the first winter of the naval war: the Marine Division at Bruges, under the Marine Corps that
signs the reply on the back, held the Belgian coast. The telegram shows the Admiralty Staff treating key A as compromised and
switching the station to its reserve key the same day, with the receipt confirmed by return. It does not say why the
key was thought compromised.

## Count

16 words of plaintext ("32" is the message number and is not counted). All 16 are in the contemporary decipherment.
Strict measure: 16 / 16. The one doubtful word, "kompromittiert", is now confirmed by the key.

## Transcription doubts

- "kompromittiert" (decipherment, line 2, first word) - `read: kompromittiert` · `checked: image, decode`. Faint middle letters on the image; confirmed by the key (word 5 = VB 48402 = kompromittiert).
- Last word of the decipherment - `read: bescheinigen` · `checked: image, decode`. First read "bestätigen" here; corrected after the key gave VB 33526 = bescheinigen and the Kurrent letters fit it on re-reading.
- Code word 7 - `read: ilnijigemo` · `checked: image, decode`. The WWI Cipher Repository has "ilnujigemo"; the third letter after "l" carries an i-dot, unlike the breve-marked u in word 8 (fiuppepoga). The key row (group 49997, setting 624, VB 48767, "tritt sofort in Kraft") was run on the read form.
- Code word 6 - `read: inhabajemb` · `checked: image, decode`. A small mark stands over the a; not counted as a letter. The key row (group 50614, setting 624, VB 57954) fits.
- Struck-out "ins" before word 7 - `read: ins (struck out)` · `checked: image, decode`. A false start, not part of the code text; the key reads the eight words without it.

## Remaining gaps

- VB entries 57954, 59828 and 48767 are read from the decipherment; only their codebook pages (or a neighbour) are
  attested. Four table words (CAVEZ, INHAB, AJEMB, IGEMO) are known only from this telegram.
- The four enciphered words of the reply on frame 0514 are not read. Gemini proposes inhabajemb (Reserveschlüssel A)
  as reply word 3; not checked here.

## Escalation

- The Admiralty Staff's own file copy of the outgoing telegram (T1022 Admiralstab rolls for 27 November 1914) would
  give an independent clear copy.

## Credits and tools

William L. L. Williams V (williamsv), with Google Gemini (found the decipherment on the frame and proposed the key, 15 Dec 2026) and Claude
(transcription, check of both frames, re-run of the key against attested entries, write-up). Slider strips and
VB attestations: George Lasry's WWI Cipher Repository. Images: U.S. National Archives, public domain.
