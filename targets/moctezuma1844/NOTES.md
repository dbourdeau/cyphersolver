# moctezuma1844: journal of the whaleship Moctezuma of New Bedford, 1844-1847, and a second voyage 1847-1848, private passages in the keeper's digit code

Status: read. 316 coded passages, 4,604 cipher words (plain words among them included): 4,537 exactly what the key gives, 62 with a marked emendation, 5 left unread (`docs/_replay.py`; two of those five are a single sign standing alone). Over the 3,286 words that hold at least one code digit or an unclear sign, 62 are marked and 7 are unread: read share 0.979. Read with a later reader's key, on a slip in the volume. Third sign-by-sign copy, made from the page images without the earlier copies or the reading in view, compared with the second by script and settled on the scans, 26 Dec 2026 (see How it was read and `diff_pass3.tsv`).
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

The code holds the private side of the voyage. Homesickness runs through it: lonely mast-heads, "home sweet home", dreams of his mother and of home, re-reading the notes and opening the small presents his family and friends (his sister Henrietta, Hellen, Ruth, Lydia Ann) made up for him. He dreams he is married and sees his wife a corpse (Sep 1844). On his 24th birthday, the day after a man's burial at sea, he calls the past years "a misspent life ... in sin and rebellion". He quarrels with the officers and boatsteerers ("grumbling about their grub", a bet made hastily in an argument, an argument on free moral agency). From 1845 the entries turn religious: prayer, Doddridge, the Psalms, struggles with anger, and the mockery he draws as "one of those gloomy superstitious and bigoted beings". Storms off Cape Horn (Dec 1846) are written in code at length. The second voyage is brief: his new wife, her miniature, the cookies she packed, which went mouldy.

## The code

A later reader's key, on the yellow slip at leaf 0008 (not in the keeper's hand):

| a | e | i | o | u | l | m | n | r |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

Every other letter is written as itself; words are spaced as in plain writing. He writes -ing as 38g. His 6 (l) is often shaped like 8, and c / 0, g / 9 are close. Numbers he wrote as numbers inside a coded run (dates, prices, counts) are not code; the transcription marks them with a leading `=` (`=25cts`), and `replay.py` passes them through.

## How it was read

1. All 160 leaves were screened; every coded passage on leaves 0013-0157 was located (298 passages in the first pass, 299 after the second, 316 after the third, labelled m<leaf><letter>; v to z are single words or short runs added later or standing apart on the leaf).
2. Each passage was copied sign by sign from the jp2 masters at full resolution by Anthropic Claude. One reader, not blind. A first draft rebuilt from a reading was discarded and replaced by this copy, so that the transcription is what is on the page.
   Second pass (26 Dec 2026, after review): every coded leaf was compared again with the scan, line by line, with the copy but not the reading in view. 43 changes, among them the five the maintainers found (m0122a S58d1y wh1638g, W1sh38g; m0122b Why 3s 718; m0022a th1t 3s 1s w266; m0022b thus 28ds); others: m0094a 9263945s f226 (religious feel[ings], not peace), m0129c 4f p92v345s 7483t348s (previous monitions), m0026d c49ps2, m0043b h1d, m0025c 486y, plain words that are coded (th2, d1y, tw4, y219, 4f), numbers restored (=1000, =2, =75), and one new coded word, m0014e bl4cks.
   Third pass (26 Dec 2026, after the second review, which found that the second pass had still missed plain errors on leaf 0129): all 119 coded leaves copied again from the page images, without the second copy, the transcription or the reading open. This copy was made by the same contributor and model in one long working session, not by a second reader. An earlier start at it was thrown away because fluent words that were not on the page had crept in; in the copy used, a sign that could not be made out is written `?`. The two copies were compared by script: 509 differences, each looked at on the scan, the doubtful ones enlarged. The third copy was right in 431, neither in 41 (corrected from the scan), and in 37 the second copy had code where the page has plain letters or nothing. They are listed in `diff_pass3.tsv`. Examples: m0014b "last" not "first" cigar; m0036a "did" not "will"; m0053c "did nothing to day" not "all nothing"; m0116c "abandon the business" not "change"; m0125c "ashamed" not "called"; m0129b "hardened", m0129c "thus far", m0129d "derives no pleasure" (the three the review pointed out); m0131a "help drive the whale off" not "ship"; m0133d "put the George out of sight".
