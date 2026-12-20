# The clear Arabic on leaf 550 (reading of 14 Nov 2026)

**20 Dec 2026:** several readings in this table are replaced in the section at the end of this file, made once the key
read the groups around them. The table and the notes under it are kept as written.

Read from native-resolution crops of the Durham images by the model, **not by an Arabic reader**; every line below
needs a human check before it is used as a crib. Confidence is the model's own: H = letters clear, M = most letters
clear, L = shape only.

| where | words as read | meaning as read | conf |
|---|---|---|---|
| address line, top | لسعادة مصطفى باشا مدير دنقلة | To His Excellency Mustafa Pasha, Mudir of Dongola | H |
| row 5, between groups 62 38 and 92 89 | كما سبق التحرير | as previously written | H |
| row 9, between 34 and 75 | عتق (or عنق) | "freeing, manumission" (or "neck") | L |
| row 11, between 82 and 82 | كل | each, all | M |
| row 12, between 39 and 84 | وفر (the middle letter has one dot above; وقد would have two) | unclear ("and abundance"?) | L |
| row 15, between 39 and 38 | وجلسان (a dot under the second letter) | unclear | L |
| closing line 1 | المذكورين أخبرنا بأنه لم يعطهم ٣٨ ٧٥ ٣٤ ٤٩ حصل (last word shape only) | the aforementioned informed us that he did not give them [38 75 34 49] ... | M for the first half |
| closing line 2 | حضورهم لنا فنعطي لكل خمس[ة؟] جنيه ... السالف ذكره (a last word with a flourish, not read) | their coming to us, so we give to each five(?) pounds(?) ... the aforementioned | L to M |
| foot | date digits (year 1300-1302, day 16) and a signature in two inks (غوردون not confirmed) | not read | L |

## What this suggests

- The note is about persons ("the aforementioned") and a payment ("to each ... pounds"), so the coded groups may carry
  names, ranks or sums, not the letters of running prose. Only 26 distinct values in 119 groups fits either a letter
  substitution or a short code; the clear words do not decide between them.
- Two clear words sit in the middle of coded rows ("each", "as previously written") and four groups stand inside
  closing line 1 (38 75 34 49): the groups next to "did not give them" are the best crib candidates, as figures or
  names of the men in question.
- The phrase "as previously written" (row 5) says the coded part repeats or refers to an earlier letter or telegram,
  which is the thing to look for in the Wingate Papers (SAD.250/1/528-606) and in the four "Arabic cipher letters" of
  Nov 1884.

## Re-reading of 20 Dec 2026 (after the key was recovered)

Read again from native-resolution crops of the Durham images by the model (Anthropic Claude), now with the decoded
groups on both sides of each word and the French translation of 1884 (`contemporary_fr.md`) as a guide. Still **not
read by an Arabic reader**. Confidence as above. "Place" is the row of `transcription.txt` and the number of groups
before the words; `key_replay.py` puts the words at these places in `decryption.txt`.

| place | 14 Nov 2026 | 20 Dec 2026 | meaning | conf | why |
|---|---|---|---|---|---|
| address line | لسعادة مصطفى باشا مدير دنقلة | لسعادة مصطفى باشا ياور مدير دنقلة | To His Excellency Mustafa Pasha Yawar, Mudir of Dongola | H | ياور stands between باشا and مدير (Brice Dudout, 3 Dec 2026); the paper has "Moustapha Yawer pacha" |
| row 5, after 2 groups | كما سبق التحرير | كما سبق التحرير | as previously written | H | follows the cipher اللوا; the paper has "ainsi que je vous l'ai écrit précédemment" |
| row 9, after 5 groups | عتق (or عنق) | عشره | ten | M | stands between انفار and جنيه; the paper has "dix Livres"; dots above the middle letter, a final loop |
| row 11, after 3 groups | كل | كل | each | H | followed by the cipher منهم خمسه |
| row 12, after 3 groups | وفر | ومن | and from | M | followed by the cipher عندنا; the single dot is the nun's |
| row 15, after 2 groups | وجلسان | وحيث ان | and since | M | followed by the cipher الانفار and the clear المذكورين; the paper has "Comme ils" |
| closing line 1, before the 4 groups | المذكورين أخبرنا بأنه لم يعطهم | المذكورين اخبرونا بانه لم يعطهم | the aforesaid told us that he did not give them | M | plural subject (الانفار) |
| closing line 1, after the 4 groups | حصل (shape only) | حال | on, at the time of | M | joins the next line: حال حضورهم لنا (Brice Dudout, 3 Dec 2026) |
| closing line 2 | حضورهم لنا فنعطي لكل خمس[ة؟] جنيه ... السالف ذكره | حضورهم لنا فنعطي لكل خمسة عشر جنيه بما فيه العشرة السالف ذكرها | their coming to us, so we give each fifteen pounds including the ten mentioned above | M | the paper has "15 Livres y compris les dix Livres dont il est parlé plus haut"; فنعطي may be فيعطى |
| end of closing line 2 | (flourish, not read) | not read | | L | two or three signs after ذكرها, perhaps لهم |
| foot | date digits and a signature | معلوم; one or two words not read; the year (read ١٣٠٢ by Brice Dudout); ١٦ م; in lighter ink بختم غوردون | known; 16 M[uharram]; under Gordon's seal | L to M | the paper dates the dispatches 16 Moharrem 1302 |

What the first reading suggested (names or sums in the groups) did not hold: the groups are the letters of running
words, and the sums are written out (خمسه, تمانيه in cipher; عشره, خمسة عشر in clear).
