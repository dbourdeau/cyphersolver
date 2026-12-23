# Reading of MAP CXXXVII 252 and LXXXIX 142 (January 1478 st. fior. = 1479)

Key rebuilt from the contemporary interlinear decipherment of the sibling MAP LXXII 170 (`build_key.py`, `key.tsv`),
completed by context and a 5-gram model (`refine.py`, `key_refined.tsv`), applied to the transcriptions `t252.tsv`
and `t142.tsv` after a sign-by-sign recheck of doubtful words at 5-6x (`recheck.tsv`). Raw decodes: `draft252.txt`,
`draft142.txt` (cipher words in capitals). Below, the cipher words are given in normal spelling, clear words in
*italics* where they matter, `[…]` = cipher word not read, `[10]` = code numeral (persons; 10 is glossed "Duca" plus an
illegible word in LXXII 170, 12 is glossed "Zanobi"; 30, 40, 51, 231 not identified), `?` = doubtful word, `[x]` inside a word = letters the key does not give for the signs as transcribed (supplied or
corrected; a hole on the read bar).
Strict count by words (`measure_words.py`, 20 Dec 2026; sure words only, cipher words only, code numerals counted,
only 12 read): 252: 81 of 141 cipher words read (57.4%); 142: 187 of 253 (73.9%); together 268 of 394 (68.0%).
The earlier figures of `measure.py` (6 Nov 2026: 1,253 of 1,647 signs, 76.1%; by groups 72/121 and 166/209, doubtful
words counted as read) are superseded.

## MAP CXXXVII 252, 13 January 1478 (st. fior.), unsigned

> + A dì 13 di gennaio 1478. […] solo per avisarvi come S.S. […] […] à mandato uno brieve […] […] […] […] e
> comandasgli […] […] sarà fatto a [10] […] […] alla sua persona […] […] […] […] […] alla Signoria, molto […] verso
> voi; […] diranno. Una lettera fu ieri mattina [presentata?] a [10]; voi l'abiate fatta fare voi, e paura avete di
> lui. […] fante n[o]n si partiva […] […] […] […] […]. [Il …]re tanto è arrabiato [per] questa [cagione?] [che] dubito
> non [f]acino pigl[ia]re Antonio del Palag[i]o e Pagolo Rucellai e Lionardo di G[i]unta e mettere in Castello […] […] […]
> per voi […]. […] Tornabuoni […] […] […] ha domandato a [10] [che?] non si part[ì]; […] […] a […] uno fante.
> [Abbiate?] l'occhio, come? comandate niente per via nessuna. Fatta in fretta. [10] Io […] […] a voi [mi racomando?]
> […] […] grandissimo […] […].

