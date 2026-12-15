# The Rosamonde telegrams, 1915–1916 (Sun Yat-sen and Soong Ching-ling)

Contributed result. Found, deciphered and edited by **Brice Dudout** with Claude (Opus 5.5), published at
<https://bdudout.github.io/wenmi/en/rosamonde.html> (CC BY 4.0; repository <https://github.com/bdudout/wenmi>).
He reported it by email on 15 Oct 2026 and sent the 6 and 7 March 1915 additions (20 → 22 telegrams) on
16 Oct 2026. On 15 Oct he agreed to cross-posting with attribution and to inclusion in the paper metadata. He says he
mainly uses Opus 5.5.

Outcome: key recovered from ciphertext-only (by the contributor); extent partial (three telegrams have unread words).
The project re-deciphered three telegrams from the scans; see "Check made here".

## The documents

From 1913 to 1917 the Communications Bureau of the Japanese Ministry of Communications copied the telegrams sent and
received by Sun Yat-sen's circle in Tokyo for the Foreign Ministry. The copies are in the Diplomatic Archives of the
MOFA of Japan, 1.6.1.4-2-1-2, 特定人ノ発受郵便物取調, digitised by JACAR:

- vol. 1, JACAR **B03050087600** (8 Jan – 11 Mar 1915): eleven telegrams, 17 Feb – 11 Mar 1915;
- vol. 1, JACAR **B03050087700** (Mar 1915 – Feb 1916): four telegrams, 12 Mar – 7 Jul 1915; it also holds the 6 and 7 Mar forms (image 2, frame 0222) and the 9 Mar form (image 5, frame 0225), seen here 3 Dec 2026, so the file opens on 6 Mar and the per-file counts above are not right as they stand (not recounted: whether B03050087600 also holds copies of 6-9 Mar was not checked);
- vol. 3, JACAR **B03050089000** (29 Apr – 22 May 1916): seven telegrams, 1 – 13 May 1916.

Among the Chinese-code telegrams they form a separate family: ten-letter words of mixed letters with recurring groups
(hea, lyu, ound). The 1915 ones leave Tokyo in the name of 頭山滿 (Tōyama Mitsuru) for "Laisaosang, 445 Chaoufoong
Road" or "Rosamonde, 628 E. Yuhang Road", Shanghai; in 1916 they run between Shanghai and "Rosamonde Tokio". The
copies carry no translation. Related series, different systems: `targets/sunintercepts/` (the 1916–17 condenser
telegrams; docs/sunintercepts.html).

## The system and the key

English telegraphic text, no spaces, cut into ten-letter words, enciphered letter for letter by a **reciprocal
substitution** (the same table enciphers and deciphers):

    a-u  b-g  c-s  e-o  f-j  h-y  i-r  k-z  l-t  m-w  n-v  q-x    d and p unchanged

So *you* = hea, *love* = teno. One key from February 1915 to May 1916. Names, numbers, reply addresses and a few words
stay in clear (happy, Inuzuka, iron, trunk, know, own, Rosamonde, Porthos). The last word stops at ten letters, which
cuts *husba[nd]* on 4 and 12 May 1916. The 6 March 1915 form twice writes qq where pp is expected (rendered [pp]);
the contributor records this without changing the table.

