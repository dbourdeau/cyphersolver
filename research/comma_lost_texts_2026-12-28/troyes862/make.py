# joins latin.txt and english.txt, paragraph by paragraph, into one reading file
import re
H = 'C:/Users/dbour/cypher-wt-losttexts/research/comma_lost_texts_2026-12-28/troyes862/'
def p(f):
    return [x.strip() for x in open(H + f, encoding='utf8').read().strip().split('\n\n')]
L, E = p('latin.txt'), p('english.txt')
assert len(L) == len(E) == 29 and all(a.split('.')[0] == b.split('.')[0] == str(n + 1) for n, (a, b) in enumerate(zip(L, E)))
head = '''# "Sub umbra illius": a Passion sermon by Stephen Langton, about 16 March 1214

Troyes, Médiathèque, Ms. 862, ff. 84v-89r (from Clairvaux, 13th century). [Images on Gallica](https://gallica.bnf.fr/ark:/12148/btv1b105158077), views 164-173.

**Who and when (inferred, not stated).** The manuscript names no author, only "In passione domini". The speaker is "the lord archbishop", has
"fellow bishops", and explains to people of an English city why the Interdict is still in force: that is Stephen Langton, between his
return in July 1213 and 2 July 1214. He speaks in Lent (par. 8), the day after the Passiontide banner hymn was first sung (par. 2), with Good
Friday and Easter ahead (par. 18). That gives Passion Sunday, 16 March 1214. The city is probably London (par. 7), not named as the place.

**Is it new?** The sermon is catalogued, but as anonymous: Schneyer, Repertorium, anonymous sermons, libraries O to Z (1969), p. 642, Troyes 862
no. 5. No one was found who gives it to Langton: not Powicke (1928), Lacombe (1930, the parts read), Roberts's 1966 thesis or Schneyer.
Not seen: Roberts's 1968 book in full and 1980 edition, Clarke on the interdict (2007), and the 2010 Langton volume (Bataillon and others).

**How it was made.** Read from the page images with the CoMMA machine text (CC-BY 4.0) as a first draft; one reader, no second check by a
specialist. Abbreviations are expanded silently, and punctuation and paragraph numbers are mine. The manuscript's spelling is kept. Folio and column are
in square brackets. The translation is a working one. Bible references are mine, from memory of the Vulgate, and use Vulgate psalm numbers.

'''
notes = '''
## Notes on the text

- Par. 4, "quod in se pulcrum est": written "quod insepulcrum est". In "preditus" the manuscript has "predictus".
- Par. 4: after "obduratus" the scribe wrote "est" and marked it for deletion. Par. 8: "Hoc est uas", an extra "uas" is struck out.
- Par. 11, "Stamen modo uero": "modo" is abbreviated and seems out of place; perhaps a slip. "Omnes enim mors ipsa": the words "mors ipsa" are added in the margin. "Iste trames": the second word is written oddly, something like "strames".
- Par. 13, "mors peccati": perhaps meant as "peccatoris", the death of the sinner.
- Par. 14, "conuersus": a convert (perhaps from Judaism) or a lay brother. The text does not say which.
- Par. 17: the words given to Bede were not traced. "Claritas ... accedens" seems to have lost a word such as "diuinitas".
- Par. 18: "et ne" stands twice in the manuscript. "Vereor" is added above the line.
- Par. 12 and 23: the scribe's marks show that "ipsi dicent", "uero non" and "est dilatio" should be read in that order.
- Par. 23, "declarabat": so in the manuscript; the sense needs "declarabit" (will declare), and it is translated so.
- Par. 25, "in imo" (at the bottom): the strokes could also be read "in uno"; the sense needs "imo". "Dicitur" is written twice.
- Par. 28, "ipsa": so in the manuscript; perhaps "ipsam" (the cross). The complaint about kings and barons fits the crusade called in 1213.
- Par. 29: the closing formula is abbreviated to initials in the manuscript.
'''
out = head + '## Translation\n\n' + '\n\n'.join(E) + '\n\n## Latin text\n\n' + '\n\n'.join(L) + '\n' + notes
out = re.sub(r'^(\d+)\. ', r'**\1.** ', out, flags=re.M)
open(H + 'langton_sub_umbra_illius.md', 'w', encoding='utf8').write(out)
print(len(out), 'characters;', len(L), 'paragraphs')
