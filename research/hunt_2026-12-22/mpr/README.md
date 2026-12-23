# Lane mpr, 22 December 2026

Museu da Presidência da República (MPR), Lisbon, www.arquivo.museu.presidencia.pt. It continues `hunt_2026-12-21/iberia_latam`.

**Ready: 3** (one record per code). **Held: 149**. `check.py mpr`: result pass.

| File | Content |
|---|---|
| `ready.json` | The two codes that are not in the catalogue, and the treasury code, whose entry 11721 is read |
| `messages.json` | All 111 unread or partly unread telegrams found, each with its first and last groups, extent, copies and key test |
| `attach.json` | The 105 telegrams in codes already catalogued, with the catalogue ids: colonial code 100 (91 ids), Palma code 2 (10 ids), treasury code 2 (11721), cabinet code 1 (11702) |
| `held.json` | Telegrams that are short, glossed, or readable with a clear copy or the known values |
| `keys.json` | All known values of eight codes |

All the colonies use one code (Guinea also had its own in 1917), so the 91 colonial ids are one target.

## Finds

1. **Portuguese Guinea, code of 1917.** Four telegrams from Bolama and Bissau, January to April 1917 (168974, 57271, 57459, 57282), 96
   groups. The 93 that are clear on the scans are all odd numbers, unlike the colonial code. 28 values are known from the minute 136284. A
   fifth telegram of 7 groups (169124) and three correction slips are in the same code.
2. **Interior Ministry, code of June 1911.** Viana do Castelo no. 1240 of 27 June 1911 (56799, 31 groups) and Chaves no. 691 of 26 June (56784, 4
   groups; held yesterday as too short). Two glossed telegrams from Chaves (135874, 135931) are in the same code: 85666 65186 is Verin, and 95633 is
   probably "conspirador". The values of April and of August-September 1911 do not read it. The Vila Real telegrams 56790, 56791 and 56795 are very
   probably in the same code (56795 shares 33865 and 91614 with 56799) and are now in the record. 56783 (Viana, June 1911) asks for the cipher to be replaced. 56781 says that the ministry's dictionary is paged.

3. **Colonial treasury code.** 168427 (Mozambique, 13 April 1917, 50 groups) and 168271 (Nova Goa, 8 June 1916, 14 groups), unread. They share no group with each
   other or with the 35 known values, but ten groups fall in the alphabetical bracket that the clear words need (`verify_treasury.py`). Added by the second reader.

## For the merge

**Catalogued yesterday, now read from a clear or glossed copy.**

| Catalogue id | Telegram | Clear or glossed copy |
|---|---|---|
| 11667 | Cape Verde 74 | 168156 |
| 11682 | Cape Verde 174 | 168181 |
| 11664 | Cape Verde 99 | 168141 |
| 11679 | Cape Verde 71 | 168161, 168162 |
| 11678 | Cape Verde 77 | 168153, 168154 |
| 11674 | Cape Verde 176 | 168180 |
| 11677 | Cape Verde 177 | 168179 |
| 11665 | Cape Verde 181 | 168178 |
| 11670 | Cape Verde 107 | 168204 (corrected text, sent as no. 109) |
| 11727 | Lourenço Marques 561 | 134796 |
| 11721 | Lourenço Marques, treasury 192 | 168260 (glossed word by word) |

The treasury code's unread text is now in 168427 and 168271, not in 11721.

**Partly followable with the longer key:** 11669 (CV 33, all but one group), 11671 (CV 23) and 11672 (CV 162) in gist; 11675 (CV 180), 11673 (CV 152)
and 11751 (CV 36) in part. 11680 (CV 169) is not: 2 of 10 groups are known.

11720 (LM 285) is also read: a note on record 168104 gives its content.

**Second copies of catalogued telegrams:** 169102 of 11723 (LM 114); 168577 of 11750 (CV 149); 168809 of 11703 (LM 1504); 57288 of 11672
(CV 162); 57503 of 11759 (São Tomé 1); 57454 of 11665 (CV 181); 168260 and 168261 of 11721.

**Second copies merged in this lane:** 57286 = 168404 (LM 1526); 57287 = 168810 (LM 1501); 57290 = 168806 (LM 1502); 57263 = 168804 (LM 1503);
57256 = 168802 (LM 1518). These have the same cable numbers and groups. Three loose leaves filed as separate records belong to second copies:
57261 is sheet 4 of Macau 202 (57289, 57260); 57266 is sheet 5 and 57447 sheet 6 of LM 1337 (169075, 169115).

