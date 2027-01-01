"""Fifth pass, by hand: what v11_prose4.py cannot judge. Titles and kickers of targets now read, rows of multi-target pages by the class of
their folder, and single sentences.   python research/reading_audit/v11_hand.py [--write]
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v11_prose as V, _methods as M
ROOT, W = V.ROOT, '--write' in sys.argv
U = 'until 1 January 2027'
B95 = f'the 95% bar used {U}'
ENT = {'“': '(?:“|&ldquo;)', '”': '(?:”|&rdquo;)', '’': '(?:’|&rsquo;|\'|&#x27;)', '–': '(?:–|&ndash;)', '—': '(?:—|&mdash;)', '·': '(?:·|&middot;)', '→': '(?:→|&rarr;)', 'é': '(?:é|&eacute;)'}


def rx(a):
    """a as a regex: any white space or tag between words, entities or characters for the punctuation."""
    tag = r'(?:</?(?:b|i|em|strong)>)*'
    return re.compile(''.join(tag + r'(?:\s|&nbsp;)+' + tag if c == ' ' else tag + ENT.get(c, re.escape(c)) + (tag if c in ').:%' else '') for c in a))


H = {
 'aerssen1601': [('falls below the read bar', f'fell below {B95}'), ('remains partial, because 2 June alone is under the bar', 'remained partial, because 2 June alone was under that bar')],
 'alfonso1576': [('The contributor offers to call it a partial reading if more margin than three words is wanted.', 'The contributor offered to call it a partial reading if more margin than three words was wanted.'), ('has three words of margin over the bar, so a few changed words would make it a partial reading', f'had three words of margin over {B95}')],
 'alifuad1921': [('needs 95% of words to read as sense, and even the weaker open-avenues tier needs 80% and no document under 60%', 'needs 75% of words to read as sense, and “read in part” needs 40%')],
 'amherst1759': [('partly deciphered with a rule', 'deciphered with a rule')],
 'anchar1921': [('meet the project’s bar for a full reading', f'met {B95}')],
 'anover1610': [('the first in part (123 of 147 words)', 'the first at 123 of 147 words')],
 'arabe2562': [('below the 95% of cipher words needed for a complete reading', 'below the 75% of cipher words needed for a complete reading')],
 'argumedo1921': [('deciphered in part with Narv', 'deciphered with Narv')],
 'army1901': [('that is still under 95% of the cipher giving sense, so the extent stays partial', f'that was still under the 95% asked {U}, so the extent stayed partial')],
 'asang1662': [('just over the 95% needed to count as read', f'just over the 95% needed {U} to count as read')],
 'barbavara1447': [('143 counts as read in part', '143 counted as read in part')],
 'battier1686': [('(95.7%), at the bar, and', '(95.7%), and'), ('(91.0%), under it', '(91.0%)'), ('Ten letters stay at or above the bar', 'Ten letters are at 95% or more')],
 'becker1865': [('over the 95% the README requires', f'over the 95% the README required {U}')],
 'bender1712': [('· partial, 386 of 417', '· 386 of 417')],
 'bergh1572': [('just under our bar', f'just under the bar of 95% ({U})'), ('in part (244 of 289 and 29 of 33)', 'read (244 of 289 and 29 of 33)')],
 'bethune': [('the 95% a reading needs', 'the 75% a reading needs')],
 'beuningen1676': [('First partial reading', 'First reading'), ('The extent remains PARTIAL.', f'The extent stayed partial {U}.')],
 'beylon1769': [('The project counts a letter as fully deciphered from 95% of its words.', f'The project counted a letter as fully deciphered from 95% of its words {U}; the bar is now 75%.')],
 'biglia1565': [('95.0%, exactly the bar', f'95.0%, exactly the bar used {U}')],
 'bizozola1520': [('95% needs 429', f'the 95% asked {U} needed 429')],
 'blasco1597': [('85.7%, so the extent is partial and the outcome read in part', f'85.7%, so the extent was partial by the 95% bar used {U}; the outcome stays read in part')],
 'bongars1594': [('needs 95% of the words.', f'needs 75% of the words (95% {U}).')],
 'brandolini1453': [('from 95%.', f'from 75% of its words (95% {U}).')],
 'brulart1615': [('0.811, partial', '0.811')],
 'bulbeck1600': [('The running texts are deciphered in full by our rule; the list of single words (88.6%) is not, so the whole counts as deciphered in part.', f'The running texts passed {B95}; the list of single words (88.6%) did not.')],
 'camus1586': [('C 0.812 in part', 'C 0.812 read')],
 'caprile1520': [('deciphers one letter in part (161', 'deciphers one letter (161')],
 'carmenteplitz1883': [('Three groups are deciphered in full, four in part.', f'Three groups passed {B95}; the other four are between 75% and 95%, or short with more than two gaps.')],
 'carranza1916': [('under the 95% of the cipher that must give sense for a complete result', f'under the 95% of the cipher that had to give sense {U}')],
 'gonzalez1916': [('under the 95% of the cipher that must give sense for a complete result', f'under the 95% of the cipher that had to give sense {U}'), ('· partial: 88.7% of the cipher words', '· 88.7% of the cipher words')],
 'champigny1744': [('one word over the bar', f'one word over {B95}')],
 'chateauneuf1691': [('No piece reaches 95%', f'No piece reaches the 95% asked {U}')],
 'charles1922': [('that of 10 January is partial, 90 of 97', f'that of 10 January has 90 of 97, under {B95}'), ('(both in part)', '(both under 95%)'), ('Read in part: 321 of 341', 'Deciphered: 321 of 341')],
 'chatillon1635': [('extent partial)', 'extent then partial)')], 'fr14765p351': [('extent partial)', 'extent then partial)')], 'renard1556': [('extent partial)', 'extent then partial)')],
 'mondesir1769': [('extent partial)', 'extent then partial)')],
 'meryvic1589': [('extent partial)', 'extent then partial)'), ('Status is partly deciphered', 'Lasry’s report calls it partly deciphered'), ('The partial reading is', 'The reading is')],
 'lerouge': [('the extent was later set to partial, 99% of the cipher', f'the extent was later set to partial, 99% of the cipher, {U}')],
 'christianv1673': [('complete when 95% of the cipher gives sense', 'complete when 75% of the cipher gives sense')],
 'coloma1622': [('Reaching 95% would need', f'Reaching the 95% asked {U} would have needed')],
 'condestable1675': [('our mark for a letter that is read', f'our mark {U} for a letter that is read')],
 'deagoteborg1876a': [('Three groups are deciphered in full, the two of Hjalmar and Dea in part.', f'Three groups passed {B95}; the two of Hjalmar and Dea did not.')],
 'deboli1786': [('85.9%, read in part', '85.9%, read'), ('80.0%, read in part', '80.0%, read')],
 'dederding1903': [('under the 95% of words that complete a reading', 'under the 75% of words that complete a reading')],
 'deswart1748': [('the last, of 24 July 1749, is partial', 'the last, of 24 July 1749, is under it')],
 'deutschlandsberg1901': [('far under the 95% of a full reading', 'under the 75% of a full reading')],
 'diaz1886': [('(12.2364.1, partial)', '(12.2364.1)'), ('(19.3627.1, partial)', '(19.3627.1)')],
 'dole1636': [('(87.7% certain, so read in part)', '(87.7% certain)')],
 'dumas1777': [('and would be deciphered in part', f'and would have been deciphered in part by {B95}')],
 'elbiar31journal1900': [('14 groups deciphered in full, 21 in part', '35 groups, 2,053 of 2,295 cipher words')],
 'elliberal1908': [('Four are deciphered in part: 18 July', 'Four are under 95%: 18 July'), ('44 of 48 on 21 August, which is deciphered in part, and', '44 of 48 on 21 August, and')],
 'ercole1544': [('read in part (290 of 340 words sure, 85.3%)', 'read (290 of 340 words sure, 85.3%)')],
 'este1585': [('88.9%, a partial decipherment', '88.9%'), ('85.6%, a partial decipherment', '85.6%')],
 'ewsum1535': [('94.3%', '94.3%')],
 'ferdinand1552': [('a partial decipherment by the project’s measure', f'a partial decipherment by the 95% bar used {U}')],
 'ferdinand3': [('1634: partial, 88.4%', '1634: 88.4%')],
 'feuquieres': [('despatch is deciphered in part: after', 'despatch has gaps: after'), ('despatch is deciphered in part: 172', 'despatch has gaps: 172')],
 'fiesque1567': [('This project’s bar for a complete reading is 95% of the cipher read as sense, measured.', f'This project’s bar for a complete reading was 95% of the cipher read as sense, measured, {U}; it is now 75%.'), ('three letters already under the bar', 'three letters already under 95%')],
 'forbes1760': [('Below the bar.', f'Below the bar used {U}.')],
 'funchal1905': [('counts as deciphered in full', f'counted as deciphered in full {U}; the bar is now 75%'), ('so they stay', 'so they stayed')],
 'galeazzo1466': [('exactly at our limit of 95 percent', f'exactly at our limit of 95 percent {U}'), ('This project calls a text complete from 95% on, so one word less would make it partial.', 'The limit is now 75%.')],
 'genes1643': [('the figure behind the badge and the old 95% bar', 'the figure behind the badge')],
 'gerlach1252': [('Need is 95% of the words, rounded up.', f'Need is 95% of the words (the bar {U}), rounded up.')],
 'gonzaga1439': [('(95% of the cipher must give sense)', f'(95% of the cipher had to give sense {U})')],
 'gonzaga1549': [('Neither reading reaches 95%, so the extent stays partial.', f'Neither reading reaches the 95% asked {U}.'), ('is partly deciphered, by Brice', 'is deciphered, by Brice'), ('is partly deciphered by Youngwoo', 'is deciphered by Youngwoo')],
 'haloaftenposten1913': [('The birthday greeting is deciphered in full, the two others in part, because', f'The birthday greeting passed {B95}, the two others did not, because')],
 'hatzfeldt1641': [('The letter of 14 September reads at 95.3% and is classed as complete; the 21 August letter (93.0%), 7 September (90.7%), the postscript (50.0%) and the Aachen bond (94.9%, one word short) stay partial.', 'The letters of 14 September (95.3%), 21 August (93.0%) and 7 September (90.7%) and the Aachen bond (94.9%) are read; the postscript (50.0%) is read in part.')],
 'hernandez1876': [('are read only in part: 14 of 17', 'have more gaps: 14 of 17')],
 'hill1895': [('· partial · 84 of 90', '· 84 of 90')],
 'hopken1740': [('so image 157 is partial', 'so image 157 is under 95%'), ('All eight are deciphered in part: 763', 'All eight have gaps: 763')],
 'huangxing': [('Partial, and still being worked on: 279', 'Still being worked on: 279'), ('The rule that 95% of the cipher must give sense is now applied strictly.', f'The rule that 95% of the cipher must give sense was applied strictly here {U}; the bar is now 75%.'), ('both are partial.', 'both were partial by that rule.'), ('The target as a whole is partial: 279', 'The target as a whole stays open: 279')],
 'jefferson1787': [('the other nine are partial', f'the other nine were partial by that bar, in use {U}')],
 'joao1642': [('passes the 95% we ask of a deciphered letter, but', 'passes 95%, but')],
 'kagoshima1879': [('asks (95% of the words must give sense)', f'asked {U} (95% of the words had to give sense)')],
 'kain1915': [('The site’s bar for a full reading is 95% of the words giving sense', 'The site’s bar for a full reading is 75% of the words giving sense')],
 'kawalerja1920': [('so it is read in part', f'so it was read in part by the 95% bar used {U}')],
 'klingenberg1675': [('None reaches 95%, so every one is read in part.', 'None reaches 95%.')],
 'koelnische1856': [('Seven groups are deciphered in full, two in part.', 'Eight groups are read, one is read in part.')],
 'kurtz1639': [('(R4734, 95.8%) reaches the bar', '(R4734, 95.8%) reaches 95%')],
 'lacroix1607': [('over the 95% that a text needs to count as complete here', f'over the 95% that a text needed here {U} to count as complete')],
 'lanfredini1537': [('just under the 95% we ask for a complete reading', f'just under the 95% we asked {U} for a complete reading')],
 'larrey1748': [('so this letter is read in part, 206 of 222 words', 'so this letter stays at 206 of 222 words')],
 'lematin1895auffay': [('(95% of the cipher gives sense)', f'(75% of the cipher gives sense; 95% {U})')], 'lematin1895m': [('(95% of the cipher gives sense)', f'(75% of the cipher gives sense; 95% {U})')],
 'leopold1680': [('This is short of a full reading (the project asks for 95% of words with no gap left untried)', f'This was short of a full reading {U} (the project then asked for 95% of words with no gap left untried)')],
 'lopehurtado': [('Under 95%, so partial.', f'Under the 95% asked {U}, so it was counted as partial.')],
 'lopehurtado1523': [('but are partial: counted', f'but were partial {U}, when the bar was 95%: counted')],
 'lorraine1592': [('below the 95% at which a text counts as complete', 'below the 75% at which a text counts as complete')],
 'luxembourg1710': [('below the 95% of the cipher that must give sense, so the extent is partial either way', f'below the 95% of the cipher that had to give sense {U}, so the extent was partial either way')],
 'luzhengxiang1907': [('and three in part, among them', 'and three with more gaps, among them'), ('partial (25 of 31 words)', 'read (25 of 31 words)'), ('partial (133 of 163 words)', 'read (133 of 163 words)'), ('partial (17 of 21 words)', 'read (17 of 21 words)'), ('that are read or read in part have', 'that are read have')],
 'maderotelegrams1911': [('26 of 30 cipher words: partial', '26 of 30 cipher words')],
 'mariscal1922': [('are deciphered in part, and are not in the counts', 'are deciphered, and are not in the counts')],
 'matignon1586': [('20r, in part (86%', '20r (86%')],
 'mayenne1586c2': [('(sure and probable; 90.5% sure only): still under the bar', '(sure and probable; 90.5% sure only): still under 95%')],
 'mccarty1911': [('is set by this telegram alone (1432.1-4, 90%)', f'was set by this telegram alone (1432.1-4, 90%) under {B95}'), ('but the first telegram alone is under the bar, so the target is read in part', 'but the first telegram alone was under that bar, so the target was read in part')],
 'mina1922': [('one read, one deciphered in part, two decoded', 'one read, one at 19 of 21 words, two decoded'), ('deciphered in part, 19 of 21.', '19 of 21 words.'), ('with 23 of 28 cipher words, deciphered in part', 'with 23 of 28 cipher words'), ('with 51 of 57 cipher words, deciphered in part', 'with 51 of 57 cipher words')],
 'miramont1890a': [('just misses our bar (138', f'just misses the bar of 95% used {U} (138')],
 'moermann1726c': [],
 'morosini1588': [('the three letters under the bar', 'the three letters under 95%')],
 'morris1813': [('are kept as read in part because none of them reaches 95%', f'are kept as read in part because none of them reached {B95}')],
 'mountflorence1801': [('(75.0%) and the extent is partial', '(75.0%) and the extent was partial by that rule')],
 'nieuws1893': [('Four folders are deciphered in full, one in part.', f'Four folders passed {B95}; one did not.')],
 'noceto1537': [('94.7%, still under the bar', '94.7%, still under 95%')],
 'nunzio1718': [('so that item counts as partial', f'so that item counted as partial {U}')],
 'onate1648': [('(catalogue 4135) is deciphered in part with', '(catalogue 4135) is deciphered with'), ('is deciphered in part (521 of 588', 'is deciphered (521 of 588')],
 'orbais': [('· partial: 75 of the 91', '· 75 of the 91')],
 'pelissier1592': [('Read in part: deciphered stretches', 'The reading: deciphered stretches')],
 'pena1685': [('Two letters are deciphered in full, one in part.', 'Two letters are over 95%, one is at 92.6%.')],
 'piccolomini1646': [('deciphered in part (90%) with', 'deciphered (90%) with')],
 'pinckney1793': [('deciphered in part with the same key', 'deciphered with the same key'), ('and are partial (83% and 91% of their words)', 'and have gaps (83% and 91% of their words read)'), ('The readings are partial, 83.3% and 93.2% of their words;', 'The readings give 83.3% and 93.2% of their words;'), ('two are under 95%, so they are partial', 'two are under 95%'), ('92.1%); both are partial', '92.1%); both are under 95%'), ('(85%) and is partial', '(85%)'), ('The text is partial', 'The text has gaps')],
 'poinsett1813': [('it reads them in part', 'it reads them with gaps'), ('that 95% of the cipher gives sense, applied as written', f'that 95% of the cipher gives sense (the bar {U}), applied as written')],
 'polyak80267': [('above the project’s 95% of words for a complete reading', f'above the 95% of words the project asked {U} for a complete reading')],
 'polyak80268': [('above the project’s 95% of words for a complete reading', f'above the 95% of words the project asked {U} for a complete reading')],
 'portstemarie1729': [('Partial: 88 of 106', 'Deciphered: 88 of 106')],
 'prager1910': [('so that folder counts as deciphered in part', 'so that folder counted as deciphered in part')],
 'r2242': [('passes the threshold for a complete text (95% of the cipher gives sense)', f'passes the threshold used {U} for a complete text (95% of the cipher gives sense)')],
 'r5457': [('before it calls a text read', 'before it called a text read')],
 'richelieu': [('very short texts) and seven partial', 'very short texts) and seven have more gaps'), ('a phrase of two words) and four partial', 'a phrase of two words) and four have more gaps')],
 'romano1880': [('so many are open that those texts are partial', f'so many are open that those texts were partial by {B95}')],
 'rome1455': [('one letter complete, five in part', 'five letters read, one read in part')],
 'rossi1537': [('brings both letters over the bar', 'brings both letters over 95%')],
 'rupert': [('104 is deciphered in part, 121', '104 is deciphered, 121'), ('The letter is now deciphered in part, 121', 'The letter is now deciphered, 121'), ('SP106-8, deciphered in part, 121', 'SP106-8, deciphered, 121')],
 'salviati1525': [('transcribed and deciphered in part with his key', 'transcribed and deciphered with his key')],
 'sanchez1522': [('R9633: partial, 89.9%', 'R9633: 89.9%'), ('R9643: partial, 90.0%', 'R9643: 90.0%'), ('second copy): partial, 90.8', 'second copy): 90.8'), ('postscript): partial, 87.9%', 'postscript): 87.9%'), ('24 December: thirteen partial, 84.4', '24 December: thirteen at 84.4'), ('R9647: partial, 89.5', 'R9647: 89.5')],
 'santacruz1624': [('Partial · 128 of 142', '128 of 142')],
 'santacruz1632': [('(83.6%), still under the bar', '(83.6%), still under 95%')],
 'schoenberg1665': [('was partly deciphered with', 'was deciphered with')],
 'selve1535': [('(77.1%), read in part', '(77.1%), read'), ('95% would need about 127', f'the 95% asked {U} would need about 127')],
 'servin1923': [('pass the project’s bar for a full reading and five are read in part', f'passed {B95} and five did not'), ('thirteen letters are read, eleven read in part, and three only decoded', f'by {B95}, thirteen letters were read, eleven read in part, and three only decoded'), ('four papers are read and nine read in part', 'by the same bar, four papers were read and nine read in part')],
 'sessa1524': [('Both stay partial, under 95%.', f'Both were partial {U}, under 95%.')],
 'setembrino1914': [('the file 83.8%: under 95%', f'the file 83.8%: under the 95% asked {U}'), ('Both are under 95%, so the file is read in part.', 'Both are under 95%, so the file was read in part by that bar.')],
 'sfchronicle1892': [('The New York notice is deciphered in full, the San Francisco notices in part, because', f'The New York notice passed {B95}, the San Francisco notices did not, because')],
 'sfondrati1583': [('122 of 129, partial', '122 of 129'), ('140 of 156, partial', '140 of 156'), ('550 of 649, partial', '550 of 649'), ('37 of 49, partial', '37 of 49'), ('53 of 57, partial', '53 of 57'), ('407 of 506, partial', '407 of 506'), ('Partial: 285 of 320', '285 of 320')],
 'sinaigr123': [('11 complete, 4 partial, 1 not', '15 read, 1 not'), ('Some words in the four partial texts', 'Some words in the four texts under 95%')],
 'soria1527': [('the 80% level at which the target is written up with open avenues holds', 'the 80% level at which a target could then be written up with open avenues (40% since 1 January 2027) holds')],
 'sormano': [('are partial (94.5% of the words of the re-read stretch), not complete', f'were partial (94.5% of the words of the re-read stretch), not complete, by {B95}')],
 'sp106r787': [('it reads in part (89% of its words)', 'it reads with gaps (89% of its words)')],
 'sp106r924': [('the letter is deciphered in part, 899', 'the letter is deciphered, 899')],
 'sp106r927': [('(95% of the cipher gives sense) admits', f'(75% of the cipher gives sense; 95% {U}) admits')],
 'sp106r929': [('it reads in part, at 89.3%', 'it reads, with gaps, at 89.3%')],
 'sperling1679': [('at the old limit of 95% that this site sets for a full reading', f'at the limit of 95% that this site set for a full reading {U}')],
 'tocht1676': [('· partial · 53 of 57', '· 53 of 57')], 'urquhart': [('· partial (78%', '· complete (78%')],
 'todenwarth1643': [('under the 95% bar used until 1 January 2027, so no solution', 'under the 75% bar, so no solution'), ('under the old 95% bar for a reading, so no solution', 'under the 75% bar for a reading, so no solution')],
 'upa1945': [('156 of 197 words, in part (', '156 of 197 words (')],
 'vanhalen1840': [('under the 95% needed for a complete extent: the extent here is partial', f'under the 95% needed {U} for a complete extent; it stays partial because the key missed its test')],
 'villeneuve1737maurepas': [], 'vittoria1686': [('the only letter over the bar', 'the only letter over 95%')],
 'wolfenbuettel80': [],
 'ceballos1876nov': [('35 telegrams are complete or nearly so, 18 are partial, and 18 are decoded only', '48 telegrams are read, 5 are read in part, and 18 are decoded only')],
 'cgm399': [('· deciphered in part (172', '· three read, one in part (172'), ('All four are deciphered in part.', 'Three are read, and the white copper recipe is read in part.')],
}

HI = {
 'elbiar31journal1900': [('14 groups deciphered in full, 21 in part', '30 groups read, 5 in part'), ('the two notices of 1894 are deciphered in full, the one of 1899 in part', 'the gaps are in the notice of 1899')],
 'cocarde1892': [('14 groups are deciphered in full, 6 in part.', '18 groups are read, two are read in part.')],
 'standard1878': [('18 groups are deciphered in full and 9 in part.', '26 groups are read, one is read in part.')],
 'inydanarodni1907': [('Three groups are deciphered in full, two in part.', 'Four groups are read, one is read in part.'), ('so the group counts in part', f'so the group counted in part {U}')],
 'nieuws1893': [('Four folders are deciphered in full, one in part.', 'All five folders are read.')],
 'carmenteplitz1883': [('Three groups are deciphered in full, four in part.', 'All seven groups are read.')],
 'deagoteborg1876a': [('Three groups are deciphered in full, the two of Hjalmar and Dea in part.', 'All five groups are read; the two of Hjalmar and Dea have the most gaps.')],
 'sfchronicle1892': [('The New York notice is deciphered in full, the San Francisco notices in part, because', 'The New York notice has no more than a gap or two, the San Francisco notices have more, because')],
 'haloaftenposten1913': [('The birthday greeting is deciphered in full, the two others in part, because', 'All three are read; the two others have more gaps than the birthday greeting, because')],
 'griffoli1555': [('deciphered in part</td>', 'deciphered</td>')],
 'labbe1576': [],
 'sosa1554': [('Letters 2, 3 and 5 are deciphered in full, letter 4 in part; letter 1 is decoded only.', 'Letters 2 to 5 are read; letter 1 is decoded only.'), ('in part: notes in the margin are cut off', 'read; notes in the margin are cut off')],
 'elliberal1908': [('thirteen are deciphered in part, the lowest', 'thirteen have more gaps, the lowest'), ('misprints, so the notice is deciphered in part', f'misprints, so the notice counted as deciphered in part {U}')],
 'prager1910': [('so that folder counts as deciphered in part', 'so that folder counted as deciphered in part')],
}
H.update(HI)
H['elliberal1908'] += [('Four are deciphered in part: 18 July', 'Four are under 95%: 18 July'), ('44 of 48 on 21 August, which is deciphered in part, and', '44 of 48 on 21 August, and')]
KICK = ['argumedo1921', 'chicherin1919no1586', 'hopken1740-code3', 'kravtsov1919', 'peter1721', 'powditch1904', 'rakoczi1644', 'sevastopol1921no53', 'serristori1554', 'tangmi1916']
HJ = {
 'cobham1588': [('(81%, under the 95% bar)', f'(81%, under the 95% bar used {U})')],
 'croissy1660': [('deciphered in part with Satoshi', 'deciphered with Satoshi')],
 'desmarets1710': [('of words, under the 95% bar', f'of words, under the 95% bar used {U}')],
 'dubellay1555': [('Its word share is at the 95% bar', 'Its word share is over 95%')],
 'ewsum1535': [('so the text is read in part, not read', f'so the text was read in part {U}, not read')],
 'fiesque1567': [('eight of them under the 95% bar', 'eight of them under 95%')],
 'fulda1576': [('of its words, under the 95% bar', f'of its words, under the 95% bar used {U}')],
 'geleen1633': [('The 95% bar is not reached.', f'The 95% bar used {U} is not reached.')],
 'jantini1517': [('(84.3%), under the 95% bar', f'(84.3%), under the 95% bar used {U}')],
 'kurtz1639': [('they are deciphered in part, the gaps being transcription', 'they have gaps, which are in the transcription'), ('reaches the 95% bar and the other eight read at 90–94.5%, so they are read in part', 'reaches 95% and the other eight read at 90–94.5%')],
 'lotti1485': [('deciphered in part with a key rebuilt', 'deciphered with a key rebuilt')],
 'meryvic1589': [('read in part.">', 'read.">')],
 'olivares1626': [('(87.4%), read in part, the key only', '(87.4%), the key only')],
 'pelissier1592': [('The decryption is partial: 3,237', 'The decryption has gaps: 3,237')],
 'poinsett1813': [('the passages read in part: 248', 'the passages are read with gaps: 248')],
 'portstemarie1729': [('and the page is read in part', 'and the page is read')],
 'r1854': [('85.0% (283 of 333), read in part.', '85.0% (283 of 333).')],
 'r9424': [('read in part (92.8% of words)', 'read (92.8% of words)')],
 'reyes1885': [('deciphered in part with a table', 'deciphered with a table')],
 'rubio1913': [('are partly deciphered (42 of 51', 'are deciphered (42 of 51')],
 'saintromain1668': [('deciphered in part with a key', 'deciphered with a key')],
 'santacruz1632': [('A full result needs 95% of the cipher words to give sense', f'A full result needs 75% of the cipher words to give sense (95% {U})')],
 'serristori1554': [('is one word above the 80% threshold', 'is one word above 80%, the threshold of December 2026 for a write-up with open avenues')],
 'sessa1523': [('just under the 95% bar', 'just under 95%')],
 'siena7': [('the text is deciphered in part.', 'the text is deciphered, with gaps.')],
 'sperling1677': [('stays under the 95% bar on', 'stays under 95% on')],
 'stade1710': [('281 of 303 read, so the reading is partial', '281 of 303 read')],
 'vilaflor1663': [('reads 89.8%, under the 95% bar', f'reads 89.8%, under the 95% bar used {U}')],
 'vind1647': [('alone and read in part, 67 of 74', 'alone and read, 67 of 74')],
 'visconti1528': [('95% needs 23 more glyphs', f'95%, the bar {U}, needs 23 more glyphs')],
 'visconti1529': [('(to the King), under the 95% bar: read in part', '(to the King)')],
 'wesselenyi1664': [('(90.2%), under the 95% bar: the two', '(90.2%): the two')],
}
if '--heads' in sys.argv: H, KICK = HJ, []
TAIL = re.compile(r'(?:\s*(?:,|&mdash;|—|&middot;|·|;)\s*)(?:(?:text|telegrams|code) )?(?:(?:[Rr]ead|[Dd]eciphered|[Pp]artly deciphered|[Pp]artly read) ?)?(?:in part|partial)?\s*$')
ENDS = re.compile(r'(?:in part|partial|partly deciphered|partly read)\s*$')


def title(t):
    """The title without its "read in part"; a dash that loses everything after it says what happened instead."""
    if not ENDS.search(t): return t
    u = TAIL.sub('', t)
    dash = re.search(r'(?:&mdash;|—)\s*(?:[Rr]ead|[Dd]eciphered) in part\s*$', t)
    return u + ' &mdash; Deciphered' if dash else u


def main():
    cls = {p.parent.name: (json.loads(p.read_text(encoding='utf-8')).get('outcome') or {}).get('class') for p in (ROOT / 'targets').glob('*/profile.json')}
    of = collections.defaultdict(set)
    for sec in json.loads((ROOT / 'results.json').read_text(encoding='utf-8'))['sections']:
        for r in sec['rows']:
            for s in re.findall(r'cyphersolver\.com/([\w-]+)\.html', r.get('where', '')): of[s] |= V.folders(r)
    for s, p in M.profile_paths().items(): of[s].add(pathlib.Path(p).parent.name)
    of['sunintercepts'] = of.get('sunintercepts') or set()
    for s in sorted(set(of) | set(H)):
        p = ROOT / 'docs' / f'{s}.html'
        if not p.exists(): continue
        h0 = h = p.read_bytes().decode('utf-8')
        cs = {cls.get(f) for f in of[s]} - {None}
        if cs and cs <= {'read', 'already solved'} and 'read' in cs or s in ('sanchez1523', 'soria1527'):
            m = re.search(r'<title>(.*?)</title>', h, re.S)
            old = m[1]; new = title(old)
            if new != old: h = h.replace(old, new); print(f'{s} TITLE {old}  =>  {new}')
            for a, b in re.findall(r'(<meta (?:property|name)="(?:og|twitter):title" content=")([^"]*)', h):
                if title(b) != b: h = h.replace(a + b, a + title(b)); print(f'{s} OG {b} => {title(b)}')
        if s in KICK:
            n = len(re.findall(r', partly deciphered|, partial', h)); h = re.sub(r', partly deciphered(?=[<:]|\s*<)|, partial(?=\s*<)', '', h, count=1); h = h.replace('partly deciphered with a codebook', 'deciphered with a codebook')
            print(s, 'KICK', n)
        if len(of[s]) > 1:                                             # rows of a page with several targets
            def row(m):
                fs = [f for f in re.findall(r'targets/([\w-]+)', m[0]) or re.findall(r'href="#([\w-]+)', m[0]) if f in cls]
                if len(set(fs)) != 1 or cls[fs[0]] != 'read': return m[0]
                y = re.sub(r'(<td[^>]*>)(\s*)(?:deciphered in part|read in part|in part|partial)(\s*</td>)', r'\1\2read\3', m[0])
                if y != m[0]: print(f'{s} ROW {fs[0]}')
                return y
            h = re.sub(r'(?s)<tr.*?</tr>', row, h)
        for a, b in H.get(s, []):
            r = rx(a); k = [m for m in r.finditer(h)]
            pre = [m.span() for m in re.finditer(r'(?s)<pre.*?</pre>', h)]
            k = [m for m in k if not any(x <= m.start() < y for x, y in pre)]
            if not k: print(f'!! {s}: not found: {a}')
            for m in reversed(k):
                for t in ('b', 'i', 'em', 'strong'):
                    o, c = m[0].count(f'<{t}>'), m[0].count(f'</{t}>')
                    if o != c: b = f'</{t}>' * (c - o) + b if c > o else b + f'<{t}>' * (o - c)
                h = h[:m.start()] + b.replace('“', '&ldquo;').replace('”', '&rdquo;').replace('’', '&rsquo;').replace('·', '&middot;') + h[m.end():]
            if len(k) > 1: print(f'   {s}: {len(k)}x {a[:60]}')
        if h != h0 and W: p.write_bytes(h.encode('utf-8'))


if __name__ == '__main__': main()
