# Reading: R3826 cipher lines 24-25, the 129 signs missing from the period decipherment

Marks: `[?]` hole (sign read, value gives no word); `⟦name⟧` sign with no value on any key; `⟨who⟩` word supplied from the held key leaf R4008 (first pass had no value); `{q}` letter emended from the leaf or from sense (first pass value in the note); *italics* = inference, not in the cipher.

## 1. First pass, frozen key, no changes (figure of record)

```
butt since his parting from bukstoun r ? is cum thither ? kepeth himself as owyet in al sortis as the other did mak demorstration euery way o his magnificence
```

(xo and mm are word signs; the frozen key gives only their first letters, "t" for "that" and "o" for "of". "." nulls: none in this stretch. "?" two signs with no value.)

## 2. Reading, with the leaf corrections marked

Context before (on the decipherment leaf, in clear): "He hath never yet in any wise provoked directly to have me in mariage, Neither have I ben forced to utter my lyking therin. And farther can tell you nothing."

> but that since his parting from Bukstoun r[?] ⟦name⟧ is cum thither, ⟨who⟩ kepeth himself as {q}{u}yet in al sortis as the other did mak demo{n}stration every way of his magnificence

Context after (on the leaf, in clear, with the cipher's "and"): "and to conclude, as yow forgive my apprehension considering I am a woman ..."

Emendations, each listed:
1. ⟨who⟩: line 24 sign 57 (XO) had no value; R4008 gives "who".
2. {q}: line 24 sign 73 ("7"), first pass "o"; R4008 gives q.
3. {u}: line 24 sign 74 ("lam"), first pass "w"; R4008 gives v/u.
4. {n}: line 25 sign 27 ("4"), first pass "r" (a well-attested value for that sign); "demorstration" emended to "demonstration" from sense only.
Holes kept: r[?] (line 24 sign 43; "r" fits no word), ⟦name⟧ (line 24 sign 44).

## 2a. Replay text (for docs/_replay.py)

The reading in letters only, as the replay compares it: `[...]` marks every letter the frozen key does not give; `#` is the name sign (no value).

<!-- replay -->
but t[hat] since his parting from bukstoun r # is cum thither [who] kepeth himself as [qu]yet in al sortis as the other did mak demo[n]stration euery way o[f] his magnificence
<!-- /replay -->

## 3. Who is meant (inference)

- "his" = P, the man named only "P" on the decipherment, who "dothe mynd in deede to catche two stringes in his bowe" and "hath never yet ... provoked directly to have me in mariage". *P = Robert Dudley, Earl of Leicester*: Leicester went to the Buxton baths in summer 1577 and was much talked of for marriage plans (Labanoff IV pp. 369-370, Mary to Glasgow, 12 July 1577); Thorpe no. 84, on the same images, is Elizabeth's letter on Leicester's entertainment at Chatsworth.
- ⟦name⟧ *= William Cecil, Lord Burghley, the Lord Treasurer*: Boyd no. 262, Mary to Morgan, 3 August 1577, the same day: "The Lord Great Treasurer is now at Buxton in quiet manner." Labanoff IV p. 370: Burghley, jealous of Leicester's journey, had come to a house of his near there, meaning to go on to the baths.
- Neither name is in the cipher. The name sign is on neither key.

## 4. Modern English

"... And further I can tell you nothing, except that since his [*Leicester's*] departure from Buxton, [*the Lord Treasurer*] has come there, and he keeps himself as quiet in every way as the other made a show of his magnificence in every way. And to conclude ..."

## Count

31 words; 5 are holes or emendations (r[?], ⟦name⟧, who, quyet, demonstration); 26/31 = 83.9%. Two of the 26, "that" and "of", are word signs: the frozen key gives only their first letter, the key leaf R4008 gives the word. Without the leaf the count is 24/31 = 77.4%. By sign: 123 S, 4 E, 2 N of 129 (decode_stretch.tsv).

AI-checked; no person has checked this by hand.
