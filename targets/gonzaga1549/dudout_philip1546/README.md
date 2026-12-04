# Philip to Ferrante Gonzaga, 25 Jun 1546 (catalogue 1561): two independent readings

Status: read in part (Brice Dudout with Claude, 3 Dec 2026; 172 of 185 words sure, 93.0%, sure words only, after Brice Dudout's blind plate)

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

172 of 185 words sure (93.0%); 764 of 839 letters (91.1%). Probable 10, restored 1, unresolved 2. Under 95%: read in part.
Before the plate of 3 Dec 2026: 169 sure (91.4%), probable 13.
The words and their reasons are in `25jun1546_reading.md` and `25jun1546_words.tsv`.

## Open, and what would move it

Brice Dudout answered a blind letter-by-letter plate on these signs on 3 Dec 2026 (12 questions: 8 doubtful places and 4
hidden controls; options are shapes from sure signs of the same letter, no value or sense shown; the rule, its effects and
the option order were hashed before he answered). Controls: 4 of 4 right. Effects, as written down beforehand:
- manda (l. 5): the first sign is the dotted L (ma in the key): sure.
- Ya (l. 13) and ya (l. 16): the mark under the small u is one isolated dot, not the two cancel dots: both sure.
- infantes (l. 15): the first sign is the small dotted e (ha in the key), against the sense: unresolved.
- 7 used for y (l. 11), g-o (hechos), the crossed double stem (sabe) and b̂ (havría): shapes confirmed or a shape of
  their own; classes unchanged. The plate is not repeated on these places.

Four more sure words would pass 95% (176 of 185). What is left is a question of key values, not of shapes: ceet = reyno
(two places; to be looked for in 1553, the letter catalogued 1563, or WAINUT's letters), 7 = y, g-o = ho, and the values
of the crossed double stem and of b̂, from another letter in the same hand.

## Files

- `25jun1546_words.tsv`: one line per word place: place, sign names, values, word, class, reason.
- `25jun1546_decryption.txt`: sign values per manuscript line.
- `25jun1546_reading.md`: the reading (cipher spelling and normalised), with the marks and their reasons.
- `25jun1546_en.md`: English translation.
- `sign_corrections_1546.tsv`: the sign corrections made at the image.

Credits: key and first decoding, WAINUT; reading A, Fable (Anthropic API); reading B and the comparison, Claude Opus 5.5;
Brice Dudout directed the work and answered the blind plate.