3. The key was applied word by word (`replay.py`); its output is `decryption.txt`. `reading.md` normalises it: slips of the pen are emended in brackets, unread groups are `[..]`; the keeper's own spellings (lowerd, peice, threatend, exibiting) are left as they are.

## Transcription doubts

- 6 / 8 (throughout) - read: by the shape at full size; his l is sometimes close to an 8; checked: image, decode.
- c / 0, g / 9, q / 9 (throughout) - read: by the stroke; checked: image, decode.
- m0014b (leaf 0014) - read: t987738g = tr[i]mming; checked: image, decode.
- m0014c (leaf 0014) - read: sp29 = [sperm]; checked: image, decode.
- m0015b (leaf 0015) - read: b288 = be[e]n; checked: image, decode.
- m0017b (leaf 0017) - read: f4?6y = unread; checked: image, decode.
- m0020c (leaf 0020) - read: ?941d = unread; checked: image, decode.
- m0022b (leaf 0022) - read: d3ff2928?2 = [different]; checked: image, decode.
- m0026d (leaf 0026) - read: c49ps2 = corpse; a person checking the image could not tell; checked: image, decode.
- m0027h (leaf 0027) - read: c15?2 = cau[s]e; checked: image, decode.
- m0028a (leaf 0028) - read: ? = unread; checked: image, decode.
- m0028d (leaf 0028) - read: th45g = [thought]; checked: image, decode.
- m0029x (leaf 0029) - read: b446 = unread; p1w = unread; checked: image, decode.
- m0036x (leaf 0036) - read: ? = unread; checked: image, decode.
- m0036a (leaf 0036) - read: f?56t = f[a]ult; checked: image, decode.
- m0037a (leaf 0037) - read: 618?2 = lan[c]e; 73ss718?2728t = [mismanagement]; checked: image, decode.
- m0041c (leaf 0041) - read: ?18c2s = [l]ances; checked: image, decode.
- m0041f (leaf 0041) - read: tw?2 = unread; checked: image, decode.
- m0042b (leaf 0042) - read: 92w29d2d = rew[a]rded; checked: image, decode.
- m0043b (leaf 0043) - read: w4992d = [worried]; checked: image, decode.
- m0043c (leaf 0043) - read: 2v29y = [very]; checked: image, decode.
- m0044c (leaf 0044) - read: w1t? = [water]; checked: image, decode.
- m0064b (leaf 0064) - read: g94w63? = [growling]; checked: image, decode.
- m0068d (leaf 0068) - read: w1th = w[i]th; checked: image, decode.
- m0072b (leaf 0072) - read: 74th? = [mother]; checked: image, decode.
- m0082a (leaf 0082) - read: sp3? = [spirit]; checked: image, decode.
- m0083a (leaf 0083) - read: ?5st = [pa]st; checked: image, decode.
- m0085a (leaf 0085) - read: ?8s3d292d = [considered]; checked: image, decode.
- m0087a (leaf 0087) - read: p?ct3c2 = [practice]; ?sc922t6y = [discreetly]; checked: image, decode.
- m0094a (leaf 0094) - read: 9263g456 = [religious]; checked: image, decode.
- m0099a (leaf 0099) - read: g5364 = guil[t]; checked: image, decode.
- m0116c (leaf 0116) - read: 1b18d4 = [abandon]; checked: image, decode.
- m0117a (leaf 0117) - read: s5994582d = [surrounded]; checked: image, decode.
- m0118a (leaf 0118) - read: d2v4t348s16 = [devotional]; checked: image, decode.
- m0118e (leaf 0118) - read: w28t2d = w[a]nted; checked: image, decode.
- m0119a (leaf 0119) - read: b18188s = banan[a]s; checked: image, decode.
- m0119b (leaf 0119) - read: ?921729 = [d]reamer; checked: image, decode.
- m0119c (leaf 0119) - read: ag95728t = a[rg]ument; g921t28t = greate[s]t; checked: image, decode.
- m0120d (leaf 0120) - read: s3g8? = sign[s]; checked: image, decode.
- m0121b (leaf 0121) - read: agg5728t = a[r]gument; checked: image, decode.
- m0123a (leaf 0123) - read: c4v29s1t348 = [conversation]; f4463h = [foolish]; checked: image, decode.
- m0123c (leaf 0123) - read: p49p4t348 = [proportion]; checked: image, decode.
- m0124d (leaf 0124) - read: 45? = ou[r]; f3s? = fis[t]; checked: image, decode.
- m0124e (leaf 0124) - read: c4t385166y = [continually]; checked: image, decode.
- m0125c (leaf 0125) - read: y4?8g = yo[u]ng; 19382 = ari[s]e; q521t348 = que[s]tion; ?7b29 = [number]; 1g5138t18c2s = [acquaintances]; checked: image, decode.
- m0126c (leaf 0126) - read: 19g572t = [argument]; st1t272?? = stateme[nt]; h219? = hear[d]; checked: image, decode.
- m0127a (leaf 0127) - read: ?st = [must]; checked: image, decode.
- m0127b (leaf 0127) - read: s5st12818c2 = [sustenance]; checked: image, decode.
- m0127c (leaf 0127) - read: p1?ty = pa[r]ty; checked: image, decode.
- m0128a (leaf 0128) - read: 1s618d = [i]sland; checked: image, decode.
- m0128c (leaf 0128) - read: g48g92gat348 = [c]ongregation; checked: image, decode.
- m0129c (leaf 0129) - read: 4s2 = o[n]e; checked: image, decode.
- m0129e (leaf 0129) - read: w3sd = wi[n]d; checked: image, decode.
- m0130b (leaf 0130) - read: 5thy = [thy]; checked: image, decode.
- m0131b (leaf 0131) - read: 38s385st348s = insinu[a]tions; checked: image, decode.
- m0134b (leaf 0134) - read: c944s = cro[s]s; checked: image, decode.
- m0138a (leaf 0138) - read: 193t1t2d = [irritated]; checked: image, decode.
- m0147b (leaf 0147) - read: 6?tt62s = l[i]ttles; checked: image, decode.
- m0150b (leaf 0150) - read: 6?tt62 = l[i]ttle; checked: image, decode.
- m0153a (leaf 0153) - read: f328ds = [friends]; checked: image, decode.
- m0125c (leaf 0125), m0043c, m0126c, m0127a, m0127c - read: a sign or two at the start or end of a line lost at the page edge; checked: image, decode.

