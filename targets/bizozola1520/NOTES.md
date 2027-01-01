# Ambrogio Bizozola (Bizzozero) to Maximilian Sforza, Bologna, 4 November 1529: BnF fr. 3034 f. 156 (DECODE R4224)

Status: read
**22 Oct 2026, reading audit** (George Lasry's test): the per-document grade C was overturned to B. reading_raw.txt is raw line-by-line output with the key's homophone slips (a/u, e/p), but read through, nearly every line builds Italian sense; the open stretches are those in doubtful.txt and the date line. A normalised Italian text and an English translation are still to be written.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.


Catalogue item 176 (class C). DECODE R4224, "Non-decrypted", 4 pp., Italian, dated 1520/1529.

## The document

- BnF, Français 3034, ff. 156r–157v, no. 69 of the volume: "Lettre, en chiffre, d'AMBROSIO BIZOZOLA… allo…
  principe… Maximiliano Sforza". Four pages, wholly in cipher except the salutation ("Ill.mo mio sig.or sempre
  cordiall.mo"), the closing ("D. V. Ill.ma Ex.tia … sig.ria") and the signature ("Humil.e Ser.or Ambrosio
  Bizozola"). Address on f. 158v ("Allo Ill.mo et Ex.mo Principe Il S. Maximiliano Sforza … patron suo osser.mo
  … In Franza … Ala Corte").
- Digitised on Gallica: ark `btv1b90600370` (the SRU search `dc.source adj "Français 3034"` finds it; the BnF
  archives catalogue does not link it). Views: 246 = f. 156r, 247 = f. 156v, 248 = f. 157r, 249 = f. 157v,
  251 = address. Full-resolution natives (4153 × 6091) fetched with a browser User-Agent; images are not committed.
- Maximilian Sforza lived in France from 1515 until his death in Paris in 1530; the letter reports from Italy
  ("per le mie ultime di Cremona") on the Emperor's council and the duchy of Milan under his brother Francesco II,
  so it falls between 1521 and 1529. The last cipher lines of f. 157v give the date: "Bologna, quattro del ...
  novembre". f. 156v ll. 11-16 say the Emperor is tonight at the Certosa a mile from the town, "domane sara
  l'intrata", and that the cardinals and ambassadors (Venice, Milan) went out to meet him: Charles V's entry into
  Bologna was on 5 November 1529. So the letter is of 4 November 1529 (inferred from content; the year is not
  written).

## Prior work

- Tomokiyo, cryptiana `GL.htm`, section "Ambrosio Bizozola–Maximilian Sforza Cipher: BnF fr.3034", shows a key
  table headed "BNF Francais 3034-156 Italian, George Lasry 05/11/2023": a simple substitution A–V with five
  unidentified signs. The image is at `https://cryptiana.web.fc2.com/code/GL/BnF_fr3034_f156.png`
  (saved here as `tomokiyo_key.png`). No plaintext is published there or on DECODE (status still
  "Non-decrypted"). So the key existed before this attempt and was used; the text had not been published.
- Not searched in print beyond this (no edition of Maximilian Sforza's French correspondence found).

## The system

Letter substitution, one sign per letter, words separated by spaces, with a few homophones (Lasry's table plus
what the text forces):

| letter | sign(s) | code in `codes.txt` |
|---|---|---|
| a | ʒ (also stands for u/v: "aolte" = volte, "altime" = ultime, "daca" = duca) | 3 |
| c | short 9 with descender | c |
| d | 1 | 1 |
| e | ꝗ; in the postscript also a small cross | q (+) |
| f / s | ʃ (long s; serves both: "fatti", "consiglio") | f |
| i | 8 | 8 |
| l | ʓ (2 with a bar) | z |
| m | ε (and a variant ꞓ) | e |
| n | Γ | n |
| o | 11 / barred 11 | o |
| p | tall cross | + |
| r | T-shaped J | J |
| s | ɗ (loop with ascender) | d |
| t | long-loop g (not in Lasry's table as drawn; forced by "molte", "intese", "rotta") | g |
| u/v | 5-shaped sign | 5 |
| h, g, b, q | 6, 2, 7, Ꝗ as Lasry | 6 2 7 Q |
| - | ꝏ (Lasry "unknown"): only at line ends ("al duca ꝏ / di Savoia", "il duc ꝏ / Francesco"), a line-end filler | w |
| ? | ρ-like signs (Lasry "unknown"), only in the dating line f. 157v ll. 9-10 (probably the numerals) | X |

## Work done (21 Sept 2026)

1. Found the Gallica copy, located ff. 156-158 by contact sheet, fetched natives.
2. Cut every line (seg.py projection; verso pages re-cropped at x 1000-4050) and transcribed all four pages
   (66 lines) into shape codes by eye (`codes.txt`). `decode.py` applies the key; output in `reading_raw.txt`.
3. Homophones and the ꝏ filler established from the text (table above). Date fixed from content.

## What the letter says (summary)

- f. 156r: news gathered since the writer's last from Cremona; an informant "degno di fede" says the Emperor's
  council has several times discussed dividing the state of Milan: to the Duke of Savoy, the Marquis of
  Monferrato, the Marquis of Mantua, the Duke of Ferrara, and Milan to a duke; the Archbishop of Bari spoke.
- f. 156v: whether Duke Francesco would have to be satisfied and what the brother (Maximilian) should have;
  the writer has written to the Pope; the Emperor is at the Certosa, the entry is tomorrow, the cardinals and the
  Venetian and Milanese ambassadors went out to meet him and spoke with him on horseback.
- f. 157r: dealings with "misere Iulio", negotiation together with the Venetians, waiting to see whether the
  duke will come; Trivulzio; "subito voi haverete il capello"; a report through Rosso; the council.
- f. 157v: hope that the matter of misere Iulio turns out well and passes into the Pope's power; ten thousand
  scudi of income a year; date line Bologna, 4 November; clear closing and signature; cipher postscript: many
  days without letters from the recipient.

## Second pass (21 Sept 2026)

The doubtful lines were re-cut at double scale and re-read sign by sign. Resolved: f. 156r l. 2 (e de qui averete intese), l. 4 (li suoi negoci con lo imperatore), l. 10 (sopra il ducato di Milano), l. 11 (il duca Francesco negociava); f. 156v ll. 1-2 (l'arciepiscopo di Baro: meglio io seria darlo al duca Maximiliano, che di ragione li viene); f. 157r l. 7 (ho trovato misere Alesandro Attavante), l. 8 (il spenditore); f. 157v ll. 3-4 (qualche preposto con misere Iacobo Salviati). "al i sandro" on f. 156r and "alatauante" on f. 157r are the same Alessandro Attavante. The doubtful stretches that remain are listed in `doubtful.txt`; fraction_read counts them as unread: 54 of 1907 signs, 97.2% read.

## 23 Oct 2026: verification 3 (explicit-hole score)

The v3 sweep scored `reading_raw.txt`, the raw line-by-line decode (0.476 explicit-hole, 0.071 plain). The
word-divided reading the 22 Oct note asked for is now written: `texts/f156_reading.md`. The key's homophones are
resolved by sense (ʒ = a and u/v, long s = f and s); words that need the other member of the tall/small cross pair
(p where e is wanted, about seven letters) are [?word]; the `doubtful.txt` stretches are [...]; the writer's spelling
is kept (soui, nigoci, regonamento, Cessero = Cesare). Score: 0.811 explicit-hole (30/37 sentences), plain 0.459;
the unknown words are the writer's Lombard spellings and the names, not noise. The weakest passage is f. 157r on
misere Iulio ("sifione", "mali ere", "dongari"). Keeps read; the profile entry points `reading` at the new file. An
English translation is still to be written.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py bizozola1520` apply `decode.py`'s own table `M` to `codes.txt` and compare the
result with `texts/f156_reading.md`. The letter is one run (the reading's paragraphs do not follow the lines) and the
postscript (249_ps1-2) is moved to the end, where the reading places it. The line-end filler ꝏ (w) carries no letter;
the date-line signs X, the illegible ?, a stray `i` in 247_17 and the stretches of `doubtful.txt` are open. The key's
homophones from the table above are declared polyphony: ʒ (3) a and u/v, long s (f) f and s, the cross (+) p and e.
Words are counted over the reading, since the cipher spaces do not always fall at word ends.

Of 432 reading words, 402 are exactly the key's output (93.1%), 18 more differ only by the declared homophones (97.2%),
and 12 differ with a mark (the reading's own [?word] and discorc[i], and the 8 new marks below); 6 fall on open codes;
none differ without a mark. Units: 1,816 of 1,845 valued signs exact (98.4%). Eight differences had no mark: a letter
the key does not give (di*ss*e for *dise*, *duca* for *duc*, q*u*atro for *qatro*, coss*i* over the stray `i`), a sign
the reading leaves out (*una* for *uana*, *qua* for *quaa*), *fare* where the sign ɗ gives *sare*, and the *e* the
reading gives in the doubtful stretch `Xq` (249_09). Brackets added in `texts/f156_reading.md`, no letter changed:
di[ss]e, [f]are, duc[a], coss[i], u[n]a, qu[a], [e] ne altro, q[u]atro, with a line on the new [x] marks in its rules.
The replay now finds every difference marked. The check is fair rather than strong: the homophones were added to
Lasry's table from this same letter, and the [?word] readings rest on the tall/small cross look-alike.

## Remaining gaps

- f. 157v ll. 9-10, the date numerals after "Bologna quatro del" (two words and three Lasry-unknown signs before "novembre") - blocker: too-short; the signs occur nowhere else in the letter.
- f. 156r l. 11 end, f. 157r l. 2 start, f. 157r l. 4 end, f. 156v l. 8 end (about 35 signs, `doubtful.txt`) - blocker: illegible; the words do not resolve at the Gallica resolution after a second pass at double scale.

## Escalation

- [x] siblings: the neighbouring leaves (views 240-251: f. 152-155 clear and Visconti items, f. 158 address) seen on a contact sheet; per Tomokiyo f. 154 is Visconti's cipher and f. 160 a clear copy of another letter; no clear copy of this letter found.
- [x] clear-pages: the address leaf (view 251) and the clear closing checked; no decipherment on the leaves.
- [x] known-keys: Lasry's key for this letter (Tomokiyo GL.htm) used; it reads, so no other key was needed.
- [x] print: Tomokiyo GL.htm read; no printed decipherment found.
- [x] key-rebuild: homophones t, a/u, f/s, e-cross and the ꝏ filler added from the text.
- [x] retry: second pass on the doubtful lines of f. 156v with the corrected key (reading improved from "aolte"/"altime" to volte/ultime, ꝏ resolved).
- Next: a higher-resolution image or the BnF original for the doubtful lines; Sanuto's Diarii for Nov 1529 to confirm the date and the partition talk.

## Sign plate of 25 Nov 2026 (Brice Dudout, `dudout/`)

Nine signs that the reading marks [?word] or [word] were checked by a person on a blind shape plate made from the public
Gallica views 246-249 (rule hashed before any vignette; 3 of 3 hidden controls passed). Five labels of `codes.txt` are
wrong and the key then gives the word (Iulio, (disco)rendo, Masimiliano, credo, risposto); three labels are confirmed.
The change is proposed as `dudout/codes-planche-2511.patch` and is not applied; `codes.txt`, the reading and the
`fraction_read` are unchanged. Recount in `dudout/READING-2511.md` (re-run on the reading as it stands after the 1 Dec
brackets): five words probable -> sure, the read share stays at 0.93 (read in part; sure words only 0.896 -> 0.907, 95 %
needs 429 of 451 words). The reader is not independent of the project.
