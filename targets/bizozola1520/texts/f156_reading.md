# Ambrogio Bizozola to Maximilian Sforza, Bologna, 4 November 1529 (BnF fr. 3034 ff. 156r-157v): reading

Rests on: the sign transcription `codes.txt` (all 66 lines, second pass at double scale) and Lasry's key as extended
here (`decode.py`, output `reading_raw.txt`). This file is the word-divided reading of that output, written for the v3
verification (23 Oct 2026). Rules:

- The key's own homophones are resolved by sense: the sign ʒ is a and u/v ("aolte" volte, "dacato" ducato, "qaesta"
  questa), the long s is f and s ("configlio" consiglio, "sare" fare). These are the figure's own values.
- Where the sense needs a letter the figure does not have (the tall cross p where e is wanted, "crpdo" credo; the
  small cross is e only in the postscript, where it is read e), the word is marked [?word]: the tall/small cross is a
  look-alike pair, so these words rest on the alternate.
- The writer's spelling is kept as the figures give it (soui, nigoci, regonamento, Mantuda, duco, maiota, Cessero =
  Cesare, the Emperor); it is not modernised.
- The stretches listed in `doubtful.txt` are [...]; words the figures give but that do not resolve are [word] (a
  hole); [x] around letters the sense needs and nothing carries.
- The postscript (249_ps1-2, written on f. 157v beside the text) is placed at the end.
- [x] (added 1 Dec 2026) also marks letters the reading gives where the key gives other letters or none, or beside a
  sign the reading leaves out (python docs/_replay.py bizozola1520 lists each against the key; [...], [word] and
  [?word] are as above). No letter of the reading was changed.

## Reading

Per le e mie ultime di Cremona e [t farbar], e de qui averete intese molte cose. Dico de le acione de misere
[?Iulio], como sono passato li soui nigoci con lo imperatore, et che molte volte si e miso ognia cosa in rotta.

Qua o saputo per uno omo degno degno di fede, che per per questi [roturi], che il consiglio del imperatore piu volte
anno fatti di grandi discorc[i] sopra il ducato di Milano, dicendo che il duca Francesco negociava [...] a uno altro.
[?Discorendo] disseno de fare molte parte dil stato: al duca di Savoia, al marcheso di Monferrato, al marcheso di
Mantuda, al duca di Ferrara, et Milano al duca Alisandro. In questo regonamento dise l'arciapescho [luo] di Baro:
meglio io seria darlo al duca [?Maximiliano], che di [?ragione] li vene. Uno altro di[ss]e: [?credo] certo, se questo si
fasesse, che il duca Francesco hi a [contentrare] che il fratello l'avesse. Anno altro [?risposto], che meglio sarebe
[avarne] partita con Franza; et feceno fino al parlare in questa ultima [...] a scritto al papa che pensi [f]are altro
duco di Milano che il duc[a] Francesco.

Cessero questa sera e gionto a la Certosa, che e [ea] uno miglio da questo terra; domane sara l'intrata. Nondmeno ogi
li e andato incontra tutti li cardinali et ambassatori, quello di Venecia et de Milano; ano parlato [a] sua maiota
coss[i] a cavallo.

Per Dio gracia u[n]a altra volta si e ataca[...] pratica di mi misere Iulio, et se negociara insime con Veniciani. Si
sepera molto che la cosa de[...] in bene. Io sto qua a aspetara s'el duca avera a venire qu[a] o no.

O trovato misere Alesandro Atavante et il Lobino, [qal] sa il spenditore del reverendisimo Triultio. Sin e atanto
abia vostri [ri] aviso, o so[?] pato per vis de misere [sifione], che con ci ando la cosa di misere Iulio se li dara
[mali ere], et creso sera [qaella] dongari, et che subto voi a iaverete il capello roso. O fato intendere al Atavante
in decorse fa fatto per il consiglio de Cessero per o se la mala sorte volesse che la cosa di misere [?Iulio] non
reassi[o]e in bene, et che vasse in potere dil papa, de elelere altri vogli tenirne qualche preposto con misere
Iacobo Salviati, che quando la cossa no reuose con misere Iulio, voglia parlare al papa per voi; et che se la cossa
annesse a rea sire, che li prometta deca mili scuti di intrata l'anno [...] [e] ne altro.

Bologna, q[u]atro del [...] novembre.

Postscript: Sono molti giorni non o vostre litere, avere il recepto di questa [fte].
