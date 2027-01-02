# Telegram 331, Liu Yulin and colleagues (Shanghai) to the Foreign Ministry, 26 February 1909: reading

Key output from `decode.py` (`decryption.txt`), punctuated here. Clear groups (address and book marker) in the public
Chinese Telegraph Code; the body in the 洪 book. `[…]` marks one unread group (one character); `[?x]` a guess not
counted as read; `{x}` a character whose value is probable (grade P: context and code position, no parallel text and not
confirmed by the 7150 key), a hole on the read bar.

## Chinese

外務部丞參堂均鑒：洪。

各國陸續提議，共計決議九款。{麟}等[…]{稟}{承}{堂}{憲}[…]{示}，擇要提議之三款：一、各租界禁止烟館；二、各租界禁售參入嗎啡鴉片丸藥；三、公定私販嗎啡及打針科罰律{例}。均經允從。明日會事告竣。[…]次美主席布倫德{盡}{力}贊助，現將到{京}，接見{時}請慰勞，以答{其}{意}。先陳大略，[…]{代}{回}{堂}。{餘}{俟}{彙}{案}{報}告。{玉}{麟}等[…]。

Guesses for the unread groups (not counted): 1424 得/後/徑 ("麟等得稟承"), 6981 訓 ("訓示"), 2133 此 ("此次"),
3720 懇 ("懇代回堂"), 4749 叩 or a day character (the telegram is dated the 7th day, 虞 in the date rhymes). Their code positions argue
against 訓 and 此 (see NOTES, "The book").

## English

To the vice-presidents, councillors and heads of the Ministry of Foreign Affairs. [Book] Hong.

The countries put forward their proposals one after another; in all, nine articles were resolved. We, [Yu]lin and
colleagues, [...] following the [instructions] of the heads of the Ministry, chose the essentials and proposed three
articles: first, that opium dens be prohibited in all the foreign settlements; second, that the sale of opium pills
mixed with morphine be prohibited in all the settlements; third, that penal statutes against smuggling morphine and
hypodermic instruments be fixed jointly. All were agreed to. Tomorrow the business of the conference ends. [This] time
Brent, the American chair of the commission, gave his help with all his strength. He is now about to reach Peking.
When you receive him, please show him appreciation, to answer his kindness. We first report the outline and [beg you] to pass it on to the heads of
the Ministry. The rest will follow in a collected report. Yulin and colleagues [...].

## Notes on the reading

- "明日會事告竣" (the business ends tomorrow) is also in the same-day telegram to Duanfang (item 139). Item 143 says
  the last session was on the 7th day (直至初七日為末次會議), the day of this telegram.
- 美主席布倫德: Bishop Charles Brent, president of the International Opium Commission. Item 143 calls him
  本會主席美國議員布倫德 and says he "尤能竭力維持" China's proposals.
  The [State Department letter of 22 October 1908](https://history.state.gov/historicaldocuments/frus1908/d93)
  names him among the US commissioners. In a [telegram from Shanghai, 1 February 1909](https://history.state.gov/historicaldocuments/frus1909/d112),
  published in paraphrase (FRUS 1909, p. 99, file 774/562), Brent reported his unanimous election as chairman.
- 到京接見時請慰勞: the American and British delegates went to Peking via Hankou (item 139: 英美議員十四早由漢口附車往京;
  item 143: 英美兩國議員已於初八日取道漢口來京，會晤時尚望慰勞).
- 現將到京 and 以答其意 (10 Dec 2026 review): 1026 將, 4152 現 and 5893 答 are the values of the independent key from
  catalogue 7150 and its print (Andrew Beling, PR #1682), which replace the probable 多, 甚 and 表 of 9 Dec ("贊助甚多，
  到京接見時，請慰勞，以表其意"). Item 143 has 以答協助美意 in the same request.
- 接 (2102, 20 Dec 2026): fixed by item 123, the Ministry's letter to the US minister Rockhill of the 13th day, which
  quotes the delegates' 洪 telegram 134 (item 122) as 美政府接待明文; the groups there are 美 政 府 2102 1430 明 2291
  (`siblings_2026-12-20/item122_alignment.tsv`).
- Count (20 Dec 2026, README Conventions: a probable value is a hole): 90 of 118 body groups read, 76.3%. 90
  are grade C: 77 fixed by a parallel text (items 139 and 143, the docket, and since 20 Dec 2026 item 123 for 接), 10
  probable values confirmed by the 7150 key, 3 taken from it. 23 groups are probable (`{x}`) and 5 open (`[…]`). The
  10 Dec count was 89 of 118 (75.4%); the 9 Dec count, 113 of 118 (95.8%), counted the probable groups as read.
