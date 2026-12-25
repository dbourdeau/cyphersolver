# Чичерин Коппу, № 6985, 27 октября 1920 г.

This reading is made from the key output, [decryption.txt](decryption.txt). It has 129 words. 99 stand exactly in the key output. The other 30 are holes, and each one shows a mark.

- **[ ]** The key output does not give the letter inside the brackets. It is a correction made here from the sense. For ю, я, ч and ц, the telegram may have one of its Latin letters right.
- **{ }** The spelling of the word is taken from the circular printed in 1959. The square brackets inside show which letters the key output does not give. There are two such words, both surnames. The key output has ULOMSNISU and MEEROVICHU.
- Every word without a mark is exact in the key output. The separator X, the word STOP and two damaged separators (Q after «интригу», K after «Петлюру») are left out.
- The telegram has STOP after «радио», «будущем» and «против нас». All other punctuation, the capitals and the paragraphs are editorial.

The 28 words with square brackets only were already read this way on 12 December 2026, before the print was found, except that the old spelling «разсылать» was kept then. The print has the same 28 words. That agreement does not turn a hole into a read word. What the key output has for each hole is in [words.tsv](words.tsv). `python3 -I check_marks.py` checks the marks against it.

## Cipher body

> В связи с раз[о]блачениями левой печати в Латвии, приписыва[ю]щей {Ул[ь]м[а]нису} и {Меерови[ц]у} тайное соглашение с Врангелем и Савинковым, нами ук[а]зано Ганецкому и то же указывается всем нашим предс[т]а[в]ител[я]м. В данном случ[а]е и во всех подобных случа[я]х необходимо выступать с о[ф]ици[а]льными бумагам[и] и представлять ноты, которые по мере возмож[н]ости [п]ублико[в]ать. Мы же их будем ра[с]сылать по радио.
>
> Таким образом разоблачения интриг и за[г]оворов против нас по[л]учат наиболее сильную форму давления на наших врагов, и пр[о]изойде[т] о[ф]ициальная фиксация нашего обвинения, могущая понадобиться в будущем.
>
> Разобла[ч]а[й]те [и]нтригу Антанты, продолж[а]ющей тол[ка]ть Петлюру, Балаховича и Савин[к]ова против нас.
>
> В Бердичевской комиссии по перемирию поляки отказались в[з]ять на себя ответственность за Петл[юр]у и отказались сообщить место пребывания его войск. Это [у]крывател[ь]ство и [у]мыва[н]ие рук недопусти[м]о.
>
> Создается новый фронт. [М]ир превращается в фикци[ю]. Это дел[о] Антанты.