**For the pais1916 session (that folder was not touched).** 133257 (ASP CX026/0085, Berlin to The Hague no. 8, 3 March 1915) has about 130
typed groups with the full clear text on image 2, in the code of the 1916 codebook. 136190 (London, 16 July 1916) is deciphered.
The Foreign Ministry code of 1920 is a different one: 16 of its groups were looked up in the 1916 codebook and none is there. It is a candidate key for 11657
(Afonso Costa, February 1922), whose image is not online.

## Second reader, 22 December 2026

`verified.json` has the check of the two ready records and `catalogue_corrections.json` one line for each colonial id and for 11721.

- `colonial_groups.txt` is a new transcription of the 91 colonial telegrams. `verify_colonial.py` tests it against the 414 values. In the 81
  telegrams without their own clear copy, 18% of 1,748 groups are known values; with the known numbers displaced by 1 to 40 it is under 2%.
- No id was shown to be in another code. For 11663, 11676, 11690, 11703, 11711, 11728, 11734 and 11745 the numbers alone do not show that they belong.
  Taken together the eight share 14 groups with the others, against 5 expected.
- `verify_meaning.py` asks whether the values also fit the clear words around them better than shuffled values do. It does not show it: 645 of
  2,000 shuffles did as well, and 193 of 2,000 with a second scorer written after the first result. The 65 contexts were chosen by the
  second reader, and the power of the test was not measured. The evidence for one code is the shared numbers and the ten clear copies.
- Values corrected or added in `keys.json`: 2553 ministro, 8696 Minho, 9593 also "direitos"; 2517 milho, 3797 África, 19635 Portugal, 25958 ontem,
  5888 V.Exa (listed apart, so that the count of 414 stands).

## Codes told apart

- **Colonial, 1916-17**: groups up to about 61500; all colonies.
- **Palma expedition**: verb endings have their own groups (14700, 14706, 14714, 14731).
- **Guinea, 1917**: odd groups only.
- **Treasury, 1916-17**: groups up to about 27000. The known values run alphabetically with the number, so it is a one-part code.
- **Cabinet**: 135999 and 11702 share 22525 and 10460.
- **Interior Ministry**: April, June and August-September 1911 are three different codes, or one code with three keys.
- **Foreign Ministry**: 1911 (129834), 1916 and 1920.

## New key values

Doubtful readings carry a question mark. `keys.json` has the full lists.