**English.** 13 January 1479. [I write] only to tell you how His Holiness has sent a brief […] and ordered him […]
it will be done to [10] […] to his person […] to the Signoria, very [hard?] towards you; […] they will say. A letter
was [presented?] yesterday morning to [10]; [they say] you had it written yourselves, and that you are afraid of
him. […] the messenger did not leave […]. The king(?) is so enraged for this reason that I fear they will have
Antonio del Palagio, Pagolo Rucellai and Lionardo di Giunta seized and put in [Castel Sant'Angelo] […] on your
account. […] Tornabuoni […] asked [10] that he should not leave; […] a messenger. Keep your eyes open, as you order
nothing by any route. Written in haste. [10] I […] commend myself to you […] very great […].

## MAP LXXXIX 142, 16 January 1478 (st. fior.), Giovanni Mazzinghi

> + In nome di Dio, a dì xvj di gennaio 1478. Io, persona fidata, v'avisai *quanto …* prossimo e … Questa mattina
> […] […] [una bolla?] piombata *diffinito* publicare in Cancelleria […] (che?) arivocati tutti e privilegi che la
> Chies[a] aveva mai conceduti dal duca Filippo in[f]ino a questo dì, a *q[uesta] …* [30] […] *con …* non ò potuto
> intendere. Affermo che processo contra di voi molto crudele, *quando* accennando la croce addosso a voi […]. Iddio
> gli [tolga?] [ora?] la vita, [che] credo abbino el diavolo in corpo.
>
> Egli è che Iacopo de' Rossi da Pistoia, che sta [in] casa […] […], molte volte dett[o]mi che da […] […] la fine vostra
> […]; no gl'ò potuto [cavare] ancora di bocha nulla, […] è persona molto astuta. *Bonig[…]* [10] gli à detto si può
> fidare di me come di loro. *[…] da Borgo* e altro pistolese che si chiama Cola *fu da me* […] è stato […] [10/3]
> ore; *ò chiamato* quello Iacopo, e quello [o]rdinò la morte di [30], e mostra sia [suo?] ordine sopra a voi […].
> e [in]dustria […] metterò, e se […] vedessi o intendessi nulla di certo, […] in persona. [Abbiatevi?] l'occhio, che
> bisogna, ché ogni cosa fanno per la vostra fine. *Per bisogno* [51] *promesso* […] […] ve lo dica, *e a lui gli
> farete …*; non bisogn[a] *…* [231] *il molto* […]. *Io ho …* […] *pare* […] a V. S. *… mi* daresse … dicono *mille*
> novelle […] […] … intendo da [10] [12] V. S. […] […] […] no; certissi[mo] da altri sarete avisato come ogni …
> in casa. … grandissimo danno … [10] … V. S. gli crede […] […] … […] mi pare si governo tutto … [40] ha scritto a
> [10] una lettera … […] da … hanno […] […] […] la Chiesa di Pisa per fa[r] dispetto […] a […] […] al popolo
> riputa[zio]ne … due? lettere … [40] … […] … cosa. … venuto messere Lorenzo da Castello … [10] … fatto molto
> gagliardo … matto … essendo in casa … due travestiti … detto … gl'imbasciadori lucchesi … fuori …

**English.** In the name of God, 16 January 1479. I, a trusted person, informed you of […]. This morning a [bull]
under lead was published in the Chancery, revoking all the privileges the Church had ever granted from Duke
Filippo to this day, to […] [30] […]; I could not learn more. I affirm that the process against you is very cruel,
pointing the cross at you […]. May God take their life [now?], for I believe they have the devil in them.

The fact is that Iacopo de' Rossi of Pistoia, who lives in the house of […], has told me many times that […] your
end […]; I have not yet been able to get anything out of his mouth: he is a very cunning man. [10] has told him he
can trust me as one of them. [ … ] from Borgo and another man from Pistoia called Cola came to me […] at [10/3]
o'clock; I called that Iacopo, and he ordered the death of [30], and shows that it is [his?] order against you […].
I will put [care?] and industry [into it], and if I see or learn anything certain, [I will come] in person. Keep
your eyes open, for it is needed: everything they do is for your end. […] [51] promised […] let him tell you […].
[Later, in clear with cipher words: news heard from [10] [12]; Your Lordship will be informed by others; very great
harm; [40] has written a letter to [10]; the Church of Pisa, to spite […], the people, reputation; messer Lorenzo da
Castello has come and has become very bold; two men in disguise; the Lucchese ambassadors; outside.]

## Notes on the reading

- "Duca Filippo": the privileges are those granted "dal duca Filippo in[f]ino a questo dì"; the clause is read as
  decoded and not interpreted further here.
- Code 30: the letter warns the recipients ("la fine vostra", "sopra a voi"); 30 is most likely Lorenzo de' Medici
  or one of the household, but the code is not identified from any source.
- Code 10: the sibling's gloss over the same numeral reads "Duca" followed by an illegible word (re-read at 6x on
  6 Nov 2026: perhaps "nostro"; "di Calabria" is not supported). Which duke is left open; none of the Medici key
  sheets of the period is this cipher (keysheets.md).
- OLDP / DLDP / EDP (five times) behave like a code group for a person (perhaps "il papa" or a cardinal); not read.
