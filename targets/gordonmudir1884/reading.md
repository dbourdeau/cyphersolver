# Reading: Gordon to Mustafa Yawar Pasha, Mudir of Dongola, 16 Muharram 1302 / 4 Nov 1884 (Durham SAD.250/1/550)

Reading of 20 Dec 2026 by fauxnatty, made with Anthropic Claude from the Durham images, `key.tsv` and the French
translation of the dispatch printed in 1884 (`contemporary_fr.md`, found with OpenAI Codex). A model reading: no Arabic
reader has checked it.

Conventions: **bold** = a word written in cipher on the leaf; plain = a word written in clear Arabic on the leaf. `[x]`
inside a cipher word = a letter the core key does not give: its group stands once on the leaf and is read from the
sentence alone (`key.tsv`, status context). `[?...]` = clear writing not read. The spelling is the key's output and the
copyist's, unchanged: no hamza, ta for tha in تمانيه, open ta in برتبت, اعتمدو without its final alif, ه for ta marbuta.
Word division and punctuation are added. `decryption.txt` has the key output row by row; `python3 key_replay.py`
checks every bold letter against it.

<!-- measure: cipher_markup=** -->

## Reading

لسعادة مصطفى باشا ياور مدير دنقلة

**ا[ل]خرطوم** **بخير**. **اعتمدو** **نفسكم** **برتبت** **اللوا** كما سبق التحرير، **[و]لا** **تقطعوا** **الاخبار** **م[ن]ا**.

**واعطوا** **[لا]تنين** **انفار** عشره **جنيه** **باقي** **اجرتهم**، كل **منهم** **خمسه**، ومن **عندنا** **[ا]عطيناهم** **تمانيه** **جنيه**.

وحيث ان **الانفار** المذكورين اخبرونا بانه لم يعطهم **اجر[ه]** حال حضورهم لنا، فنعطي لكل خمسة عشر جنيه بما فيه العشرة السالف ذكرها [?...].

## English translation

Words whose Arabic carries a bracketed letter are in brackets here too.

To His Excellency Mustafa Pasha Yawar, Mudir of Dongola.

[Khartoum] is well. Consider yourselves at the rank of Liwa, as previously written, [and do not] cut off the news
[from us].

Give [the two] men ten pounds, the rest of their wage, five to each of them; and from our side [we gave them] eight
pounds.

And since the said men told us that he gave them no [wage] on their coming to us, we give each fifteen pounds,
including the ten mentioned above [?...].

## Row by row

Key output from `decryption.txt`; `<...>` are the clear words at that place on the leaf.

| row | key output | reading |
|---|---|---|
| 1 | `ا[63]خرطومب` | ا[ل]خرطوم ب- |
| 2 | `خيراعتمد` | -خير اعتمد- |
| 3 | `ونفسكمبر` | -و نفسكم بر- |
| 4 | `تبتالل` | -تبت الل- |
| 5 | `وا <كما سبق التحرير> [92]لاتق` | -وا كما سبق التحرير [و]لا تق- |
| 6 | `طعواالاخب` | -طعوا الاخب- |
| 7 | `ارم[47]اواع` | -ار م[ن]ا واع- |
| 8 | `طوا[86]تنين` | -طوا [لا]تنين |
| 9 | `انفار <عشره> جني` | انفار عشره جني- |
| 10 | `هباقياجر` | -ه باقي اجر- |
| 11 | `تهم <كل> منهمخ` | -تهم كل منهم خ- |
| 12 | `مسه <ومن> عندنا` | -مسه ومن عندنا |
| 13 | `[36]عطيناهم` | [ا]عطيناهم |
| 14 | `تمانيهجن` | تمانيه جن- |
| 15 | `يه <وحيث ان> الانفار` | -يه وحيث ان الانفار |
| 16 | `<المذكورين اخبرونا بانه لم يعطهم> اجر[49] <حال حضورهم لنا ...>` | المذكورين اخبرونا بانه لم يعطهم اجر[ه] حال حضورهم لنا ... |

## Count

24 words are written in cipher. 18 are given whole by the core key: بخير، اعتمدو، نفسكم، برتبت، اللوا، تقطعوا، الاخبار،
واعطوا، انفار، جنيه، باقي، اجرتهم، منهم، خمسه، عندنا، تمانيه، جنيه، الانفار. 6 carry one letter from a group that
stands once (الخرطوم، ولا، منا، لاتنين، اعطيناهم، اجره) and are counted as holes by the strict rule (README
Conventions, 19 Nov 2026): 18 of 24 = 0.75. By groups, the core key gives 114 of 120.

The sense of all six is fixed by the 1884 translation (Khartoum, "N'interrompez", "aux deux messagers", "je leur ai
... donné", "salaire") except منا, which the French does not render word for word.

## Notes

- **اعتمدو نفسكم برتبت اللوا**: "consider yourselves at the rank of Liwa"; the French has "Considérez-vous comme Liwa".
  The address is to one man in the plural of respect.
- **لاتنين انفار**: li-(i)tnayn anfār, "to the two men", colloquial for لاثنين; the French has "aux deux messagers".
- **تمانيه**: colloquial for ثمانية, "eight"; the French has "huit Livres".
- **فنعطي**: read with a dot above the second letter ("so we give"); فيعطى ("so let there be given") is possible and is
  closer to the French imperative "donnez donc".
- The clear words عشره, ومن and وحيث ان are read differently from the 14 Nov 2026 table (`clear_words.md`).
- A few signs after ذكرها at the end of the last line are not read (perhaps لهم). The foot has معلوم, a word or two not
  read, the year, ١٦ م and, in lighter ink, بختم غوردون.
