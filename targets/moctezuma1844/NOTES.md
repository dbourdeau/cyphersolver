# moctezuma1844: journal of the whaleship Moctezuma of New Bedford, 1844-1847, and a second voyage 1847-1848, private passages in the keeper's digit code

Status: read in part. 299 coded passages, 4,394 cipher words (plain words among them included): 4,219 exactly what the key gives, 151 with a marked emendation, 22 left unread (`docs/_replay.py`). Over the 3,116 words that hold at least one code digit, 170 are marked or unread: read share 0.945, just under the 0.95 for "read". Read with a later reader's key, on a slip in the volume. Second sign-by-sign pass against the scans done 26 Dec 2026 (see How it was read).
Catalogue: none. Found by the whaling-logbooks sweep (`research/sweep_2026-12-24_whaling_logbooks/`, issue #3727, PR #3732).

## The journal

New Bedford Free Public Library (archive.org collection newbedfordfreemaritimelogbooksandjournals): *Journal of the Moctezuma (Ship), out of New Bedford, Mass., mastered by William E. Tower ... on a whaling voyage, 1844 Jul 10-1847 Jan 9* (agent West & Paine; AOWV AV09937; Sherman #3284). Digitised on the Internet Archive as [journalofmoctezu1844moct](https://archive.org/details/journalofmoctezu1844moct) (160 images). The record notes "on yellow slip, translation key to the personal code used in log". The slip is in a later hand: "Translation key to code (personal) used in journal of ship Moctezuma by Moses G. [Tucker] 1844-47", then the table and the examples "lonesome" and "some". So someone had worked the code out before us; no reading of the passages from that work is known.

The voyage went round the world: Cape Verde, Tristan da Cunha, St Paul's, the Northwest and Kamchatka grounds, Honolulu, New Zealand, Cape Horn, the Falklands, home in April 1847. The keeper wrote a plain daily log and dropped into code for what he did not want his shipmates to read, from a single word (*lonesome*, *lazy*, *Holy*) to whole pages. Leaves 0143-0157 hold a short second voyage in the same hand (Oct 1847 - Jan 1848; ship not named).

## Who kept it

The library's record is not consistent: its title says "kept by Moses G. Tucker", its notes call the keeper "1st mate, Moses G. Tucker" and also "the keeper 1st mate Bartholomew West", with a 24th birthday on 8 Sep 1844. The code settles part of it:

- The birthday is the keeper's own: on 7 Sep he writes in code that 8 Sep 1844 "from the 8th of Sept 1820 will make me 24 years old".
- He is not the first mate: he records "the mate considered himself abused ... by me" (m0085a) and that "the mate" told him off (m0133d); in 1844 he "took the second mate's watch" (m0014z).
- His grandmother was a Howland (m0015b). In the second voyage he writes "Sarah J. Howland ; Sarah J. Tucker" beside his navigation (m0153b), and speaks of "my little wife" and "my little girl" and her miniature, which fits a Tucker newly married to a Sarah J. Howland.

- Moses G. Tucker's own later journal, as master of the Petrel and the Isabella 1853-63 (Providence Public Library, archive.org [journalofisabell00isab](https://archive.org/details/journalofisabell00isab)), is in a hand that looks the same (letter forms, the log formula "fine wind ... Middle part fine, Latter do"), and on 6 Feb 1854 he writes "home sweet girl dear wife". Compared by eye on a few pages only; no code was seen on them.

This points to Moses G. Tucker, born 8 Sep 1820, as the keeper; Bartholomew West's name in the record looks like a slip (West & Paine were the agents). Crew lists and a marriage record would confirm it; not checked here.

## What it says

The code holds the private side of the voyage. Homesickness runs through it: lonely mast-heads, "home sweet home", dreams of his mother and of home, re-reading the notes and opening the small presents his family and friends (his sister Henrietta, Hellen, Ruth, Lydia Ann) made up for him. He dreams he is married and sees his wife a corpse (Sep 1844). On his 24th birthday, the day after a man's burial at sea, he calls the past years "a misspent life ... in sin and rebellion". He quarrels with the officers and boatsteerers ("grumbling about their grub", a bet over history, an argument on free moral agency). From 1845 the entries turn religious: prayer, Doddridge, the Psalms, struggles with anger, and the mockery he draws as "one of those gloomy superstitious and bigoted beings". Storms off Cape Horn (Dec 1846) are written in code at length. The second voyage is brief: his new wife, her miniature, the cakes she packed.

## The code

A later reader's key, on the yellow slip at leaf 0008 (not in the keeper's hand):

| a | e | i | o | u | l | m | n | r |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

Every other letter is written as itself; words are spaced as in plain writing. He writes -ing as 38g, sometimes doubled (388g). His 6 (l) is often shaped like 8, and c / 0, g / 9 are close. Numbers he wrote as numbers inside a coded run (dates, prices, counts) are not code; the transcription marks them with a leading `=` (`=25cts`), and `replay.py` passes them through.

## How it was read

1. All 160 leaves were screened; every coded passage on leaves 0013-0157 was located (298 passages in the first pass, 299 after the second, labelled m<leaf><letter> in the order they stand on the leaf).
2. Each passage was copied sign by sign from the jp2 masters at full resolution by Anthropic Claude. One reader, not blind. A first draft rebuilt from a reading was discarded and replaced by this copy, so that the transcription is what is on the page.
   Second pass (26 Dec 2026, after review): every coded leaf was compared again with the scan, line by line, with the copy but not the reading in view. 43 changes, among them the five the maintainers found (m0122a S58d1y wh1638g, W1sh38g; m0122b Why 3s 718; m0022a th1t 3s 1s w266; m0022b thus 28ds); others: m0094a 9263945s f226 (religious feel[ings], not peace), m0129c 4f p92v345s 7483t348s (previous monitions), m0026d c49ps2, m0043b h1d, m0025c 486y, plain words that are coded (th2, d1y, tw4, y219, 4f), numbers restored (=1000, =2, =75), and one new coded word, m0014e bl4cks.
3. The key was applied word by word (`replay.py`); its output is `decryption.txt`. `reading.md` normalises it: slips of the pen are emended in brackets, unread groups are `[..]`.

## Transcription doubts

- 6 / 8 (throughout) - read: by context; his l is often an 8-shape (8172 lame, 6482s472 lonesome); checked: image, decode.
- c / 0, g / 9 (throughout) - read: by context and stroke; checked: image, decode.
- m0013a (leaf 0013, after "making sinnet", above Wed 31st) - read: h21v884 unclear; checked: image, decode.
- m0014x (leaf 0014, Tue 6th Aug 1844) - read: y for q; checked: image, decode.
- m0014b (leaf 0014, Wed 7th, before "filled 3 pipes of water) - read: '1987389' unclear, kept as written; checked: image, decode.
- m0014c (leaf 0014, Thu 8th end) - read: "whale" written above; checked: image, decode.
- m0015a (leaf 0015, Wed 14th, after "set the fore top mast s) - read: last group 61d, read lad with doubt; checked: image, decode.
- m0016c (leaf 0016, Mon 19th) - read: word read with doubt: no success, sourness(?); sealed my letters; checked: image, decode.
- m0017b (leaf 0017, Tue 20th end) - read: 'great' written over f46..., word unclear; checked: image, decode.
- m0020c (leaf 0020, Sun 1st Sept) - read: 's41d' unread; checked: image, decode.
- m0020g (leaf 0020, Tue 3rd) - read: 'c41826 th2 t944ps' unread; checked: image, decode.
- m0024a (leaf 0024, Sat 14th) - read: brand word plain, read Upham with doubt; checked: image, decode.
- m0024b (leaf 0024, Mon 16th end) - read: word read with doubt: dreams of home and friends that are dear to my [heart?]; checked: image, decode.
- m0024c (leaf 0024, Tue 17th) - read: corns, not legs; 8172 = lame, his 6 written like 8; checked: image, decode.
- m0026x (leaf 0026, Wed 25th) - read: last word doubtful; checked: image, decode.
- m0027b (leaf 0027, Sun 29th) - read: 7 like 6; checked: image, decode.
- m0027g (leaf 0027, Wed 2nd Oct) - read: c955h doubtful; checked: image, decode.
- m0028a (leaf 0028, Thu 3rd Oct) - read: 9216 doubtful; checked: image, decode.
- m0029x (leaf 0029, Tue 8th Oct 1844 end) - read: unread; checked: image, decode.
- m0029b (leaf 0029, Thu 10th) - read: unread; checked: image, decode.
- m0030a (leaf 0030, Mon 14th Oct) - read: 82w = new; first group doubtful; checked: image, decode.
- m0032a (leaf 0032, Tue 29th Oct) - read: 824k38g unread; checked: image, decode.
- m0036x (leaf 0036, Fri 15th Nov 1844) - read: one code group under the stamp; checked: image, decode.
- m0036a (leaf 0036, Sat 16th Nov 1844) - read: whale stamp over the line; w1k2 and 7386d doubtful; checked: image, decode.
- m0037a (leaf 0037, Sat 23rd Nov 1844) - read: '1 1932' unread; stamp over part of 'mismanagement'; checked: image, decode.
- m0039a (leaf 0039, Sun 1st Dec 1844) - read: the l-sign in h1562d looks like k; checked: image, decode.
- m0041c (leaf 0041, Sun 8th) - read: 1862s unread; checked: image, decode.
- m0041f (leaf 0041, Mon 9th) - read: 'm1d2 t372s' doubtful, a blot before b94k2; checked: image, decode.
- m0042a (leaf 0042, Wed 11th Dec) - read: last group unread; checked: image, decode.
- m0042b (leaf 0042, Fri 13th) - read: Lyd69 = Lydia, his 6 for i? as written; checked: image, decode.
- m0043b (leaf 0043, Sun 15th) - read: left edge of scan cuts the start of a line; checked: image, decode.
- m0043d (leaf 0043, Wed 18th) - read: '84 62..' cut at edge; checked: image, decode.
- m0044a (leaf 0044, Thu 19th Dec 1844) - read: word read with doubt: turned up 160 bbls; grouty(?); checked: image, decode.
- m0044b (leaf 0044, Sat 21st) - read: p92w28t as written, w for v; checked: image, decode.
- m0047c (leaf 0047, Sun 5th) - read: word read with doubt: overhauled Henrietta's work packet, old shoe(?) and read my notes; checked: image, decode.
- m0048b (leaf 0048, Mon 13th) - read: word read with doubt: overhauled Henrietta's and Mrs R. H.'s presents; tasted the candy and flag[root?]; checked: image, decode.
- m0051a (leaf 0051, Thu 30th Jan 1845) - read: 's22t' as written, read saw/set with doubt; checked: image, decode.
- m0053c (leaf 0053, Mon 10th Feb 1845) - read: word read with doubt: all nothing to day, as usual [i.e. no grog?]; checked: image, decode.
- m0056x (leaf 0056, Tue 4th Mar 1845) - read: first word doubtful; checked: image, decode.
- m0062a (leaf 0062, Sat 19th Apr 1845) - read: 'H28932' runs to the margin; checked: image, decode.
- m0064a (leaf 0064, Sat 3rd May 1845) - read: whale stamp over the line; checked: image, decode.
- m0064b (leaf 0064, Sun 4th) - read: last sign at margin; checked: image, decode.
- m0068b (leaf 0068, Mon 2nd) - read: 'broke Breaks' — the wishbone? 'with' struck through; checked: image, decode.
- m0070a (leaf 0070, Tue 17th Jun 1845) - read: 's2s529' as written; after Milton, 'hide their diminished heads'; checked: image, decode.
- m0072b (leaf 0072, Tue 8th Jul) - read: 'ago', and 'mother' not 'home'; word runs into margin; checked: image, decode.
- m0079a (leaf 0079, Mon 8th Sep 1845) - read: f22538gs with 5 for l, as written; checked: image, decode.
- m0082a (leaf 0082, Sun 19th Oct 1845) - read: word read with doubt: had much sweet meditation and communion; is sp[oiled?] (word runs into 'latter'); checked: image, decode.
- m0083a (leaf 0083, Mon 3rd Nov 1845) - read: 'I will try to' written above the line; 'h57b62' read humble; checked: image, decode.
- m0085a (leaf 0085, Wed 19th Nov 1845) - read: left edge of scan cuts 'c48'; checked: image, decode.
- m0089a (leaf 0089, Thu 1st Jan 1846) - read: a struck word before d2v4t2d; checked: image, decode.
- m0093a (leaf 0093, Tue 17th Feb 1846) - read: s67pathising with a struck start; checked: image, decode.
- m0094a (leaf 0094, Mon 23rd Feb 1846) - read: 'religious' written short, 9263945s, read with doubt; checked: image, decode.
- m0097b (leaf 0097, Wed 8th Apr 1846) - read: last line at the page cut; checked: image, decode.
- m0098c (leaf 0098, Thu 16th) - read: 391sc3b62 as written; checked: image, decode.
- m0099a (leaf 0099, Thu 23rd Apr 1846) - read: '3t' written above, read I/it with doubt; checked: image, decode.
- m0101b (leaf 0101, Sun 10th) - read: whole passage read; left edge of scan cuts line starts; checked: image, decode.
- m0107a (leaf 0107, Tue 7th Jul 1846) - read: first group struck through; checked: image, decode.
- m0109x (leaf 0109, Sun 19th Jul 1846) - read: in  first word doubtful; checked: image, decode.
- m0111a (leaf 0111, Sat 15th Aug 1846) - read: word read with doubt: both pulled on, neither fastened; came on board and had a [fray-up?]; checked: image, decode.
- m0117a (leaf 0117, Sun 1st Nov 1846) - read: left edge of scan tight; checked: image, decode.
- m0118c (leaf 0118, Fri 6th Nov 1846) - read: 'take well' withdrawn: two words unread; checked: image, decode.
- m0119b (leaf 0119, Mon 16th Nov 1846) - read: noun as written c921429, read creature with doubt; checked: image, decode.
- m0121b (leaf 0121, Mon 30th Nov 1846) - read: g9 for r in 'argument'; p looks like b; checked: image, decode.
- m0124a (leaf 0124, Mon 21st Dec 1846) - read: last group doubtful; checked: image, decode.
- m0124c (leaf 0124, Fri 25th Dec 1846) - read: a blot after wh36st; checked: image, decode.
- m0124d (leaf 0124, Sat 26th) - read: last group unread; checked: image, decode.
- m0125a (leaf 0125, Sat 2nd Jan 1847) - read: a blotted word between; checked: image, decode.
- m0125c (leaf 0125, Mon 4th) - read: two short stretches at the cut edge unread; checked: image, decode.
- m0126a (leaf 0126, Thu 7th Jan 1847) - read: '4 33' as written; '428' for men; checked: image, decode.
- m0127b (leaf 0127, Thu 14th Jan 1847) - read: f45d (fou[..]), 92q5395t and b4983g left unread; f4662d read f[i]lled; checked: image, decode.
- m0127c (leaf 0127, Fri 15th Jan 1847) - read: word read with doubt: [a gunning] frolic. Some got 1, some none. Went a-musseling(?); checked: image, decode.
- m0130a (leaf 0130, Mon 1st Feb 1847) - read: 'gloomy', not 'godly'; opening 'I & I' with first words struck through; checked: image, decode.
- m0131a (leaf 0131, Tue 9th Feb 1847) - read: word read with doubt: W boat almost not got [fast?] ... ship drove the whale off; checked: image, decode.
- m0134b (leaf 0134, Mon 8th) - read: word read with doubt: Thoughts of what I should do when I get home. What strange thoughts of apostasy cross my mind. Renewed resolut; checked: image, decode.
- m0138b (leaf 0138, Sun 4th end) - read: names as written; checked: image, decode.
- m0147b (leaf 0147, Mon 8th Nov 1847) - read: first word 644k2d (looked); the first pass had 844k2d; checked: image, decode.
- m0153c (leaf 0153, Thu 16th Dec 1847) - read: last word partly struck; checked: image, decode.

- m0026d (leaf 0026, Fri 27th Sep 1844) - read: c49ps2 = corpse (second pass: the fourth sign is a plain p, so no emendation); a person checking the image earlier could not tell; checked: image, decode.

## Human check

On 25 Dec 2026 William L. L. Williams V looked at four words on the page images (not blind: Claude chose them and gave its reading). Confirmed: Sarah J. Howland and Sarah J. Tucker (m0153b), grandmother Howland (m0015b), revelation (m0122b). Could not tell: corpse (m0026d).

## Remaining gaps

- 22 cipher words left unread rather than guessed (m0014d s4s8 22 p; m0020c 1 s41d; m0020g c41826 th2 t944ps; m0025c 186y (and f491st, part of the same hole); m0029x f442 p1w; m0029b 18 h564 b569; m0041c 1862s; m0042a d9c939g; m0118c b4k2 w332; m0127b f45d, 92q5395t, b4983g; m0133d h2v2) - blocker: illegible; most are at a cut edge, under a whale stamp or written over, and no better image exists.
- 149 marked emendations in coded words (with 21 unread coded words, 170 of the 3,116 coded words) - blocker: illegible; they are the keeper's own slips (dropped or doubled letters, n for l, 5 for 8), confirmed in the second pass; no other copy exists to check them against.

The keeper's identity (above) needs the crew list.

## Escalation

- [x] siblings: Moses G. Tucker's later journal (Isabella/Petrel 1853-63) opened; no code seen on the pages compared.
- [x] clear-pages: all 160 leaves screened; no plain copy of any coded passage.
- [x] known-keys: the key slip at leaf 0008 is used.
- [n/a] print: no edition or study of the journal found.
- [n/a] key-rebuild: the key is complete and reads every passage; the holes are slips of the pen and damaged words, not unknown signs.
- [x] retry: second sign-by-sign pass against the scans (26 Dec 2026); the remaining marks are the keeper's own slips.

## Statistical validation

`docs/_validate.py` (25 Dec 2026), on `validation.tsv` (18,257 units, the key's own output, corrections not used, plain numbers left out; written by `mk_validation.py`), model en-modern: **pass**. The key scores -2.181 per letter; 200 random keys of the same kind average -7.428 (z = 8.7); keys fitted to shuffled text reach -4.274 at best (z = 75.9); the annealer from a random start on the real text reaches -2.176. The key was taken from the slip, so this is a check of the transcription and reading, not a held-out test.