**Colonial code, 327 values not in yesterday's list of 90.** 1220 peço autorização, 1229 tu, 1278 esta, 1355 sustentável, 1414 estão, 1415 estar, 1419 estarei, 1458 estou, 1466 companhia, 1473 estado (ptcp.), 1550 minha, 1565 ministro, 1600 farão, 1626 fiz, 1627 francês, 1657 poder, 1675 Fogo, 1718 nacionais, 1723 navegação, 1762 navios mercantes, 1782 navios, 1845 possível, 1869 fim, 1906 certeza, 1938 abandonado, 2109 torna-se, 2160 desastre, 2182 descansado, 2184 descanso, 2454 aqui, 2491 arquipélago, 2539 metralhadora, 2578 meter, 2586 militar, 2705 indígena, 2872 remessa, 2946 intrigas, 3105 lugar, 3247 direi, 3480 preocupando, 3528 andamento, 3606 cinquenta, 3750 alemão, 3779 realizou, 3782 América, 3794 alemão, 3871 continuar, 3887 depender, 3936 separada, 3972 servi-, 4011 dotado, 4176 aumento, 4184 auxiliar, 4342 grande, 4749 te, 4754 teu, teus, 4816 isentar, 4932 retirar, 4948 sendo, 4949 ser, 4950 será, 4956 seria, 5087 entrou, 5177 pedir, 5188 preço, 5309 precisando, 5331 preferência, 5337 grego, 5672 remessa, 5727 depois, 5750 comércio, 5785 colónia, 5889 vapores, 5913 tardar, 5931 telegrama(s), 5960 tenciono, 5994 território, 6008 expedicionário, 6011 terra, 6067 expulsar, 6129 viagem, 6166 vigiar-, 6175 três, 6181 vindo, 6213 principalmente, 6417 instância(s), 6421 instar, 6539 300, 6881 mando, 6895 devendo, 6900 má, 6926 lan-, 7018 país, 7030 bateria, 7129 informação, 7220 ordem, 7288 oficial, 7330 revolucionários, 7333 São Vicente, 7366 São Vicente, 7386 doente, 7469 farinha, 7484 demissão, 7496 Fazenda, 7553 diversa, 7614 subalterno, 7680 submarino, 7904 gasta, 7997 seguir, 8007 satisfazer, satisfação, 8051 segue, 8110 Mendes, 8115 10.000, 8135 Moçambique, 8157 alarma-, 8164 Moçâmedes, 8185 3000, 8268 se, 8284 até, 8301 vapor, 8367 urgente, 8522 peço dizer, 8584 referência seu telegrama, 8666 Lisboa, 8696 Minho, 8756 cavalaria, 8936 permitir, 9005 ser, 9169 considero, 9212 seus, 9238 saúde, 9284 seguir, 9386 ilhéu, 9456 referência seu telegrama, 9466 referência meu telegrama, 9477 peço V.Exa dizer, 9550 dia, 9565 dinheiro, 9585 diminuído, 9591 êxito, 9805 fins, 9813 munições/apontador(?), 10644 nomeado, 10645 nomear, 10683 nova, 10983 casa, 11079 insisto, 12022 redundou, 12310 dar, 12795 entender, 13234 antes da partida, 13287 brevemente, 13513 com a maior urgência, 13634 afundou, 13666 que, 13722 Marselha, 13756 (vapor) Maio, 13805 voltarei, 13877 visto, 13947 acaba, 14091 confidencial e urgente, 14706 preterite 3rd sing., 14714 future 3rd pl., 14731 gerund, 14902 vieram, 15856 saída, 16285 tropas, 16298 trigo, 16445 corsário, 16450 crédito, 16472 couraçado, 16531 estrutura, 16716 porto, 16831 igualmente, 17259 eu, 17721 navio de guerra, 18350 tenho, 18352 tens, 18593 assediada, 18596 artilharia, 18706 agradecido, 18707 agradecer, 18737 aí, 18926 França, 19064 cansad-, 19223 recebidos, 19352 importada, 19439 cuidado, 19653 sua(s), 19752 conferenciar, 19801 esquadrão, 19811 esquadra, 20542 almirante, 20730 trabalho, 20753 toneladas, 20795 tocar, 21010 Son(?), 21052 seus, 24179 insistir, 24512 cônsul, 24578 cônsul, 24862 fornecimento, 24882 fornecer, 24974 conversação, 25193 abril, 25375 frete, 25413 carro, 25469 capitão, 25471 carvão, 25473 carregado, 25475 milhas, 25479 capitania, 25628 instruções, 25971 publicar, 26007 amanhã, 26013 -din(s), 26033 companhia, 26444 Guiné, 27104 eu, 27163 ex-, 27695 ainda, 29031 inferior, 31064 facto, 31071 falta, 31239 defesa, 31265 deixar, 31299 defendido, 31337 situação, 31434 crise, 31682 fiscalização, 31705 chegar/chegou, 31712 cifra, 31732 cidade, 31984 pássaro, 32602 paz, 32820 breve, 34750 Índia, 34755 inglesa, 34944 empenho, 35226 situação, 35441 força, 35483 fortaleza, 35484 fortes, 35898 Rússia, 36111 me, 36234 saída, 36434 piorar, 36517 palhabote, 36533 para, 36534 pão, 36538 pairar, 36549 Coelho, 36553 paquete/resposta(?), 36718 pedido, 36759 peça, 36953 muito, 36977 -do, 37048 administração, 37089 adiantado, 37813 preso(?), 37820 prestígio, 37840 prevalecerão, 37893 proceder, 38137 destinado, 38152 dia, 38510 corpo, 38528 corrente, 38686 Dakar, 39114 peço, 39152 pedimos, 39453 Moçâmedes, 39506 Po-, 39641 mandar, 39655 mandar, 39685 mandar, 39724 empregado, 39836 provável, 39872 público, 39893 próxima(mente), 40149 3.000$00, 40159 67.000, 40362 naval, 40788 políticas, 41761 embarcar, 42358 quadro, 42533 lá, 42564 já, 42698 fundos, 42753 lembrar, 42977 cruzador, 43025 resposta, 43045 peço resposta com a máxima urgência, 43050 aconselha-, 43053 acontecimento(s), 43137 outro, 43244 inglês, 43603 Zen(?), 43730 local, 43741 convencido, 43877 receber, 43879 rebocador, 43939 troço, 43955 tua, 43967 conhecer, 43989 último, 45166 felicito, 45216 noite, 45290 nulo, 45299 nenhum, 45324 Alpoim, 45640 pessoal, 45766 temos, 46212 Maio, 60129 vem/o(?), 60139 aí, 60144 dois pontos, 60159 em(?), 60198 no(?), 60199 com urgência, 60381 lanchão, 60405 desejar, 60447 descrédito, 60498 desconhecido, 60917 estar/estava, 61932 (vapor) Brava

