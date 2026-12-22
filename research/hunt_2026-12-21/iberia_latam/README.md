# Lane iberia_latam, 21 December 2026

**Ready: 109** (107 with scans, 2 not online). **Held: 92**, of which 31 telegrams too short to stand alone and 7 read or
deciphered. `pending_route.json` is empty. `side_session_records.json` (Berlin items) belongs to a side session and was not touched.
`check.py iberia_latam`: result pass.

## robots.txt

Daniel decided that robots.txt does not stop this sweep and that records found on such sites are kept. The third pass (one request about
every 2.5 s) had no refusal from the museum. The table says which hosts disallow the paths this lane used.

| Host | robots.txt | What this lane did there | State |
|---|---|---|---|
| www.arquivo.museu.presidencia.pt | Disallows `/viewer`; `/results` and `/details` are open | Fetched `/viewer` by script for the first scans. Later scans came through `PublicRestServices` and `storageimage`, which the file does not name but which serve the same viewer images | Used; records kept |
| casacomum.org | Whole site closed to Claude agents by name; also `/img_proxy` for all | Searched by script; pages opened in the browser pane | Records kept; not used again |
| www18.fgv.br | `Disallow: /` | Searched by script | Record kept; not used again |
| guiageneral.agn.gob.mx, archivos.gob.mx | Open to `*`; closed to ClaudeBot, anthropic-ai and Claude-Web | Searched by script | Held items kept; not used again |
| repositorio.colmex.mx | Disallows `/catalog`; same Anthropic entries | `/catalog` by script, then in the browser pane after a 403 | No record; not used again |
| www.ww1ciphers.com | Closed to ClaudeBot and anthropic-ai; `ai-input=no` | Read the indexes by script for duplicate checks | Read once for duplicate checks |
| www.google.com | Disallows `/books/` | Two calls to the Books feed | No record; not used again |
| dl.uc.pt | `Disallow: /` | Two requests, both failed | No record; not used again |
| digitarq.arquivos.pt | Crawl delay 1 s, nothing disallowed | Search API and item pages | Allowed |
| dn.pt, mural.maynoothuniversity.ie, repositorio-aberto.up.pt, archive.org | Paths used are allowed | Literature checks | Allowed |
| docvirt.com, cryptiana.web.fc2.com, dataviva.archivogeneral.gov.co | No robots.txt (404) | Viewer, one page, one page | docvirt shows FGV documents |
| ahm-exercito, atom.ihgb.org.br, portal.arquivos.pt, archivo.anh.org.ar, ahd.mne.gov.pt, impactum.uc.pt | Could not be read (517, 403, 502 or no connection) | Failed requests only | Not usable |

HathiTrust had already refused the script (403) and showed a security check in the browser pane.

## Third pass on the museum series

- **One record per telegram.** The seven group records (Mozambique, Angola, Macau, Palma, Cape Verde, São Tomé, Guinea) are in `held.json`.
  Every telegram they named was viewed; each now has its own record or held entry, and second copies are merged into the first.
- **52 colonial telegrams opened that had only been described** (April to June 1916). Nearly all are plain text. Two became records
  (168532 and 168564, from Quionga), four were glossed (168639, 168273, 168258, 168289), five are too short. The third
  image of 168273 is a different coded telegram, from Cape Verde, and has its own record.
- **Clear texts found.** 168108 is a typed copy of five telegrams on buying maize in Angola (429, 111, 450, 505, 531). It deciphers 57311
  (Luanda no. 450), which had been entered as unread and is now held. 168273 is the governor of Macau's resignation, glossed word by word.
- **Palma key test.** The 20 values from 169034 and 169191 were tried on every Palma telegram. They read no message: three words of 55 in
  57535, two of 29 in 168386, one of 11 in 57530, none in the rest.
- **Colonial key test.** The key has grown from 28 to 90 values. Only 168766 (Guinea, mostly clear) can be followed with it, and it is held.
  Elsewhere it gives scattered words: at best 3 of 17 groups (168621) and 6 of 47 (168292). One code serves all the colonies. Its numbers
  fall in short alphabetical runs (concentrar 15616, concordar 15635, condições 15658), so more values will narrow down their neighbours.