## Human check

On 25 Dec 2026 William L. L. Williams V looked at four words on the page images (not blind: Claude chose them and gave its reading). Confirmed: Sarah J. Howland and Sarah J. Tucker (m0153b), grandmother Howland (m0015b), revelation (m0122b). Could not tell: corpse (m0026d). He did not take part in the third copy.

## Remaining gaps

- 7 coded words or signs left unread rather than guessed (m0017b f4?6y; m0020c ?941d; m0028a ?; m0029x b446; m0029x p1w; m0036x ?; m0041f tw?2) - blocker: illegible; under a whale stamp, blotted or written over, and no better image exists.
- 62 marked emendations - blocker: illegible; about half are signs lost at a cut edge or under a blot, the rest the keeper's own slips (a letter dropped, doubled or replaced); no other copy exists to check them against.
- One reader. No second person has copied the leaves independently. The review of PR #4084 compared the coded words of leaves 0026, 0053, 0094, 0116 and 0125 with the scans (AI model, 26 Dec 2026): no word differs in sense.

The keeper's identity (above) needs the crew list.

## Escalation

- [x] siblings: Moses G. Tucker's later journal (Isabella/Petrel 1853-63) opened; no code seen on the pages compared.
- [x] clear-pages: all 160 leaves screened; no plain copy of any coded passage.
- [x] known-keys: the key slip at leaf 0008 is used.
- [n/a] print: no edition or study of the journal found.
- [n/a] key-rebuild: the key is complete and reads every passage; the holes are slips of the pen and damaged words, not unknown signs.
- [x] retry: second pass, then a third copy made without the second in view and compared with it by script (26 Dec 2026).

## Statistical validation

`docs/_validate.py` (26 Dec 2026, after the third copy), on `validation.tsv` (18,977 units, the key's own output, corrections not used, plain numbers left out; written by `mk_validation.py`), model en-modern: **pass**. The key scores -2.093 per letter; 200 random keys of the same kind average -7.385 (z = 8.7); keys fitted to shuffled text reach -4.238 at best (z = 83.6); the annealer from a random start on the real text reaches -2.104. The key was taken from the slip, so this is a check of the transcription and reading, not a held-out test. It cannot see a well-spelled wrong word; only the comparison with the scan does.