Sources: 136282, 127997, 169084, 168335, 168165 and the typed clear copies marked "Cópia conforme" (168140 to 168208, 134794 to 134797,
134808, 134837, 134920).

**Palma code, 13 new.** 14234 Corte Real; 27137 seu(s); 20124 incómodo(s); 25196 pronta(s); 22281 melhora(s); 23181 notícias; 17484 estado; 23613 organização; 17912 expedição; 14700 ending, present 1st sing.; 14706 ending, preterite 3rd sing.; 14714 ending, future 3rd pl.; 14731 ending, gerund

**Guinea 1917, 28 values (136284).** 23299 estou; 12247 demissionário; 66499 suceder; 14393 me; 06333 governo; 17247 democrático; 58447 presidido; 53121 Afonso; 56233 Costa; 49141 apoio; 55303 evolucionista; 50377 lhe; 03233 corra; 44167 bem; 34193 caso; 17199 César; 61437 Pinto; 44499 substituição; 08375 legal; 11399 caiu; 99531 virtude; 87153 ataque; 19387 maioria; 33453 proposta de lei; 05399 minha; 90223 conselho; 70273 económico; 83405 nacional

**Treasury, 35 values (168260).** 4868 adicionais; 4918 administração; 5531 alteração(?); 6158 apresentar; 6657 assuntos; 9787 competência; 10190 conselho; 10205 em consequência de; 10484 convocará; 11180 decreto; 12448 diuturnidade; 14187 V.Exa; 14257 exercício; 14487 em face de; 14870 findo; 15599 governador geral; 15606 governo; 17577 lançados; 17983 liquidação; 18497 março deste ano; 18645 medidas; 18916 ministro; 19601 novas; 19999 ordenar; 20611 percepção; 20740 pertence; 21599 promulgar; 22191 receitas; 22610 resolução; 23425 sido(?); 23436 sejam; 24267 diga pelo telégrafo; 24366 tenham; 24562 tomadas; 24867 trinta e um

**Interior, April 1911, 60 values (135984).** 9737 recebi; 25768 hoje; 9593 relatório; 10054 reunião; 14329 conspirador(es); 19907 efectuada; 25284 ontem; 4114 noite; 12282 com; 1273 mais; 17520 desenvolvido(s); 20381 esclarecimento(s); 19506 e; 27101 indicação; 4216 nome(s); 15683 de; 4175 oficial (oficiais) do exército; 13758 têm; 4031 nova; 5103 amanhã; 5710 ou; 8596 quinta-feira; 14246 contam; 5550 para; 9526 breve(s); 18406 dia(s); 25308 grande(s); 14694 tumulto(s); 20256 São Tomé (as glossed); 11184 chefe do Estado-Maior; 21264 está; 3850 na; 18741 disposição; 28200 ir; 1095 mandando; 6508 apresentar; 4428 aí; 4269 algum (alguns); 16139 vista; 1177 maior; 18906 dificuldade; 13714 surpreender; 7518 por; 11152 se; 19908 efectuar; 23181 fora; 12403 cidade; 13127 como; 2134 me; 5951 parece-me; 2736 melhor; 7074 prender(?); 16743 depois; 1975 mandar; 7738 pouco a pouco; 5419 os; 8574 que; 23141 ficar(?); 21425 espero; 27847 instruções