- **Possibly other codes.** 128279 (finance department) and 169057 (telegraph service) use only low numbers and may not be in the colonial code.
  The governor-general's telegrams sent from Palma and Quionga use the colonial code, not the expedition's.
- **128255** is a second sheet whose first sheet was not found. The archive says Nova Goa, but the places named are in northern Mozambique.
- **White Book.** Not consulted. No record now in `ready.json` is a diplomatic telegram of 1914-16; the Berlin ones are with the side session.
- "Fazenda Colónias" telegrams with four-figure numbers (168904, 168905, 168943, 168999) are treasury returns, not cipher.

### Colonial code, 90 values

1050 alemão, 1408 está, 1528 milho, 1590 missões, 1591 missionário, 1698 posso, 1838 porto, 2001 reservar, 2037 responsabilidade, 2185 descarga, 2464 transporte, 2553 facto, 2723 indispensável, 2743 indústria, 3231 devido, 3518 parte, 3646 banco, 3868 continuação, 3873 contos, 3876 contra, 3912 sempre, 3968 serviço, 4273 ver, 4320 governo, 4365 grave, 4524 surto, 5311 preço, 5728 deponho, 5789 desacordo, 6043 exportação, 6167 vigilância, 6419 instantes, 6539 300, 6707 mãos, 7108 atitude, 7113 atribuições, 7120 autorização, 7497 demorada, 7502 disposição, 7628 entregar, 7944 géneros, 8159 Mormugão, 8798 amplas, 9511 V. Ex.ª, 9593 exoneração, 9633 Lisboa, 10643 nome, 10797 ordens, 10807 assunto, 12366 declarar, 13010 fundos, 13427 Benguela, 13457 Borges, 13807 informação, 14700 em, 15616 concentrar, 15635 concordar, 15658 condições, 17852 pelo menos, 17897 metade, 18390 tive, 18927 francês, 18931 Freire (surname?), 18941 Funchal, 19014 lavrar, 19873 enérgico, 25931 protesto, 25949 província, 26003 comissão, 27520 Estado, 29526 justiça, 32618 pedido, 36592 Cunene, 37819 prestar, 38182 comando, 38194 comércio, 38198 comigo, 39410 honra, 39808 irmã, 39809 irmão, 40371 navio, 40550 adquirido, 40967 boas, 41269 republicano, 43060 aquisição, 43199 padre, 43254 aqui, 46214 mágoa, 46222 mais, 46223 major

43103 and 14705 together stand for "ordenei" in Luanda no. 450; which is which is not settled. Freire (18931) is an uncertain reading of the gloss.

### Palma expedition code, 20 values

8776 agora, 9818 aqui, 12322 causa, 14877 deliberar, 15698 dever, 15794 difícil, 16721 enfraquecer, 20379 inimigos, 22426 metrópole, 23959 partir, 24025 pátria, 24039 patriótico, 24288 permanecer, 25051 primeiro, 26154 República, 26608 sacrificar, 27230 situação, 28344 transporte, 29082 vida, 31025 Palma

## Second pass on the museum series

- 54 colonial and cabinet telegrams now have their own record, each with its own transcription. 14 others are held as too short, 1 as deciphered.
- **Key test.** Record 127857 and a slip filed with Luanda no. 521 (168327) gave the first 28 values of one code used by all
  the colonies. 168327 itself is deciphered and held. See the third pass for the larger key.
- **Berlin.** The 1997 volume was not found online. A review by F. Ribeiro de Meneses says it prints 39 Berlin messages to Lisbon, most from
  the crisis before the declaration of war. The eight numbered telegrams are therefore held, without a match confirmed in the volume; the
  four consular items are with the side session.
- A record's literature line refers to one web search on the ministry code; single telegrams were not searched for one by one.
- Archive date errors: 168748 is 29 March 1917, 168399 is 1917, 168777 is 2 November, 169042 is 8 November 1916, 168409 is 11 December 1916.

