# R16 — the nuncio in Paris (Ragazzoni, bishop of Bergamo) to Rome, 7 March 1586: reading

Rests on: the figures of ASV Segr. Stato Francia 18/2, f. 206r-v (DECODE R16, images I95-I96) under the Ragazzoni key
as Meister (1906) printed it, p. 324-325 no. 2 — the letter alphabet Lasry reconstructed (D3105) and the **whole
nomenclator**, read from the DECODE record's own attachment D3195 (the Meister pages), which no earlier session had
opened. Decode: `R16_decode_b24.txt` (`research/reading_audit/b24_bg_decode.py`, beam search with the it-cinquecento
model) on TimB's transcription with 16 labels corrected on the images (`R16_corrections.tsv`,
`R16_transcription_corrected.txt`). Code 29 is "et" (Meister), not "che"; 26 with the hook is "che, chi". Nomenclator
names are given as the key words (70 "Ambasciatore di" + 18 "Duca di Ferrara"). Words are divided and v written for
the key's u|v where Italian has a consonant; the clerk's spelling (single consonants, "aleenatione") is kept. No
contemporary decipherment survives on the record; the clear covering letter of the same day (D984-D987, "con cifra
duplicata") does not repeat the cipher. `[?word]` = partly carried, `[…]` = unread.
`[x]` (added 1 Dec 2026) = a letter beside a word of the key that the reading leaves out: `Ambasciator[e]` where code 70
gives "Ambasciatore di" (`python docs/_replay.py bergamo1585` lists each against the key).

## Reading

7. di Marzo 1586. H: di Fr.

Hogi il Duca di Guisa mi ha mandato a dire per questi Ambasciatore di Duca di Ferrara che egli hora tiene per fermo che
il Re Christianissimo deba fare la pace con gli Heretici come prima havera riscoso quanti si deve vendere per la bola,
ma che eso Duca di Guisa non vi aconsentira mai, et che ha anco scrito quelli che vole rispondere al Re Christianissimo
se gli fara moto di quanti, et l'ha fato vedere ad eso Ambasciator[e]; sogiongendo eso Ambasciator[e] che quelli che era
scrito conteneva in sustanza che eso Duca di Guisa non poteva ne voleva aconsentire a deta pace. Che il Re
Christianissimo habia pur questi pensiero conprendo al presente essere creduto anco da altri et masime da questi
prelati dela congreg. Mi viene apreso hora riferito da personagio di molta autorita havere inteso da un gentilhuomo
che, ragionando eso gentilhuomo ultimamente con eso Duca di Guisa di questi guerra, e venuto a dir ad eso Duca di Guisa
che egli si potrebe contentar che la pace si facese quando se gli dese Metz et una buona soma di denari, et che eso
Duca di Guisa rispose che piacese a Dio che cosi si facese. Intendo anco che alcuni piu intrinsechi di eso Duca di
Guisa hano acenato asai chiaramente il medesimo in certi discorsi con persone di conto, sogiongendo che con li denari
che ricevesero hora potrebero poi prepararsi a nuova impresa bisognando. Non manca chi crede, anzi cosi quasi e
l'opinione conmune, che seben il Re Christianissimo mostra verso eso Duca di Guisa ogni segno di confidenza et
amorevoleza, nondimeno il cuore di Sua Maesta non corispondere al estrinseco; et pare che deto Duca di Guisa anco eso
sia di questi parere, et per questi cagione principalmente si [?e] per partirsi di qui molto presto, et senza
risolutione del modo per resistere a gente di Germania [?ocorendo] il bisogno. Non solo questi dela congreg. del
clero, ma ancora gl'altri eclesiastici dela cita vedo che restano molto mal contenti dela concesione dela bole per
[?l'aleenatione] nela maniera come sta, si come mostrano che non si dolerebero se fose stata [?fata] solamente per la
prima vendita. Et di nuovo ho inteso che deta congreg. inclina ad apelarsi ad [?futurum] concilium, se vedera di non
potere otenere quelli che hora tenta; ne [?vedo] che esa congreg. habia molta speranza di essere esaudita da Nostro
Signore havendo ricorso a Sua Santita, sebene io non manco di farli animo in cio, et mi oferisco di mandar le lettere
sue fate anco nela mia cifra. […]

## Notes

- `[?e]` (l.40: 47 05 4? = "si e"), `[?ocorendo]` (l.43, 67 with a hooked 7), `[?l'aleenatione]` (l.47, 15 written
  like 18), `[?fata]` (l.50, 57 written like 87), `[?vedo]` (l.55, as l.43): the reading takes the look-alike; the
  alternative gives no word.
- `[?futurum]`: "futu" + a dotted 3 and 9 (l.53), an abbreviation the key does not list.
- `[…]`: the last eleven digits of 206v ("8 6 9 4 3 8 5 3 5 9 6 4", before the signature flourish) give no word.
- "per questi Ambasciatore di Duca di Ferrara" (70 + 18): the Ferrarese ambassador in Paris. "Heretici" is the dotted
  34; "denari" 84+; "Sua Maesta" and "Sua Santita" the stroked 24/14 (DECODE "2+"); "mente", "pace", "non", "lettere"
  the struck 80/90/20/30.