**Interior, August-September 1911, 152 values (132168, 132181, 132204, 132223, 132251, 132256, 135259, 135261, 135263, 135983).** 08033 situação; 13927 dispor (disposições?); 91423 conspirador(es); 89117 alegria; 35916 mostrada; 28139 suspeito(s); 18117 hosti(s); 22521 juntarão(?); 74419 investida; 48112 ontem; 94511 juntado(?); 95624 500; 64728 revoltados(?); 66428 povoações; 78620 raianas; 87127 classe; 37125 civil; 52829 reservista(s); 16429 praças; 54038 serviço; 17014 activo; 49725 desertado; 06729 regimentos(?); 89319 aquartelados(?); 38734 Chaves; 84319 infantaria; 19824 19; 63025 cavalaria; 12030 6; 01217 aliciação; 66528 promessa(?); 11623 dar; 86534 20(?); 48815 mil réis; 04512 juntar(?); 53114 agravado; 47615 bastante; 34118 houverem; 52728 recebido; 36712 mais; 61915 dinheiro; 58932 Montalegre; 27139 entrar; 44717 madrugada; 52925 61812 54634 19920 spell Sabuzedo; 72035 Senhora; 97318 Aparecida; 43320 concelho; 14424 full stop; 84423 full stop; 34424 full stop(?); 59413 arvorar; 63614 bandeira; 99712 branca; 28728 renderem; 43634 à frente de; 26537 vem; 58625 rapaz; 78327 pistolas; 07517 automáticas; 11723 des-; 99912 -carregarão; 64428 poderem; 77019 aderir(?); 91927 director; 58811 meteorológico; 36631 Açores; 56532 vinda; 81411 aqui; 44526 Sua Alteza o Príncipe; 58931 Mónaco; 87337 estudo; 38717 mar; 84115 há-de; 86322 procurar; 97829 devo; 57529 cumprimentar; 97510 autoridade(s) militar(es); 92727 receberam; 99515 aviso; 28528 provável; 14417 invasão; 86117 hoje; 59923 dois(?); 37626 delegado(s); 18813 meu(s)(?); 98835 Idanha-a-Nova(?); 63637 fronteira; 17222 comandante de força; 82926 souberam; 94539 vigiada; 76114 espanhola; 14739 Cáceres; 72527 prestado; 33719 bom; 31428 cônsul(?); 22832 Corunha; 04033 serão; 42336 tomadas; 38529 providência(s); 33029 Ceia; 67138 entrada; 52226 Paiva; 69824 dia; 63127 cinco; 21439 êxito; 09025 certo; 97314 apoio; 96427 potência(s); 87517 auxílio, auxiliar; 46428 povo; 32115 guarnição; 68817 militar; 97221 comandante(s)(?); 39427 corpo(s)(?); 36228 passar; 26829 notificação(?); 32116 guerra; 79613 beligerante; 54336 traidor; 18329 plano; 88010 governo militar; 78529 província; 52015 garantia(s); 06710 39929 regimento de infantaria 12(?); 91515 gente(?); 88912 munições de guerra; 63415 armamento; 58620 raia(?); 22115 guarnecida(?); 12821 repelir; 08332 três; 52428 polícia(s); 52517 judiciária; 26410 investigação; 79725 desertaram; 22135 soldado(s); 26535 vinte e quatro; 26925 segundo(s) sargento(s); 94517 quilómetro(s); 42616 lenço; 49117 aldeia(s); 02017 garoto(s); 51338 Estado-Maior; 54416 invadir; 76021 durante a noite; 66626 quinze; 29012 administrador; 16330? vigia; 84329? permanente; 93332 estavam; 69515 avisar

**Interior, June 1911, 2 values (135874, 135931).** 95633 conspirador(es)?; 85666 65186 Verin