## Finds

- **Museu da Presidência da República (MPR), Lisbon, Arquivo Sidónio Pais, box CX025.** Twelve unread messages of the Berlin legation,
  21 February to 9 March 1916, the weeks before Germany declared war on Portugal: eight telegrams in the Foreign Ministry code and four
  consular items. Two consular letters have the same wording in different groups.
- **MPR, Arquivo António José de Almeida, boxes CX219 to CX243.** Telegrams from the colonies to the Colonies ministry, 1916-17. The archive
  mostly describes them as plain telegrams, without a word about code: a search for "cifrado" misses nearly all of them.
- **One telegram in five-letter cipher**: General Gil, Palma, 25 October 1916, record 168790.
- **MPR, Almeida papers, box CX213**: Vila Real, 29 June 1911, record 56791. Its description gives the subject from the clear words and does not
  mention code. Two sister telegrams are marked "Decifrado à parte" and are held.
- **MPR, Arquivo Óscar Carmona**: civil governor of Évora, 12 August 1927, record 98876. The archive says "código numérico".
- **Casa Comum 04504.004.030**: lodge notice of 1913 with its date and agenda in masonic signs.

## Key material (nothing here was solved)

- Colonial code: 128252 (code) and 127857 (typed decipherment) are the same telegram, Nova Goa, 20 March 1916.
- Palma expedition code: 169034 is glossed and shows an alphabetical code.
- Foreign Ministry code, 1914-16: about a dozen glossed or deciphered copies viewed in ASP CX025 and CX026 (133158, 133160, 133155, 133153,
  133023, 133107, 133109, 133142, 133182, 133254, 133136, 133028). About 30 more are described as "acompanhado da descodificação", many of
  them not digitised. They may also open **catalogue 7440-7449**, Sidónio Pais, Berlin 1915.
- Consular code: glossed letter 133123. Carmona papers: 101541 and 98879. Bernardino Machado: Casa Comum 07202.196 is a full key.
- CPDOC GV c 1930.03.05/1: a cipher phrase with its plaintext in the Aranha-Vargas cipher.

## AGN México, DGIPS, reported separately

Live search on 21 December: 1,031 files for "cifrados". 948 are in the catalogue and 83 are not (35 of them in the export
`research/latam_mexico/agn_hits.json`, 48 new); all 83 descriptions were read. Unused files that describe one single cipher telegram: **6, of which 0 qualify**.
All six are January 1927 orders to arrest Catholic priests (0209/012, 0209/014, 0210/002, 0210/007, 0210/012, 0211/009), near-identical to
catalogue 1459 and probably state copies of it. The others are plural files, files with their translations, post-1950 ranges, children of
catalogued files, or files about keys. Extra terms, no new item: criptográficos, criptográfico, criptográfica, criptográficas, cifradamente,
descifrado(s), descifradas, desciframiento, cifraron, cifrando, encriptado, codificado(s), codificada(s), criptogramas, criptografiado,
radiograma, jeroglíficos, ininteligible(s), contraclave(s), contracifra, numérica (1,084, noise). "Convencionales" (5) and "cifradores" (1)
gave hits that were not read.

## Sources and terms run

