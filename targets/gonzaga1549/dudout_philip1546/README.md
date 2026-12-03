# Philip to Ferrante Gonzaga, 25 Jun 1546 (catalogue 1561): two independent readings

Status: read in part (Brice Dudout with Claude, 3 Dec 2026; 169 of 185 words sure, 91.4%, sure words only)

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera F, Felipe II, rey de España, sfasc. II, cc. 5r-5v
(document `ph1546` of this entry). Prince Philip to Ferrante Gonzaga, governor of Milan, Madrid, 25 June 1546. The cipher
fills most of c. 5r and the top of c. 5v; the date line is in clear ("De Madrid a xxv de junio").

The images are the Estense's (CC BY-NC-SA on the record); none is copied into this folder. Our own crops stay private.

## What the letter says

Reports say the prince of Albret ("Labrit") is gathering artillery and munitions at Navarrens, which he has fortified,
to attempt something against Navarre, but he is not known to have foreign troops. Two thousand foot soldiers raised in
Spain for Lombardy wait at Tortosa for the galleys of the Prince (Doria) and of Sicily. Full reading:
`25jun1546_reading.md`; translation: `25jun1546_en.md`.

## Method

- Key: WAINUT's table for the Imperial Cipher of 1544-1554 (`../wainut/key.tsv`), the key confirmed on the held-out
  portion of 14 Mar 1553 in our closed PR #1012 (176 edits on 865 held-out letters; best of 2,000 controls 608).
- Shapes: our arbitrated sign transcription of 27 Nov 2026 (two blind readers and a shape-only arbiter, PR #1012),
  corrected at the image where both readers saw it otherwise (`sign_corrections_1546.tsv`).
- Reading A: an independent reading by Fable (Anthropic API, model claude-fable-5-2, one request, 3 Dec 2026) from line
  crops, the shape transcription and WAINUT's key. Not reviewed by a person.
- Reading B: Claude Opus 5.5, made blind to reading A (A's files were not opened before B was written and hashed).
  B's file was hashed before the comparison:
  SHA-256 `ec1eee2f4b99445c2f59c41ed860482121fd7e35ac6e21460b62517e3e621b44` (the file is in French and holds local paths;
  we can send it on request).
- A and B read the same word at 182 of 185 word places. They made the same corrections at the image on their own:
  crossed x with two dots = pri (l. 1 and l. 17), barred o = ge (four places), y with two dots = si in "sin", q (9) = u.
- Classes: sure = A and B read the same word, and each sign carries a key value, or a value confirmed in at least two
  independent contexts (os = gu x5, ys-1dot = ua x4, x+: = pri x2, barred o = ge x4, 7: = bi x2, ns = fu x2, Jo = tro x2);
  {probable} = A and B agree but a sign has no key value, a value against the key, a cancelled sign taken back, or a code
  inferred from the sense; [restored] = letters absent from the cipher, given by the sense; ‹unresolved› = A and B differ,
  or a sign stays without a value.
- Count: by words, sure words only (the rule of 19 Nov 2026), not sure + probable.

## Reservation on independence

Reading B is independent of reading A's text, not of everything: before writing B, its reader saw our working notes, which
summarised A's theme (Albret, Navarrens, two thousand foot for Lombardy, galleys at Tortosa) and eight of A's value
corrections (seven-2dots = bi, ys-1dot = ua, os = gu, ns = fu, Zj = ju, pi = z, Jo = tro, D = bu). B checked each of the
eight in its own contexts and marked the words that rest on them; none is counted sure on that ground alone. Both readings
also start from the same shape transcription and the same key, so they are independent readings of the sense, not
independent transcriptions.

## Sign corrections (to our crosswalk of PR #1012)

`sign_corrections_1546.tsv`, line by line. In short: seven-2dots = bi (our crosswalk had y: = si); ys-1dot = ua (it had
su); barred o = ge (our names had merged it with barred 3 = ne); crossed x with two dots = pri (we had named it y-2dots);
9 = u here (q with a straight stem; elsewhere 9 = d); the shapes we had marked unknown are WAINUT's os = gu, ns = fu,
Zj = ju, pi = z, Jo = tro and D = bu (the 6 joined on the right is the u vowel mark); E = ho; ex = he.

## Count

169 of 185 words sure (91.4%); 755 of 839 letters (90.0%). Probable 13, restored 1, unresolved 2. Under 95%: read in part.
The words and their reasons are in `25jun1546_reading.md` and `25jun1546_words.tsv`.

## Open, and what would move it

Seven more sure words would pass 95% (176 of 185). Candidates: 7 = y (l. 11), plain e = i (infantes), the L with an
overbar (manda), the crossed double stem (sabe), g-o = ho (hechos), the small u with a dot below (ya, twice), the b with a
circumflex (havría), and ceet = reyno (two places; to be looked for in 1553, the letter catalogued 1563, or WAINUT's
letters). A letter-by-letter plate on the seven remaining signs is with Brice Dudout now; if it settles them, this letter
may pass 95%.

## Files

- `25jun1546_words.tsv`: one line per word place: place, sign names, values, word, class, reason.
- `25jun1546_decryption.txt`: sign values per manuscript line.
- `25jun1546_reading.md`: the reading (cipher spelling and normalised), with the marks and their reasons.
- `25jun1546_en.md`: English translation.
- `sign_corrections_1546.tsv`: the sign corrections made at the image.

Credits: key and first decoding, WAINUT; reading A, Fable (Anthropic API); reading B and the comparison, Claude Opus 5.5;
Brice Dudout directed the work and is reviewing the plate.