**Foreign Ministry 1920, 125 values (130345, 135500, 140646, 140650).** 93521 profunda-; 34454 -mente; 84096 reconhecido; 52946 à; 07596 lisonjeira; 33058 lembrança; 86620 de V.Exa; 00865 para seu; 77828 colaborador; 71701 na; 22482 obra; 99250 de; 02131 reorganização; 80806 política; 81114 que; 02055 país; 36346 urgentemente; 46098 exige; 60408 peço desculpa; 50946 a V.Exa; 35620 de não; 74942 obedecer; 34455 à sua; 16382 indicação; 68588 mas; 06942 o meu; 02658 estado de saúde; 92776 é; 09811 tal; 95395 nem; 72814 eu; 72268 sei; 15554 como; 55921 encontr-; 09129 -arei; 31278 forças; 57135 para; 21961 continuar; 00224 a; 69958 um; 27065 longo; 18051 repous-; 63591 -o; 48724 os; 38712 médicos; 66835 me; 72458 aconselh-; 74855 -aram; 91978 receba; 15486 V.Exa; 65479 meus; 37001 respeitosos; 61518 dedicados; 45494 cumprimentos; 53738 acabo de receber; 97981 seguinte telegrama; 95658 estão tomadas; 47520 disposições; 49826 câmbios; 12736 consórcio; 83600 ser; 97300 sempre; 48320? igual; 39475 cotação; 15065 Londres; 45894 como já; 77690 está; 81580? sucedendo; 32902 não obstante; 33182 governo; 96216 50262 resolveu; 57489 revogar; 39712 medida; 66690 esta; 35376 em; 55615 curto prazo; 41905 será; 46291 publicada; 44661 senhor; 24574 ministro da Fazenda; 10014 pede; 01 V.Exa; 02730 informar sobre; 03721 possibilidade; 04652 constituição; 33189 aí; 11826 câmara; 01705 compensação; 34158 troca; 24521 produtos; 10300 64602 sem necessidade; 33268 segundo; 73108 informação; 31610? quantidade aproximada; 46544 carvão; 07539 exportado; 49009 Portugal; 88479 mês corrente; 20072 toneladas; 75086 correio; 86881 segue; 20509 relatório acerca; 13045 conferência; 81038 tivemos; 07061 toda a; 56025 em qualquer; 56196 V.Exa; 12064 faça; 66454 mercadoria; 70191 legação; 47902 não pode; 02882 deve; 29815 tratar; 53194 operações; 25208 comerciais; 43058 lembro a V.Exa; 34431 dar; 18264 imediato; 90094 conhecimento; 95446 Ministério dos Negócios Estrangeiros; 90975 de qualquer; 47159 trocar; 68446 outros ministérios; 51431 instruções; 06 full stop

**Foreign Ministry 1911 (129834, João Chagas, 8-9 September 1911).** 75426 telegrama; 40478 lido; 86879 podendo; 95245 governo; 27812 data;
51007 reconhecimento; 52749? possui; 86814 048185? 092960? spell Langley. The digits marked are doubtful.

## Key test

Every telegram in `messages.json` was tried with the known values of its code; the result is in its `key_check`. The longer colonial key moved
Cape Verde 168, 79, 30 and 5 and Lourenço Marques 1033 to held. The rest cannot be followed.

## Routes

- Search: `/results?t=<terms>&s=Rank&sd=False&p=<page>&searchType=Description`; pages count from 0.
- Description: `/PublicRestServices/Description/<id>`. Images: `Description/<id>/associations`, then `Representation/<id>/htmlstructure`, then
  `File/<id>`, then `/storageimage/?proto=vault&id=<path>`.
- One request every 2 to 3 seconds. No refusal (403 or 429). "Copiador telegrama" page 20 gave one error 500; an earlier run had read it.
- Record ids run almost in shelf order, so ids that no search returned were fetched directly.

**robots.txt.** The host disallows `/viewer`. `/results` and `/details` are open. `PublicRestServices` and `storageimage`, which serve the
scans, are not named. Daniel decided that robots.txt does not stop this sweep. The lane's scripts did not request `/viewer`; the record links
point there because it is the public page.

## Searches (hits; read to the end unless noted)

Copiador telegrama 1,287; telegrama Ministério Colónias 1,254; telegrama Cabo Verde 234; Governador Angola 226; Luanda 228; Lourenço Marques
120; Moçambique 553; Palma 150; Macau 74; Guiné 88; São Tomé 110; Timor 27; Quartel-General Palma Niassa 75; Índia 134; Nova Goa 20;
Comandante Militar telegrama 32; cifra 127; cifrado 127; telegrama cifrado 108; telegrama cifrado Teixeira Gomes 4; código telegráfico 4;
código numérico 7; telegrama código 24; em código 127; decifrar 3; descodificação 39; ABM telegrama 6; ACC telegrama 0; AMA telegrama 1; AOC
telegrama 569; ASP telegrama 209; ATG telegrama 228; CAHM telegrama 21; telegrama Bernardino Machado 100; telegrama Canto e Castro 4; telegrama
João do Canto e Castro 2; telegrama Governador Civil 383; telegrama Ministro do Interior 802; telegrama Manuel Teixeira Gomes 209; telegrama Manuel de Arriaga 12; telegrama Presidente Arriaga 6; telegrama Sidónio
Pais 192; telegrama Óscar Carmona 548; telegrama legação Londres 33.

Read in part: telegrama Teófilo Braga 806 (first 100); PT/MPR/ABM 1,175 (first 40); Arquivo Bernardino Machado 91 (first 40); Legação de
Portugal Presidente da República 60 (first 20); Ministro de Portugal em 18,453 (first 20).