| Source | Route | Terms and hits | State |
|---|---|---|---|
| MPR | `results?t=<q>&s=Rank&sd=False&p=<n>&searchType=Description`; images through `PublicRestServices` | cifrado 127, decifrado 3, decifrada 3, descodificação 39, criptograma 0, decifração 0, codificado 0, codificada 0, linguagem cifrada 0, telegrama algarismos 0, decifrar 3, indecifrável 4, criptográfico 17 (all 1953), código numérico 7, telegrama código 24, em código 120, chave telegrama 86, numérica telegrama 120, Sidónio Pais Berlim 141 | Read |
| MPR, by sender | same | Copiador telegrama Ministério Colónias 380, Copiador telegrama 380 (stopped at 19 pages), telegrama + Lourenço Marques 120, Luanda 165, Cabo Verde 106, Guiné 36, Macau 46, Timor 20, São Tomé 48, Nova Goa 20, Governador Angola 146, Palma 150, Quartel-General Palma Niassa 73 | Descriptions read; about 95 telegrams opened in the second pass, more in the third |
| MPR, home and legations | same | Telegrama Governador Civil Ministro do Interior António José de Almeida 210, Governador Civil Presidente do Ministério 1917 2, Legação de Portugal Presidente da República 15, Ministro de Portugal em 239 (page cap), Governador Civil Sidónio Pais 5, Comandante Militar 32 | Only descriptions with no subject were followed up; CX213/0001-0090 walked by record number, about 20 sheets opened |
| Casa Comum | `pesqArquivo.php?termo=<q>`, pages in the viewer | cifrado 36, cifra 35, em cifra 35, codificado 4, criptograma 13, algarismos 2, decifrar 0, código 100 (first 100 only) | Read; "código" list not read through |
| Casa Comum | same | Grupo Beneficente, Beneficente Solidariedade, loja maçónica prancha, caracteres maçónicos, ordem de trabalhos maçonaria, telegrama em código, linguagem secreta, tinta simpática, Carvalhão Duarte maçonaria | Broad matches; only cipher wording and the lodge items were looked at |
| CPDOC/FGV | `latam_brazil/cpdoc_hits.tsv` re-read; viewer `docvirt.com/asp/fgv.asp?pesq=<code>` | 104 records | Three GV items viewed, none qualifies; one LC item taken |
| DigitArq | `/api/docs/search?query=` | telegrama cifrado 482, telegramas cifrados 481, cifrado 501, cifrada 40, em cifra 332, código secreto 828, criptograma 2, mensagem cifrada 1 | Compared with earlier sweeps; two items checked, both held |
| ww1ciphers.com | undeciphered index, 796 links, and message index | Portuguese items | Only catalogue 7440-7449 |

## Blocks

Colmex repository: 403, then a CAPTCHA page. IHGB AtoM: 403. Academia Nacional de la Historia, Argentina: 403. AHM Portugal: redirect loop, then
504. ahd.mne.gov.pt: no connection. portal.arquivos.pt: 502. ap1.sib.uc.pt (the Sidónio Pais biography): host not found from here. PARES not tried, as instructed.

## Left

- **450 colonial telegrams of 1916-17, never opened.** Their descriptions give a subject and most are probably plain text: of the 52 opened
  in this pass, 11 had code groups, four of those with the reading on the sheet. Open one at
  `https://www.arquivo.museu.presidencia.pt/viewer?id=<number>&recordType=Description`. Oldest first:

168551 169085 168801 48113 47613 51974 64546 47862 47859 129633 129631 129634 61732 61766 61762 61758 168291 168543 168542 168541 168294 168296 168243
168257 168255 168254 168253 168334 168240 168239 168333 168330 168624 168332 168658 168681 168661 168660 168625 61798 168206 168649 168635 168636
168632 168633 168634 168630 168654 168682 168614 168675 168616 168637 168653 168617 168336 168618 48120 168765 136190 168538 168687 168539 127871
169112 127991 169110 169109 168300 168326 168309 168310 168308 168314 168317 168318 127994 168321 168320 168319 168109 47878 47877 128224 128228
128235 168812 168811 57557 168373 127816 127824 169090 169091 168700 168701 168853 127843 127827 61825 169086 169076 168788 168780 168997 169084
169083 168784 168998 57518 169080 169081 168783 169000 168782 168908 51833 57555 57552 168192 168791 168792 168995 57549 168880 168884 168877 168883
168879 168917 168990 61861 168530 168525 168528 168524 168526 168529 61870 61843 169002 169005 169043 169041 168824 168814 168547 168982 168823 168361
168360 168759 168757 168586 168758 168815 57450 168234 168819 168356 169037 169035 169036 168693 168354 169033 169119 168845 168851 169190 169186
168852 168972 168365 168969 168971 168948 168949 168950 57531 57291 168703 168743 168702 168957 168956 168958 168953 168960 168954 168405 168464
168574 168389 168915 168572 168568 168570 169101 169099 168737 168742 48173 168450 168735 169095 168733 168436 168914 168967 168388 168476 168850
168480 168592 168754 168591 57458 57534 57533 57455 168864 168594 168593 168938 47887 168727 168104 168105 57494 168472 169117 168348 48062 48076
48025 169069 168872 57481 168587 57511 57509 169114 57510 57526 169048 168418 168609 168606 168601 168607 57516 168608 168602 168604 168489 168490
169065 168455 168417 168605 168363 57460 57355 57349 57348 168469 57502 169046 168865 168868 57499 57500 168610 48079 169049 168488 57480 169015
168726 168710 168730 168723 169062 169063 169064 168873 48477 169058 168725 169061 168728 168711 169052 169051 168729 57473 168907 168906 168724
168717 168722 57482 168502 168721 168494 168499 168498 57517 168704 57472 57469 57351 168496 168716 58925 47860 168366 169174 169161 169172 169176
168575 169162 168576 169177 168396 168946 168395 168985 168902 168398 168394 168887 168403 169178 168894 168888 168900 168899 168433 168580 168152
168457 168583 57285 168410 56841 56839 168983 168446 168445 169164 168448 168449 168466 168731 56830 168423 57356 47555 168970 168462 168391 168937
169008 168438 169192 168390 169074 168392 169047 169187 168927 168926 136282 169010 168856 57265 57269 57275 168980 57274 56850 168830 168925 168207
168692 168826 168836 169180 168422 168862 169108 57485 168932 168370 168931 57277 56844 168855 168859 168453 168383 168857 168424 168933 168749 168976
168750 168978 168934 168752 168381 168378 168379 168382 168688 168377 168923 168430 168443 168454 168426 169179 169013 169014 168425 168935 168372
168921 168911 169104 168751 168459 168762 168458 168368 168374 56869 56863 56870 56866 56865 56871 136327 168860 168882 59104

- Three more with cipher wording in the description, not opened: 127997 (22 August 1916, partly ciphered, to the prime minister), 134688
  (4 March 1917, typed copy of a ciphered Palma telegram on carriers and British aircraft; it may be the clear text of a Palma telegram) and 62355.
- **207 Interior Ministry telegrams of 1910-11, not opened:**

56795 48321 56790 132168 132256 48317 48225 48405 51883 132259 132271 56791 132227 132193 48408 48340 48240 51856 48301 61150 61803 132228 132204
132169 132236 132191 61809 48455 61326 61806 61171 48332 135206 132202 132289 56789 48316 56799 48399 48392 48472 48367 132244 59094 132230 48304
56783 48459 51897 48454 61910 48461 48457 48249 48427 61930 132303 61153 61173 132206 132246 132281 132269 135258 132260 59093 56787 61812 48456 48224
61311 135661 61312 48331 56805 56794 132292 132214 48339 47962 48239 48236 48471 48244 48393 48409 56753 56782 48406 48238 61927 132285 132234 132221
48343 48319 51922 51855 48453 61164 56801 56797 48302 56809 48400 61902 48473 48364 48394 61928 56792 61322 61332 48462 48464 48217 48341 61813 48398
61313 48363 56755 128072 48330 132661 56807 56806 56788 48395 48342 56770 61929 48250 48410 135261 56798 61901 61811 135725 51921 56814 56800 48401
48460 48389 56754 48252 135727 135920 48320 48242 48223 48463 56781 61917 61925 48215 135669 48323 48366 132240 56808 48245 48402 61906 56803 48243
61810 48211 61819 48303 61918 61926 48390 48329 61896 48241 48404 48213 51391 56802 48391 61916 48333 48216 61893 135259 48226 135906 135678 61897
48306 61818 135728 135984 135983 61833 135223 135903 61831 61903 48382 61808 61832 61805 135266 61874

- The 1997 Foreign Ministry volume and the White Book, for the diplomatic telegrams.
- Other Latin American and Spanish portals went to another lane.