How the key was found (contributor's page, "How we established it"): letter IC 0.062 (a language, not a code); f and q
absent; hea ×10. Simulated annealing over all 26-letter substitutions, then over reciprocal ones, scored by an English
quadgram model; control: English enciphered with a random key recovered at 100%. Out-of-sample check: the key taken
from the 1915 telegrams alone scores the 1916 forms (transcribed blind before the key was known) at z = 7.5 against
2,000 random reciprocal tables, Brice's blind re-transcription of 1915 at z = 10.9; a telegram in another system stays
at z = 0.6. No crib or outside plaintext is named. Hence `key recovered from ciphertext-only`.

Transcription: the forms (JACAR 200-dpi scans) were transcribed by Claude and independently by Brice, blind; 89% of
letters identical in the initial 20 texts. The two March additions were reviewed on a prefilled transcription (his R23).

## The telegrams

Readings are Brice Dudout's, quoted from his page. Square brackets: letters the form gives differently or leaves out
(he checked them on the images on 15 Oct 2026; mostly n/v, i/r, y/h, g/p, a/u, e/c cursive confusions); "…" not
deciphered.

| Date | From → to | Reading |
|---|---|---|
| 17 Feb 1915 | Tokyo → Laisaosang (Sun → Ching-ling) | Your letter of the eight received. My life is [s]afe again, I [ha]ve to thank you. Did you get my l[a]st cable? |
| 20 Feb 1915 | Tokyo → Rosamonde, 628 E. Yuhang Road, signed Hata | Must answer cable to Chu's yesterday. HATA |
| 21 Feb 1915 | Tokyo → Laisaosang | I am so happy, thanks to you. (*happy* in clear) |
| 23 Feb 1915 | Tokyo → Laisaosang | Yes, I'll save you or die myself if fail. But you must b[e] strong too. |
| 25 Feb 1915 | Tokyo → Laisaosang | With de[vou]t love I ask ye to throw off Yung at once. If not I will surely die. I could {throw} of[f] … and sacrificed 100000 yu[a]n for you. Why are you trouble over a house and automobile? Now the [q]ues is: are you going to cut h[i]m? |
| 26 Feb 1915 | Tokyo → Laisaosang | Whenever ye see Yung you inflict tor[t]ure [u]pon me, and the [p]ain will surely react on you more intens[e], for our souls are mingled i[n]to one. You can't esca[p]e. |
| 3 Mar 1915 | Tokyo → Laisaosang | Thirst[y] for hearing from you. Answer. |
| 6 Mar 1915 | Tokyo → Laisaosang | I a[pp]rehend you going to desert me. Is it true? Tell definitely once for all to me. I shall a[pp]reciate you more for the honesty. |
| 7 Mar 1915 | Tokyo → Laisaosang | Why not give me comforts? |
| 9 Mar 1915 | Tokyo → Laisaosang (30 words) | Joy and ho[p]e return to me with your cable yest[er]day. Many thank[s]. I just going to [se]nd you t… cable. Two of {yours came in at once, one for Iwas, one for} m[e]. [N]othi[n]g {had happened}. I am well and sound usual. E[x]ecu[t]e your agreement at once, I b[i]d you eagerly. Your father su[r]prised me by a call this morning. (groups 7-14 after issue #1145 by Willy Nilsson, see NOTES) |
| 11 Mar 1915 | Tokyo → Laisaosang | What make ye cabled me so urgent yesterday? Re[p]ly by ci[p]her. Must write it at home, never do it in office, for [t]hey see. You don't use code book, so they can get our secrets by guessing. Write me often, [p]lease do. |
| 12 Mar 1915 | Tokyo → Laisaosang | Shall I tell father that you coming by Korea? Answ[er]. |
| 15 Mar 1915 | Tokyo → "Miss Nit", steamer Korea (wireless) | Who coming with you? Do father know when to meet ye? Are you land Kobe or Yoko? Re[p]ly [q]uick so that I may know what to do for your landing. Love. |
| 10 Jun 1915 | Tokyo → Laisaosang | Are you forgot me? Why not {write} and send the [p]hoto? |
| 7 Jul 1915 | Shanghai → Rosamonde, Tokio (Ching-ling → Sun) | Lovesick … in torture. Be merciful. Come or free me forever. |
| 1 May 1916 | Nagasaki → Rosamonde, Tokio (Sun → Ching-ling) | [In]te[n]s[e] love a[n]d ma[n]y k[is]ses to you. |
| 4 May 1916 | Shanghai → Rosamonde | Safel[y] la[n]d Fre[n]ch concess[i]on yesterday, no[w] very busy now. Love from devoted husba[nd]. |
| 8 May 1916 | Tokyo → "Junzaburo", Shanghai, form signed 中山 (Ching-ling → Sun, probable) | [I]s [i]t true y[o]u are going to Canton soon? |
| 10 May 1916 | Shanghai → Rosamonde | [I] not go to Canton. You can come here an[y] t[i]me, b[u]t do[n]'[t] take iro[n] trunk, leave [i]t to Mr Inuzuka's care. Do you understand? |
| 11 May 1916 | Shanghai → Rosamonde | D[a]rl[ing], have you [r]eceive cable a[sk] [y]ou to come he[r]e a[n]d do you know that iron trunk mus[t] be g[i]ve[n] to M[r] Inuzuka to take care. Love a[n]d k[is]ses to m[y] own w[i]f[e]. |
| 12 May 1916 | Shanghai → "Nakayama, 109 Harajuku, Tokio" | Cha[ng] K[i] [r]etur[n] Tok[i]o [i]s not true. D[i]d y[o]u [re]ceive two former ca[bl]es ask you to come back a[n]d g[i]ve the iro[n] tru[n]k [to] M[r] Inuzuka's [c]are? Have y[ou] {done} so? Fo[r] [I] [a]m very [anxi]ous about the t[r]unk, fo[r] [i]t [i]s ve[ry] d[an]ge[r]ou[s] fo[r] [y]ou to take [i]t {yourself}. Do [y]o[u] [q]uite cl[e]a[r] w[h]at [I] mea[n]? A[ns]wer at once. Husb[and]. (address Murai 317 Joffra) |
| 13 May 1916 | Tokyo → "Junzaburo", Shanghai, form signed 中山 (Ching-ling → Sun, probable) | [Pl]ease tell [T]ai h[i]s w[i]fe com[in]g also. Rosamonde. Porthos. |

Unless marked, 1915 Tokyo telegrams are Sun → Ching-ling and 1916 Shanghai/Nagasaki telegrams are Sun → Ching-ling.

## Attribution (contributor's argument)

No form names sender or recipient. "Rosamonde/Rosamond" is Soong Ching-ling's English name; in 1916 "Rosamonde Tokio"
is a telegraphic address of Sun's household. The fit: Ching-ling was in Shanghai from 28 Oct 1914 to 17 Mar 1915, and
the Tokyo → Shanghai run stops on 12 Mar, with the 15 Mar wireless to the steamer Korea that brought her back; she left
again on 3 May and the run resumes 10 Jun. Zhu Zhuowen ("Chu") wrote to Sun on 2 and 4 Feb 1915 that he had set up an
office for Miss Soong beside his own room (Zhu Jiulin 2016), which fits "cable to Chu's". On 9 Mar three clear
telegrams from Shanghai ask about Sun's health, one to Rosamonde signed "teno" (= love enciphered); Tokyo answers in
cipher "I am well and sound usual", and the next day Sun asks Shanghai in a condensed Chinese code what rumours are
going round about his safety. "Yung" is a suitor named in Charlie Soong's letter to Sun of 3 Aug 1915 (Yang Tianshi
2001). The May 1916 iron trunk and Porthos messages agree with Chinese-code telegrams in the same volume.
Soong Ching-ling married Sun on 25 Oct 1915, joined him in Shanghai 19 May 1916.

## What remains uncertain (contributor)

- About 45 of 750 letters corrected (6%) in the eleven complete telegrams of the initial 1915 sample.
- Eight words in the middle of 9 Mar 1915 (his page; since PR #1180 one group, see "Integration of PR #1180"); one word on 25 Feb ("throw of[f] …") and the end of "de[vou]t"; one group
  on 7 Jul 1915.
- 1916 names: "Chang Ki" (Zhang Ji?), "Tai" (Dai Jitao?).
- "Laisaosang" and Yung's Chinese name are unidentified. Sender/recipient rest on cross-checks.
- Not found in the literature he checked (Bourdeau sunintercepts; Yang Tianshi 2001; Zhu Jiulin 2016; Chang & Halliday
  1986); other works not checked.

## Check made here (20 Oct 2026, Claude Opus 5.5)

Transcribed the cipher words of the three forms whose scans are in the contributor's repository
(`assets/img/rosamonde/`): 20 Feb 1915 (B03050087600 image 45), 26 Feb 1915 (image 52), 7 Jul 1915 (B03050087700
image 50). `ciphertext_checked.txt` (20 words, 200 letters, measured), `decipher.py` applies the key unchanged:

    wacluvcmoi sugtolesya chocloiduh        -> mustanswer cabletochu syesterday
    myovonoiho coohavbhea rvjtrsller ...    -> wheneverye seeyungyou inflicttoi tureabonme andthexain willsurely
                                               reactonyou moreintens foroursoul aremingled ietooneyou cantescabe
    tenocrszqu rvcleilaio gowoisrjat ...    -> lovesickxa instorture bemerciful comeorfree meforeverp

Agrees with his edition letter for letter, his bracketed corrections included (toi/tor[t], a for [u], x for [p],
e for [n], b for [p] in esca[p]e), and the unread "xa ins" of 7 July. Two small points: the scan gives *abon* (g, not p)
in "[u]pon", a second slip his brackets leave out, or a p read where this transcription sees g; and the cipher gives
"for our soul are mingled", where his edition prints "souls". `validation.tsv` + `docs/_validate.py`: pass
(z 7.9 vs random keys, 7.4 vs shuffled refit, 200 letters). The other 19 telegrams were not checked: their forms are not
in his repository and his cipher transcriptions are not published.

## Verification 3, 23 Oct 2026: the 1916 telegrams demoted

The v3 sweep flagged `outcome.texts[2]` (JACAR B03050089000, seven telegrams of May 1916). Its reading is the 1916
rows of Brice Dudout's table (`texts/readings_dudout.md`); scored alone they give **0.31 on explicit holes**, 0.25
plain, hole rate 0.48. 109 of their 627 letters (17%) are in brackets: letters the forms give differently (cursive and
transmission confusions n/v, i/r, y/h, g/p, a/u, e/c) supplied from sense. That is far over the 3% look-alike limit,
and nothing outside confirms them (the copies carry no translation; no cipher transcription of the 1916 forms is in
this repository). The entry is now **decoded, not read**. What would lift it: the 1916 forms transcribed from the
JACAR images and the confusions tested letter by letter against the key, as was done for 20 and 26 Feb and 7 Jul 1915.

## 9 March 1915 checked on the image (3 Dec 2026)

Checked by one AI reader (Claude, AI agent, for Daniel Bourdeau), not a person, on the JACAR PDF of B03050087700 (55 images,
fetched once from www.jacar.archives.go.jp, `/das/image/B03050087700`; sha256 4508b3d1...ab3f3; not committed), image 5 =
microfilm frame 0225, rendered at 200 and 400 dpi; also images 2 and 4 (frames 0222, 0224).

- **The location is right.** Image 5 holds the Imperial Government Telegraphs forwarding form: Class P, Original office Tokio,
  No. 1030, **Words 30/26**, Date 9/3 1915, Time 6.20 pm, address in clear "Laisaosang Shanghai", stamped "Copy"; six lines of
  three ten-letter groups. The left form on the same image is its continuation (marked "2" in Remarks, no header, "Copy"): two
  lines of three groups, signed in Japanese 頭山滿 under "Signature of Sender". So **24 groups**, as the issue says. The header has
  two figures; with 24 groups and a two-word address the second, 26, is the count charged; "30" is the first figure and not the
  length of the body. Our "30-word telegram" came from that header and is corrected here (the page's reading table, which is
  Brice Dudout's, keeps his "(30 words)").
- **6 and 7 March** are on image 2 (frame 0222) of the same file: 6/3/15, 8 am, No. 06604, Words 13/12, ten groups beginning
  "Ruggioyovd heaberoble"; 7/3/15, 7.40 pm, No. 07504, Words 4, two groups "myhvelbrno wosewjeilc". The issue is right that they
  are in B03050087700 (the documents list above now says so).
- **The 24 groups.** Willy Nilsson's transcription (issue #1145) was compared with the image group by group: every group has ten
  letters; on groups 1-6 and 15-24 the letters he gives fit the image and decode to Brice Dudout's published words; in groups 7-14
  no letter he gives is contradicted by the image, and the positions he marks `?` are indistinct here too (the copy's minims u, n, v,
  w, r and the c/e and o/e loops run together on the bilevel scan). One position goes his proposal's way: group 13, letter 4, which
  he transcribes `o` against the `e` that "menothingh" needs, looks like `e` here (not certain). The ciphertext is now in
  `ciphertext_9mar1915.txt`, as he gives it; its literal decode is `texts/check_9mar1915.txt`.
- **Image 4 (frame 0224)**, lower form: a Tokyo forwarding form of 10 March to Eling, Shanghai, in plain English, "Nothing happened
  perfectly well thanks", as the issue says. Frames 0226-0227 (the delivery forms with times) were not looked at closely here.
- **The partial reading** (decision by Daniel Bourdeau, 2 Dec 2026, applied now that the form is confirmed): groups 7-14, after
  Dudout's "I just goin[g]", are recorded as **"to s[e]nd you t[...] [...] two of your[s came in] at once, one f[o]r [Iwa-], one
  for [me]. [Nothing had happened]."**, graded: *to send you t*, *two of you*, *at once one for*, *one for* **probable** (they rest on
  the letters, with single cursive slips); group 8 **open**; *[s came in]*, *[Iwa-]*, *[Nothing had happened]* **conjectural** (they
  rest on the delivery forms and the separate plain reply, not on the letters). Not a sure word among them: the image does not settle
  the middle beyond doubt, so the page reading, which is Brice Dudout's, is unchanged and waits for his comment; the counts of
  record do not change. Credit: Willy Nilsson with OpenAI Codex (issue #1145), as he asked. His comment came as PR #1180 and is applied (section
  "Integration of PR #1180" below), with his grades in place of these.

## Group 8 and 12 of the 9 March 1915 telegram: a proposal from issue #2185 (14 Dec 2026, not applied)

Jason Yao (`yao`) reports that on the JACAR scan (B03050087700, PDF pp. 5-6) group 8 reads `yougenosug`, not `youjevdsug` (three letters differ), which the key turns into `heabovecab` (the key swaps a/u, b/g, c/s, e/o, f/j, h/y, i/r, k/z, l/t, m/w, n/v, q/x and keeps d and p), and that group 12 `rmueevojei` gives `iwaoonefor`, "Iwao, one for". The letters are not in `ciphertext_9mar1915.txt`, where group 8 stays `y?u?ew??u?` as checked on the image on 3 Dec 2026, and Dudout reads `yauqenosug`. Not applied and not checked: his crop is in the issue, and the page's reading (Brice Dudout's) is unchanged. If the scan reading holds, group 8 would no longer be "unread"; a second reader has to look at the image. No credit is recorded for this yet.

## Remaining gaps
- 9 Mar 1915, group 8 of the 24-group telegram (header "Words 30/26"), and the letters supplied or probable in groups 7 and 10-14 - blocker: illegible; the form is JACAR B03050087700 image 5 (frame 0225), seen here 3 Dec 2026 (section "9 March 1915 checked on the image"); ciphertext in `ciphertext_9mar1915.txt` (Willy Nilsson's transcription, issue #1145, fits the image); by Brice Dudout's grading (PR #1180, applied 3 Dec 2026) group 9 is sure, groups 10, 11, 12 and 14 probable, groups 7 and 13 supplied, group 8 unread: 34 of 47 sure (72.3%), 46/47 read as sense (his count); the cursive of the copy (u/n/v/w/r minims) does not settle the indistinct letters on the 400-dpi bilevel scan
- 25 Feb 1915, the word after "throw of[f]" and the end of "de[vou]t" - blocker: illegible (transmission garble). Checked here 20 Oct 2026 on B03050087600 p. 47 (frame 0209): the form is clear; the word is ejotrubuvd = of|eliag|and, five letters corrupt between "of" and "and"; "de[vou]t" is dogocl, n and a written g and c
- 7 Jul 1915, one group between "Lovesick" and "in torture" - blocker: illegible (transmission garble); key gives lovesickxa instorture, checked on image 50 here; the copy is corrupt at this point
- May 1916 telegrams (B03050089000), decoded, not read (v3 check 23 Oct 2026: 17% of letters emended look-alikes, 0.31 explicit holes) - blocker: illegible; 27 Oct 2026: the blind transcriptions and the letter-by-letter emendation table asked for are in `dudout/` (pull request #161): the emendations are systematic cursive pairs (n/v x23, i/r x18, r/i x7, y/h x6), but still 17% of letters, over the 3% limit; decided 28 Oct 2026 (Daniel Bourdeau): the 3% rule stands, so the May 1916 telegrams stay decoded, not read (copying and transmission confusions on the Japanese copies, as on the 1915 forms checked here; no translation on the copies to confirm the emended letters)

## Escalation
- [x] siblings: the contributor went through the 1915 volumes B03050087600/087700 and the May 1916 volume B03050089000; the 9 Mar clear telegrams and the Chinese-code telegrams of 10 Mar 1915 and 11-12 May 1916 were used as cross-checks
- [n/a] clear-pages: the copies carry no translation or decipherment; nothing to compare
- [n/a] known-keys: a single reciprocal key covers every telegram; there is no other key for this family to try
- [x] print: contributor checked Yang Tianshi 2001, Zhu Jiulin 2016, Chang & Halliday 1986 and the project's sunintercepts page; none prints these telegrams
- [n/a] key-rebuild: the key is complete (all 26 letters assigned); the open words fail on copying, not on the key
- [x] retry: 7 Jul retried on image 50; on 20 Oct 2026 B03050087600 was fetched and the 25 Feb form read (garbled word, see above); the 9 Mar form was not found in its frames 0163-0220; on 3 Dec 2026 it was found in B03050087700 image 5 (frame 0225), as issue #1145 said, and its groups were checked on the image

## Files

- `ciphertext_checked.txt`: the three telegrams transcribed here; `ciphertext_9mar1915.txt`: the 9 Mar 1915 telegram (Willy Nilsson's transcription, issue #1145, checked on the image 3 Dec 2026; kept apart because its provenance differs and `?` marks indistinct letters), deciphered unchanged in `texts/check_9mar1915.txt`; `decipher.py`: the key; `validation.tsv`: letter pairs
  for `docs/_validate.py`.
- Page: `docs/rosamonde1915.html`; figure `docs/rosamonde1915_lead.jpg` (crop of B03050087600 image 52 from the
  contributor's repository); reveal `docs/reveal/rosamonde1915.json`.

## May 1916 forms transcribed by Brice Dudout (28 Oct 2026)

Blind transcriptions of the seven forms, the decryption word by word and a letter-by-letter table of every emendation against the key, as asked in Verification 3: see `dudout/README.md`.

## Telegram 00304, 1 January 1915: sheets 2 and 3 (added 30 Nov 2026)

Contributed by Brice Dudout, with Claude Opus 5.5 agents. Mention: lecture lettre par lettre, Brice Dudout, planche 139
(rosamonde-f2). Files in `dudout/00304/`. No JACAR image or crop is committed; the shelfmark is cited.

### The documents and the date

JACAR **B03050087500** (1.6.1.4-2-1-2 vol. 1, July 1914 - January 1915), the file before B03050087600:
- image 0161 (PDF p. 50): a Tokyo form in Tōyama Mitsuru's name (頭山滿) with six cipher words, no date, time, number or
  address, only the figure "3" in the address box. Found on 15 Oct 2026 (the key reads it at once, `hea` = you); at the
  time we took sheets 1 and 2 to be missing;
- image 0160 (PDF p. 49) holds two forms side by side. Right: Tokyo form no. **00304**, 1 January 1915, 0.35 pm, word
  count "60/49", to "Chu, 70 Broadway East, Shanghai", fifteen words of syllables with "miss rosamonde soong" in clear
  (sheet 1, Chinese, read with the “Laisaosang” table: `targets/laisaosang1915`, separate pull request). Left: a form
  numbered "2", undated, signed 頭山滿, eighteen cipher words in this key (`hea` six times).

**Our finding (29 Nov 2026, rereading images 0160-0161): sheets 2 and 3 are, very probably, the continuation of telegram
00304.** Grounds: the three sheets follow one another in the file and are numbered 1 (the form), "2", "3"; sheets 2 and
3 have the same signature and the same key, and the English of sheet 2 runs on into sheet 3 ("… to take you … to /
Japan for me"); the word count fits (about 19 words on sheet 1, an approximate count, 18 on sheet 2, 6 on sheet 3 and
5 for the address, about 48 for the 49 noted); and sheet 1 says in Chinese "送下電到宋家" (carry the telegram below to
the Soong house) and that her mother and elder sister want to marry her against her will, which is what sheet 2 says
in English. Not a certainty: neither sheet 2 nor sheet 3 repeats the number or the date. "Chu" is most probably Zhu
Zhuowen (see "Attribution"; "Must answer cable to Chu's yesterday", 20 Feb 1915).

### Transcription

- Sheet 2 (29 Nov 2026): two passes by a Claude Opus 5.5 agent on a 400 dpi extraction (A: word crops enlarged; B: whole
  lines), same reader and session, key known, not fully independent (declared); 11 of 18 words identical, every
  difference on a letter already flagged.
- Sheet 3 (15 Oct 2026): transcribed by Claude; Brice Dudout re-read the doubtful letters on the image, the variants
  shown without the sense ("he read what is written"): `fuquvjeiwo cooyrwvem jeirmnvl healesngts woiocallej lyowoolrvb`.

### Plates (Brice Dudout, blind, letter by letter)

- **Plate 139** (rosamonde-f2-2911, sheet 2): 6 targets, 3 hidden controls, rule hashed before the vignettes (sha256
  3f6224e95659855e10735c9ea9ac2f8e3caa8f2a9f2af56f6abfd29e0db6522d); one deviation recorded (an option r replaced by l,
  no clean r on the sheet). Controls **3/3**. G7 r3 c and r5 o: "sister" read; G5 r4 v: "than" plus one letter, not
  "that your"; G12 r5 e ("aoked") and G14 r3 d ("adk", remark: x): "asked", "ask" probable; G17 last sign: none of the
  forms, "take" probable. Six targets, under the 8 a `sign_check` record needs (README, 19 Nov 2026): NOTES and a
  solution step only.
- **Plates 146, 146b and 146c** (rosamonde-relecture-2911; rules sha256
  babc53642d5915924c87a6a14dda0e1e0defbc9f1224daf4a1331d0199582d28, 9d9e13a8ca7693318c6ac2108cac7e0f61945232242ee878cbca0bd1d561fa87,
  f2ca3607161ac32c1f5c2c31b5d18deaadb3e66fad2765c833be51fa316cb6ae): targets bearer (a/o), cable (u/n), marry (u/m), one
  (o/s). **All three at 2/3 controls, so nothing was integrated**: 146 and 146b each failed a control on a/o, 146c (u/n/v/w
  only, controls without a or o) failed on the w of "whom", answered u. With this copyist neither a/o nor u/w can be told
  apart in a vignette; no further plate on these letters. "cable" and "marry" were answered u three times, which does
  not exclude a w: they **stay probable**. (Sheet 1 of the same page: plate 145 also failed on a/o, 145b passed.)
- a/o on this page: the only key-free reference is the clear "miss rosamonde soong" of sheet 1; there the o of
  "rosamonde" (6th letter) is pointed and open, close to an a. On sheet 2, the 5th letter of `welyaiuvd` has the shape
  Brice Dudout reads as a: the key then gives "mothur", so **mother is probable** (it was counted sure on the Wenmi page
  of 29 Nov 2026). The same shape at the 5th letter of `gouiaileco` gives "bearur": bearer stays probable.

### Reading and count

Sheet 2: "… yo[u] with the {bearer} to se[...] [...] I {cable} him {that} your {mother} and sister are forcing you to
{marry} {one} whom you don't {like}; you {asked} me for hel[p], so I {ask} him to consult [t]o [p]lan with you to {take}
you [...] to" - Sheet 3: "Ja[p]an for me. See him now, for I {want} you to {cable} me {result} of the meeting."

"than" is written for "that" (plate 139): the reading "that" is probable.

Count by cipher words (README, 16 and 19 Nov 2026; sure only), 24 words:

| | sure | probable | supplied letter | unread | share |
|---|---|---|---|---|---|
| sheet 2 (18) | 3 (sisterare, forcingyou, whomyou) | 9 | 4 (yo[u], hel[p], [t]o, [p]lan) | 2 (+ the end of `gouiaileco`, counted with bearer) | 3/18 |
| sheet 3 (6) | 2 (seehimnow, themeeting) | 3 | 1 (Ja[p]an) | 0 | 2/6 |
| **both** | **5** | 12 | 5 | 2 | **5/24 = 0.208** |

The Wenmi page counts the q written for p as read (a constant habit of these forms) and gave 9/24; with mother and
that probable it would give 8/24. Here q-for-p is marked [p] and counted as a hole, as on 6 March 1915 ([pp]). Of the
220 letters, 16 differ from the key output (7.3%): 8 are look-alike substitutions (3.6%: a for o twice, e for c, d for
c, n for u twice, s for o, l for t), the others missing or extra letters and the q for p. That is just over the 3%
look-alike limit; the sense is confirmed from outside the key by sheet 1, a different system (Chinese condenser), which
says the same thing (mother and elder sister, a marriage against her will, the relay asked to arrange a meeting). We
propose "read in part"; the decision is the owner's (compare the May 1916 decision of 28 Oct 2026).

### Remaining gaps (00304)

- sheet 2, end of `gouiaileco`, the whole of `syatedzwuv` ("chulodkman"), the middle of `heaur?ile` - blocker:
  illegible (three or more doubtful letters, no option gives English)
- the probable words: bearer, cable, marry, one (a/o, u/n/m/w, o/s: plates 146, 146b, 146c each 2/3, not decidable in
  vignette with this hand), that (than written), mother (a written), like, asked, ask, take, want, cable, result -
  blocker: illegible (copying or transmission confusions)
- "him" and "the bearer" are not identified; which sister is meant is not said

### Update 4 Dec 2026: plates of 30 Nov - 1 Dec 2026

Brice Dudout read five more pages on the three sheets (rules hashed before the pages, answers, scoring and the list of
changed groups in `dudout/00304/plates-3011-0112/`; the key is unchanged). Mentions to keep: 150a **contrôles 11/12 ;
seuil abaissé après coup par le relecteur (Brice Dudout)**; mots-0112 **lecture du relecteur (transcription libre)**;
elim-0112 **page non aveugle, attendu affiché ; pièges 3/3 rejetés**; l6-0112 **planche aveugle, contrôles 3/3 (C02
hésitant a/o)**. `reading.md`, `translation.md` and `emendations.tsv` are updated; `transcription.txt` and
`decryption.txt` are kept as filed, and the letters read since are in `plates-3011-0112/groups-00304-0112.tsv`.

Sheet 2: "… {go with the} bearer* to see Chu ‹…› I cable* him {that your} mother and sister are forcing you to marry*
one whom you don't [like]; {you asked me} for hel[p], so {I ask him to} consul[t] [t]o [p]lan with you to take you
[o]ver to" - Sheet 3: "Ja[p]an for me. See him now, {for I want} {you to cable} me [result] of the meeting."
(* = sure but fragile, u/n/w.)

| | sure | probable | supplied | unread | share |
|---|---|---|---|---|---|
| sheet 2 (18) | 8 | 4 | 5 | 1 | 8/18 |
| sheet 3 (6) | 2 | 2 | 2 | 0 | 2/6 |
| **both** | **10** | 6 | 7 | 1 | **10/24 = 0.417** (was 5/24) |

With sheet 1 (33/40, `targets/laisaosang1915`), the telegram has 43 of 64 units sure. It stays read in part. The
sections above are the state of 30 Nov 2026 and are kept as filed.

## 1915 readings after the blind whole-word plates of 2 Dec 2026 (added 2 Dec 2026)

Contributed by Brice Dudout, with Claude Opus 5.5 agents. Relecture aveugle mots entiers, Brice Dudout, planches
rosamonde-mots-0212a (1915, controls 6/7) and rosamonde-mots-0212b (May 1916, controls 7/7). The rule was hashed
before the pages were built (sha256 3b568e16d99310dbff16ffbd8784e9c3da5ffa01ccf0d7545e08caefb5e72481). The rule,
Brice's answers and the scoring are in `dudout/1915-0212/` (README there). The key is unchanged. Each question showed one
whole cipher group framed on its line, enlarged, with no plaintext. Brice typed the group. He is the contributor,
so he is not an independent reader. The plates ask for whole groups, not for one sign out of a set of options, so
they do not fall under the 19 Nov 2026 sign-sample rule, and there is no `sign_check` record.

**Applied (1915).** In 20 groups (`dudout/1915-0212/groups-1915-0212.tsv`), Brice's blind reading, deciphered with the
key unchanged, gives the established reading. Their brackets fall: 17 Feb *of*, *again*; 20 Feb *answer*; 21 Feb *thanks*;
25 Feb *off* (throw off Yung), *trouble*, *and*, *going*; 3 Mar *Answer*; 9 Mar *Joy*, *going*, *am*, *eagerly*, *call*,
*this*, *morning*; 10 Jun *send*. Fewer brackets: 26 Feb *intens[e]*, 9 Mar *yest[er]day*, *thank[s]*, 25 Feb *h[i]m*.
For 20 Feb G1 (`wacluvcmoi`) and 26 Feb G8 (`weiorvlovc`), Brice's reading is the same as the project's own
transcription in `ciphertext_checked.txt` (20 Oct 2026).

**Not applied: 11 words are under review.** A blind letter-by-letter plate is being prepared for them, and they may change. They are
25 Feb *sacrificed* and 10 Jun *write*, and in May 1916 *cable* and *yourself*: in these four, Brice's reading departs from the group at a
position that was not in doubt, and the scoring would make them probable. They are also 12 Mar *Korea*, 25 Feb *throw* ("I
could throw"), and in May 1916 *devoted*, *have*, *once*, *done* and *tell*: for these seven, Brice chose the other reader's variant,
which does not give the word. The reading keeps these words for now. Plate b changes no 1916 word: most of its answers confirm
the letters of the form already listed in `dudout/emendations.tsv`. The May 1916 telegrams stay decoded, not read.

**Counts, 1915 telegrams** (unit: English word of the reading; sure = no bracket; "…" = unread groups; letters of
words, bracketed letters counted as supplied; figures after the letter-by-letter plate below):

| telegram | sure words before → after (of) | sure letters before → after (of) |
|---|---|---|
| 17 Feb | 17 → 19 (22) | 74 → 76 (80) |
| 20 Feb | 6 → 7 (7) | 33 → 34 (34) |
| 21 Feb | 6 → 7 (7) | 19 → 21 (21) |
| 25 Feb | 38 → 41 (48), 1 probable | 154 → 154 (171), 5 probable |
| 26 Feb | 23 → 23 (29) | 115 → 116 (122) |
| 3 Mar | 4 → 5 (6) | 28 → 29 (30) |
| 9 Mar | 26 → 33 (47) | 143 → 153 (240) |
| 10 Jun | 9 → 9 (11), 1 probable | 38 → 34 (40), 5 probable |
| other 1915 telegrams | unchanged | unchanged |
| **1915, 15 telegrams** | **257 → 272 (316), 81.3 → 86.1%; 2 probable** | **1122 → 1135 (1271); 10 probable; supplied 63 → 40** |

Read as sense (sure, probable and supplied words) does not change: the unread passages are the same (9 Mar middle,
25 Feb one group, 7 Jul one group).

### Letter-by-letter plate rosamonde-lettres-0212 (2 Dec 2026): the 11 words settled

Blind, one sign per question, with options that are shapes from the same hand (rule hashed before any answer, sha256
7f8d94121bbd44daba7aa2d8613d911e0970115328c8baa1445ba8a7c5618d59; files in `dudout/1915-0212/lettres-0212/`). 12
targets and 3 hidden controls. **Controls 3/3.**
- Sure: *sacrificed* and *cable*, whose letters are confirmed; *Korea*, *have*, *once*, *devoted* and *tell*, whose reference letter is confirmed.
- **Probable**: in "I could {throw}" (25 Feb 1915, group 7, sixth letter) Brice chose h, not l. In {done} (12 May 1916, group 12,
  sixth letter) he chose a, not o. In {yourself} (12 May 1916, group 19, eighth letter) he chose v, not o. {write} (10 Jun 1915) was not on
  the plate and stays probable: on the whole-word plate it was read with one letter fewer.
- *husba[nd]* (4 May 1916, group 7, eighth letter): e, not c; it stays supplied.
- Net effect over the 22 telegrams: 355 sure, 4 probable, 108 supplied and 10 unread words; read as sense unchanged (97.9%).

## Integration of PR #1168 (2 Dec 2026)
Decision by Daniel Bourdeau, 2 Dec 2026, applied by Claude (AI agent) for Daniel Bourdeau. Brice Dudout's two commits (whole-word plates a and b; letter plate rosamonde-lettres-0212) are copied as they stand; the paragraph "Not applied: 11 words are under review" above is the state before the letter plate, which settled them (subsection below it).
- Checked here: the `texts/readings_dudout.md` diff matches the description; a plain count of the 15 rows of 1915 (parenthetical notes left out, a word with `[` supplied, a word with `{` probable) gives 256 sure / 49 supplied of 305 before and 271 sure / 2 probable / 32 supplied after: +15 sure, 2 probable, the same change as the table above (257 -> 272 of 316). The PR description's 274 is the figure from before the letter plate. `_check_profile` valid. Not checked: any group against the JACAR images.
- The two 1915 `reading_review` notes (grade A, Claude Opus 5.5, 27 Oct 2026) had a sentence of the contributor appended; a review record belongs to its reviewer, so both notes are restored to their text before the PR. The plates stay recorded in the two solution steps of 2 Dec 2026 and here. Classes and states unchanged; May 1916 stays decoded, not read; no `sign_check` record (whole groups are not a sign sample, and the letter plate has one word per target).
- Page re-read against these notes and the profile: the 1915 rows and the two May 1916 rows with braces brought in line with `texts/readings_dudout.md`, the braces and the 2 Dec plates explained, "Still open" names the two probable 1915 words.

## 9 March 1915: the form located and a partial reading proposed (issue #1145, 1 Dec 2026) [contributor's report, not checked here]

Willy Nilsson (@WillyNilsson), with OpenAI Codex (GPT-6.2 Astra, Ultra) and a second Codex agent checking the handwriting, GitHub issue https://github.com/dbourdeau/cyphersolver/issues/1145 (opened 1 Dec 2026). Recorded 2 Dec 2026, decision by Daniel Bourdeau: recorded as a contributor's report with credit; no value is applied here, and the page's reading, which is Brice Dudout's, waits for his comment. The JACAR images were not fetched from this session (the request to www.jacar.archives.go.jp got no answer through the session's network), so the location, the transcription and the header figure below are the contributor's.

- **Location.** The Japanese forwarding copy is said to be in B03050087700, image 5 (microfilm frame 0225), with a continuation on the lower form: 9 March 1915, 6.20 pm, Tokyo to Laisaosang, Shanghai. That would explain why it was not among frames 0163-0220 of B03050087600 (Remaining gaps). The issue also puts the 6 and 7 March messages on image 2 (frame 0222) of B03050087700, which, if right, makes the date span of that file given under "The documents" start earlier than 12 March.
- **Body.** 24 ten-letter groups (six lines of three on the upper form, two on the lower); the address is in clear. By the issue, the "30" of "30-word telegram" is a header figure, not the count of the body. Not checked on the image.
- **Checked here from the issue text alone** (review of 2 Dec 2026, scratch script, not committed): the key of `decipher.py` (au bg cs eo fj hy ir kz lt mw nv qx; d, p unchanged) applied to the issue's 24-group transcription gives exactly its literal output, and groups 1-6 and 15-24 give Brice Dudout's published words, so the transcription is of this telegram and the gap is groups 7-14.
- **Proposed reading of groups 7-14** (after "I just goin[g]"): "to s[e]nd you t... two of your[s came in] at once, one f[o]r [Iwa-], one for [me]. [Nothing had happened]." By the issue's own table, 47 of the 80 positions agree with both the transcription and the proposal, 6 differ, 14 are indistinct and 13 have no proposal. Groups 7, 9, 11 and 13 rest on the letters ("to s[e]nd you t", "..two of you", "once one for", "m[e] nothing h"); group 8 is entirely open; group 12 ("[Iwa-]") and group 14 ("[ad happened]", 3 agree, 3 differ, 4 untested; `qq` for `pp`, as on 6 Mar) rest on context: the delivery forms of frames 0226-0227 (an inquiry to "Iwa-" received 3.38 pm on 9 Mar, one to Rosamonde at 4 pm) and the plain reply of 10 Mar on frame 0224 ("Nothing happened perfectly well thanks"). Under this project's conventions most of it would be probable or conjectural, not sure.
- **What is owed**: a look at B03050087700 images 4-6 (frames 0224-0227) to confirm the form, the 24 groups, the header figure and the 6-7 March location; then the ciphertext into `ciphertext_checked.txt`, the gap re-worded, and the reading of groups 7-14 marked sure / probable / conjectural. The page reading is changed only after Brice Dudout has commented (the reading is his).

## 9 March 1915, groups 7-14: Brice Dudout's comment on issue #1145 (added 2 Dec 2026)

Contributed by Brice Dudout, with Claude Opus 5.5 agents. Credit for the proposal and the location of the form:
**Willy Nilsson (@WillyNilsson), issue #1145** (with OpenAI Codex). Files: `dudout/1915-1145/` (README and
`groups-9mar-g7-g14.tsv`).

- **Location**: see "9 March 1915 checked on the image" above (B03050087700, image 5, frame 0225; 24 groups). His
  agents also saw on frame 0226 the 3.38 pm delivery form to "Iwa— Toyama Reinanzaka Tokio" (not looked at closely here).
- **Groups**, key unchanged, compared with the consensus transcription and Brice Dudout's two re-readings:
  group 7 *to [se]nd you t* supplied (the c that *send* needs is seen by Nilsson only); group 8 unread; group 9 sure;
  groups 10 *(you)rs came in at*, 11 *once, one for* and 14 *(h)ad happened* probable, as in our own unpublished
  proposals of 30 Nov; group 12 *Iwas, one for* probable, better than our *I was [h]ome for* (Brice read c = s in
  position 4 twice; the consensus is corrected e -> c; position 6 is u/w for v); group 13 *m[e]. [N]othi[n]g h*
  supplied (three letters differ on each of our readings; the reply of 10 Mar supports it).
- **Reading**: "I just going to [se]nd you t… cable. Two of {yours came in at once, one for Iwas, one for} m[e].
  [N]othi[n]g {had happened}. I am well and sound usual." *Iwa—* is not identified.
- **Count** (the middle counted in groups, as in the tables above): 9 Mar from 33 sure / 0 probable / 6 supplied /
  8 unread to **34 / 4 / 8 / 1** of 47; read as sense 83.0% -> 97.9%; sure and probable 80.9%. The 15 telegrams of
  1915: 273 sure and 6 probable of 316, 3 unread groups (was 10). The 22 telegrams: 356 / 8 / 110 / 3 of 477.
- Trimmed at the integration (3 Dec 2026, see below): the bullet confirming the location and a bullet of points left
  to the maintainer, which main had already done (the gap reworded; the 24 groups in `ciphertext_9mar1915.txt`).

## Integration of PR #1180 (3 Dec 2026)
Decision by Daniel Bourdeau, 3 Dec 2026, applied by Claude (AI agent) for Daniel Bourdeau. Brice Dudout's commit is
copied as it stands, with the trim above; the `profile.json` conflict (his solution step of 2 Dec and ours of 3 Dec at
the same place) is resolved by keeping both.
- Checked here: the key of `decipher.py` applied to every column of `dudout/1915-1145/groups-9mar-g7-g14.tsv`: each
  `cipher_required` decodes to the proposal (tosendyout, twoofyou, rscameinat, onceonefor, iwasonefor, menothingh,
  adhaxxened, qq = pp as on 6 Mar); his consensus columns differ where he grades a group supplied (group 13: three
  letters off). Not checked: any letter against the JACAR image beyond the check of 3 Dec above.
- **His 9 Mar row is applied** in `texts/readings_dudout.md`, the table under "The telegrams" and the page, with his
  grades: main deferred only until his comment, and this pull request is that comment. His grades differ from ours of
  3 Dec (stricter on groups 7 and 13, supplied where we said probable; more generous on 10, 12 and 14, probable where we
  said conjectural, because his own readings support the letters there); both are defensible and the reading is his,
  so his grades stand in his table. "Iwas" (group 12) replaces our "[Iwa-]".
- **Count.** By the read bar (19 Nov 2026: only sure words count) 9 Mar 1915 is **34 of 47 sure (72.3%)**, read in
  part; his figure of 46/47 (97.9%) is read as sense (sure, probable and supplied), and 38/47 (80.9%) sure and
  probable. The middle is counted in groups, not words, as before (47 units). Over the 15 telegrams of 1915, his count
  gives 273 sure and 6 probable of 316 (86.4% sure). Class and states unchanged.
- His row keeps "(30 words)": main found on the image that the telegram has 24 groups ("30" is a header figure, 26
  charged); whether his row may say "(24 groups)" is asked on the pull request.