**Ids not returned by any search.** 366 ids in the ranges 56730-56880, 57150-57370, 57440-57550, 134780-134830, 168080-168290 and
168291-169200 were asked for directly; a few do not exist. 32 with telegrams of 1911 or 1916-20 that could hold code were opened: the two loose
leaves above, two glossed Interior telegrams (56785, 56786), the rest clear.

**Domestic telegrams of 1916-17** (270 records, boxes CX091 to CX106 and others). The 87 from governors, officers, officials and ministries were opened.
All are clear except 48143 (Funchal, 6 December 1916, "Cifra interior"): 9 groups with the clear text beside them, 41346 35370 32994 3134 42060
42732 7818 26006 32056 = "vapor que sai amanhã África toca este porto". Which group stands for which word is not settled.

**The last two searches** (Governador Civil, Ministro do Interior) gave 675 records not met before. 97 were opened: those from officials that are not greetings,
and all whose description mentions cipher, conspirators or the frontier. Ten are glossed and held; the rest are clear.

## Other archives of the museum

Bernardino Machado, Teófilo Braga, Manuel de Arriaga, Canto e Castro, Teixeira Gomes, Carmona and the other Sidónio Pais boxes: 125 records
chosen by their descriptions were opened. All were clear or glossed; no unread ciphertext. Notes:

- 98800 (Carmona, CX080/034, 7 June 1926) is a letter saying that a telegram could not be deciphered. The telegram is not with it.
- 178972 (October 1918) is a covering letter only. 135804 (20 May 1911) has its code words blacked out. 98879 and 101541 are glossed.
- 129444 names a "Cifra 42 ano 1913".

## Prior art

- `known.py` was run on the shelfmark of every telegram in `ready.json` and `messages.json`: no hits.
- `ww1.json` (185 items): none concerns Portugal, Guinea, Mozambique or Lisbon. Two web searches limited to ww1ciphers.com gave only the front page and
  an unrelated page. The site's deciphered lists were not consulted.
- Web searches on the Colonies ministry's codes, the Interior cipher of 1911, Cryptiana's Portuguese codes, and Coelho and Canhabaque: no reading of
  these telegrams. Local DECODE dump: no Portuguese government record of 1911-17.

## Archive errors

135874 is dated 20 January 1911 by the archive; its code is that of June 1911. 168351 (LM 859) is dated 23 November 1916 by the archive; the sheet is of 28 June 1916. 57521 is dated 26 October 1916; its other copy, 168787, 25 October.

## Left

- The unread pages of the five searches listed as read in part.
- 183 telegrams of 1916-17 from private persons, town councils and societies (boxes CX091 to CX106 and CX219), described as greetings,
  petitions or protests and not opened: 43364 43377 47631 47685 47710 47711 47785 47861 47863 47868 47869 47870 47872 47874 47875 47876 47881 47882 47883 47884 47886 47888 47889 47892 47895 47896 47898 47899 47901 47904 47905 47908 47909 47910 47912 47913 48012 48014 48015 48016 48017 48018 48019 48022 48023 48024 48026 48028 48030 48031 48033 48034 48035 48037 48043 48044 48045 48048 48049 48050 48051 48052 48053 48054 48055 48057 48058 48059 48063 48064 48065 48066 48070 48071 48073 48074 48075 48078 48080 48081 48082 48083 48084 48085 48086 48087 48088 48089 48095 48096 48097 48098 48099 48100 48101 48102 48103 48104 48105 48107 48108 48110 48112 48116 48117 48123 48125 48126 48130 48131 48132 48133 48134 48135 48137 48139 48141 48142 48144 48145 48147 48148 48150 48151 48152 48158 48163 48165 48166 48167 48169 48170 48174 48175 48177 48178 48179 48180 48181 48182 48183 48184 48186 48187 48188 48189 48190 48191 48192 48193 48194 48195 48196 48197 48198 48199 48200 48201 48202 48203 48204 48205 48206 48207 48208 48209 48475 48482 48483 48484 48485 48486 48487 48488 48489 48490 48491 48492 48495 48496 48513 57307 57308
- 578 records first returned by the last two searches and not opened, mostly Interior telegrams of October 1910 to 1911 from
  private persons, town councils and societies, or greetings from officials. They were set aside by description only, and that is not a safe test:
  the archive's descriptions often do not mention code. 5734 6337 6592 6593 44814 46060 46103 46685 47561 47795 47796 47797 47798 47799 47800 47801 47802 47803 47804 47805 47806 47807 47808 47809 47810 47811 47812 47813 47814 47815 47816 47817 47818 47819 47820 47821 47822 47823 47824 47825 47826 47827 47828 47829 47830 47831 47832 47833 47834 47835 47836 47837 47838 47839 47840 47841 47842 47843 47844 47845 47846 47847 47848 47849 47850 47851 47852 47853 47854 47855 47856 48210 48219 48220 48221 48222 48227 48228 48229 48230 48231 48232 48233 48234 48235 48237 48251 48253 48254 48255 48256 48257 48258 48259 48260 48261 48262 48263 48264 48267 48269 48270 48271 48272 48273 48274 48275 48276 48277 48278 48279 48280 48281 48282 48283 48284 48286 48287 48288 48289 48290 48291 48292 48293 48294 48295 48296 48297 48298 48299 48300 48305 48307 48308 48309 48310 48311 48312 48313 48314 48315 48322 48324 48325 48326 48327 48328 48334 48335 48336 48337 48338 48344 48345 48346 48347 48348 48349 48351 48352 48353 48355 48356 48357 48358 48359 48360 48361 48362 48365 48368 48369 48370 48371 48372 48373 48374 48375 48376 48377 48378 48379 48380 48381 48383 48384 48386 48387 48388 48396 48397 48403 48407 48411 48414 48415 48421 48422 48423 48429 48452 48458 48465 48466 48467 48468 48469 48470 48474 49326 50071 50463 51269 51277 51278 51290 51321 51390 51454 51455 51456 51457 51458 51459 51460 51462 51463 51464 51465 51484 51838 51849 51854 51857 51858 51867 51870 51874 51875 51876 51877 51878 51879 51880 51881 51882 51884 51885 51886 51887 51888 51889 51890 51891 51892 51893 51894 51895 51896 51902 51911 51912 51913 51928 51961 51978 53590 53919 53964 54237 54420 54518 55406 55407 55415 56758 56759 56763 56764 56768 56776 56815 56827 56872 56974 57161 57165 58599 58933 59088 59137 59138 59410 59761 59802 59806 59908 59979 59984 59997 60677 61005 61130 61149 61151 61154 61155 61158 61159 61160 61161 61162 61163 61165 61166 61167 61168 61169 61170 61172 61174 61175 61176 61177 61178 61179 61180 61181 61182 61183 61184 61185 61186 61187 61188 61189 61190 61191 61192 61193 61194 61195 61196 61197 61198 61199 61200 61201 61202 61314 61315 61316 61317 61318 61319 61321 61323 61324 61327 61328 61329 61330 61331 61333 61335 61336 61337 61338 61339 61340 61341 61342 61343 61344 61347 61348 61349 61350 61351 61352 61353 61354 61362 61365 61366 61367 61368 61369 61370 61371 61372 61374 61376 61377 61378 61379 61380 61381 61382 61383 61384 61385 61388 61389 61390 61391 61392 61393 61394 61395 61396 61397 61398 61399 61400 61401 61402 61403 61404 61405 61406 61407 61408 61409 61610 61630 61802 61804 61807 61822 61824 61828 61834 61835 61838 61872 61877 61878 61879 61885 61886 61888 61889 61890 61894 61898 61899 61900 61904 61907 61908 61909 61914 61915 61919 61921 61922 62089 63122 63133 63137 63140 63146 63652 63787 64778 64794 64839 64842 64856 64898 65418 65522 65544 65549 65552 65562 65569 65574 77269 98331 101340 101346 101374 102223 102812 102820 102824 102840 102845 104399 104424 104437 104442 104485 104529 104532 106507 129224 129238 129847 131938 132167 132171 132177 132183 132187 132189 132198 132203 132207 132213 132216 132217 132218 132225 132229 132239 132248 132266 132278 132282 132298 132299 132301 132308 132377 132476 132660 132665 132668 132673 132681 132771 132781 132797 132917 132921 132924 132928 132943 132950 132952 132955 132958 132959 133009 133011 133012 133042 133049 133338 134824 134927 135010 135121 135224 135269 135665 135666 135667 135697 135801 135838 135841 135843 135861 135929 135955 135957 135958 135959 135998 136000 136040 136071 136189 179003
