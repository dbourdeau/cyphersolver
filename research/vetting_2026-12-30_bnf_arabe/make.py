"""Writes candidates.json for this folder. Hand-written rows; run once before merge.py."""
import json, os
IIIF = 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/%s/f%d/full/max/0/default.jpg'
GAL = 'https://gallica.bnf.fr/ark:/12148/%s/f%d.item'
AM = 'https://archivesetmanuscrits.bnf.fr/ark:/12148/%s'
DEC = 'decode_search.py on 30 Dec 2026 for "%s", "Jildaki" and "Arabic": no Arabic-script record (the shelfmark search only returned the unrelated record of that number)'
TOM = 'cryptiana.web.fc2.com code/unsolved.htm fetched 30 Dec 2026 (126 kB) and searched for "arab" and "jildak": the one hit is about Venetian ciphers with Arabic figures; nothing on this text'
LAS = 'cryptiana.web.fc2.com code/GL.htm fetched 30 Dec 2026 (185 kB): no Arabic item; this is not diplomatic material'
KNOWN = 'known.py 30 Dec 2026 for the shelfmark and the Gallica ark: no catalogue entry, lead or target for this text. '

def row(sh, arks, notice, dec, lit, ed, seen, cipher, key, dup, searches, **k):
    links = [{'label': 'Gallica, Arabe %s (view %d)' % (s, v), 'href': GAL % (a, v)} for s, a, v in arks]
    links += [{'label': 'IIIF image, Arabe %s, view %d' % (s, v), 'href': IIIF % (a, v)} for s, a, v in arks]
    links += [{'label': 'BnF Archives et manuscrits notice', 'href': AM % n} for n in notice]
    e = dict(shelfmark=sh, language='Arabic', region='Other', cls='C', links=links, seen='image',
             source='Page-by-page sweep of the BnF Arabe manuscripts, Dec 2026; vetted 30 Dec 2026',
             needs_archive_scan='no', outcome='attempted, open',
             access_note='Scan free on Gallica; gallica.bnf.fr is 403 to scripts, the openapi.bnf.fr IIIF route works.', **k)
    e['prior_art'] = 'open (checked 30 Dec 2026: DECODE search, cryptiana unsolved.htm and GL.htm, BnF notice, web searches; no reading found)'
    e['vetting'] = dict(date='2026-12-30', by='claude session 30 Dec 2026, BnF Arabe sweep',
        seen=dict(kind='scan', where=IIIF % (arks[0][1], arks[0][2]), extent=seen, cipher=cipher),
        prior_art=dict(decode=DEC % dec, tomokiyo=TOM, lasry=LAS, edition=ed, literature=lit),
        key_check=key, duplicates=KNOWN + dup, searches=searches, verdict='open')
    return e

rows = []
rows.append(row(
    'Paris, BnF, Département des Manuscrits, Arabe 2340 f. 198 and Arabe 6683',
    [('2340', 'btv1b11002259f', 201), ('6683', 'btv1b525228785', 182)], ['cc302590', 'cc33636z'], 'Arabe 2340", "Arabe 6683',
    'Web searches 24 and 30 Dec 2026 (English and Arabic, title, author, wording of the passage): no study or solution. Mrayati and others list al-Jildaki\'s chapter among the Arabic cryptology texts (muslimheritage.com cryptology01.pdf) without a word on this script. Ullmann (1970, 1972), cited in the BnF notices, was not opened.',
    'The 1891 lithograph (Google Books TT_gAAAAMAAJ) leaves this part of the chapter out (seen). The machine text of the modern edition in OpenITI breaks off at the start of the chapter. The last pages of the printed modern edition were NOT seen, so a reading there cannot be excluded.',
    'both copies seen: about 68 signs in Arabe 6683 and 63 in Arabe 2340, some 35 shapes, no word division; about nine signs in ten agree',
    'Invented signs (zigzags, ringed strokes, crosses, a box with an X, a gate with feet), read right to left. No gloss. The author says he could not set the script in order, asks the reader to work it out, and leaves a space for the answer; both copies still show the space.',
    'No key held. About 480 alphabets in other BnF Arabic manuscripts compared by eye, among them all of Arabe 2676, 2703 and the author\'s own: none fits. The author passes on that it is "the luminous script", whose key stands above it; only a few signs agree.',
    'al-Jildaki is named elsewhere in the repository only for his alphabets and other works.',
    [dict(query='web: al-Jildaki "Durrat al-ghawwas" secret alphabets cipher undeciphered script', result='the work is listed; no undeciphered script discussed'),
     dict(query='web (Arabic): al-Jildaki, the title, and the sentence asking the reader to work the script out', result='no copy of the passage and no reading'),
     dict(query='web: Forster al-Jildaki Durrat al-ghawwas alphabets chapter edition', result='no study of the chapter found')],
    year=1340, date='14th century (al-Jildaki); copies of the 16th century (Arabe 2340) and April-May 1616 (Arabe 6683)',
    title='The script al-Jildaki could not read: about 68 invented signs in his Durrat al-ghawwas (14th century)',
    correspondents='al-Jildaki, alchemist, quoting signs he found engraved; their maker is unknown', place='Damascus or Cairo (the author); the signs are of unknown origin',
    period='unknown',
    folio_note='Arabe 2340, Gallica view 201, foot of the right page and top of the left; Arabe 6683, view 182. In the chapter on alphabets.',
    status='Unread. A 14th-century author says he could not work this script out and left a space for the solution. Attempted 24 Dec 2026 without a reading. The readings of the Arabic around it are by an AI model; no reader of Arabic has checked them.',
    why='An unsolved cipher set as a challenge by a well-known medieval alchemist, with two copies online to check the signs against each other.',
    importance=4, solvability=2, difficulty=5,
    score_note='About 68 signs with some 35 shapes: too short and too varied for letter counts alone; needs a key, a third copy or a sure crib.',
    verify='See the end of the alphabets chapter in the modern printed edition and in other manuscripts, where a reader may have filled the space. Transcribe both copies twice, independently.'))
rows.append(row(
    'Paris, BnF, Département des Manuscrits, Arabe 6139, Gallica view 77',
    [('6139', 'btv1b10031478x', 77)], ['cc33148s'], 'Arabe 6139',
    'Web searches 24 and 30 Dec 2026 (shelfmark, titles, the story of the tablet): no study and no second copy found. Ullmann (1970), cited in the BnF notice, was not opened.',
    'No edition of the recipe book found. The BnF notice (Blochet, with a reference to Vajda\'s typed notices) does not mention the signs; Vajda\'s notice was not read for this.',
    'one passage of about 37 signs, some 26 shapes, over three lines, at a recipe for tin and mercury',
    'Invented signs (strokes, crosses, triangles, a star, a fan and a double cross on base lines). The text says they were copied from a written tablet and that "above these letters was some kind of translation", which this copy leaves out.',
    'No key held. Compared by eye with the alphabets of about ten other BnF manuscripts, and by program with 116 alphabets: no fit better than chance.',
    'It is named in targets/arabe2703/NOTES.md as a text that its alphabets do not fit.',
    [dict(query='web: BnF "Arabe 6139" alchemy tablet letters recipe cipher', result='nothing on this manuscript'),
     dict(query='web, 24 Dec 2026: wording of the tablet story', result='no second copy')],
    year=1300, date='early 14th century (BnF); perhaps later 14th century, if the author is the Ibn Sa\'d al-Ansari said to have died after 766 AH (1364-65)',
    title='Signs copied from a tablet in an Arabic alchemical recipe book, with their "translation" left out (Arabe 6139)',
    correspondents='anonymous recipe in a book given to Ibn Sa\'d al-Ansari', place='Egypt (hand)', period='unknown',
    folio_note='Gallica view 77, the page facing f. 79; recipe about 40.',
    status='Unread. Attempted twice (23-24 Dec 2026). The writer says the signs once had a translation above them, which he did not copy. The story of the tablet may be a literary device. The Arabic was read by an AI model; no reader of Arabic has checked it.',
    why='An early example of a sign cipher in an Arabic recipe, said by its own copyist to have had a decipherment.',
    importance=3, solvability=1, difficulty=5,
    score_note='37 signs with about 26 shapes: more varied than any 37-letter stretch of Arabic tested, so not a plain one-sign-one-letter cipher unless signs are joined or split. Needs a second copy.',
    verify='Look for another copy of the recipe book with the gloss above the signs; check Vajda\'s notice for the date.'))
rows.append(row(
    'Paris, BnF, Département des Manuscrits, Arabe 2685, Gallica view 82',
    [('2685', 'btv1b10884379s', 82)], ['cc305983'], 'Arabe 2685',
    'One web search 30 Dec 2026 (shelfmark, magic, the two recipes): nothing on this manuscript. Vajda\'s typed notice was not read.',
    'No edition known. The BnF notice (de Slane) gives date, hands and titles and does not mention any secret writing.',
    'two recipes on the right-hand page, about 26 signs in the lines, with one word drawn again in the margin; all 290 views of the volume looked at for a key',
    'Invented signs stand for the ingredients: "to walk on water, if you smear your feet with [about 13 signs]"; "to stop gunpowder, take [about 9 signs], 21 qirats, and recite over it [4 signs]". The margin repeats the gunpowder word as "a clear version", still in signs.',
    'No key in the volume. The script on views 196-197 has its key there but is a different one. Other alphabets compared by eye: no fit.',
    'The signs of view 17 (about 25, in another recipe) may be the same script; not decided, so not counted here.',
    [dict(query='web: BnF "Arabe 2685" magic cipher alphabet ingredients walking on water gunpowder', result='no result about this manuscript')],
    year=1656, date='1066 AH (1655-56)',
    title='Hidden ingredients in two Arabic magical recipes, for walking on water and for stopping gunpowder (Arabe 2685)',
    correspondents='anonymous collection of recipes', place='unknown', period='1651-1700',
    folio_note='Gallica view 82, right-hand page and its margin.',
    status='Unread. Looked at 23 Dec 2026: the gunpowder word would fit "flower of the sun" by its repeats, but other phrases fit too, so nothing is claimed. The Arabic was read by an AI model; no reader of Arabic has checked it.',
    why='A clear use of cipher to hide the working part of a recipe, with the clear sentence around it to limit the answer.',
    importance=2, solvability=2, difficulty=4,
    score_note='About 26 signs in three short groups; the context helps, the length does not.',
    verify='Decide whether view 17 uses the same signs; look for the same two recipes in clear in other books of this kind.'))
rows.append(row(
    'Paris, BnF, Département des Manuscrits, Arabe 4940, Gallica view 46',
    [('4940', 'btv1b10031844d', 46)], ['cc326155'], 'Arabe 4940',
    'One web search 30 Dec 2026 (shelfmark, Madagascar or Comoros, colophon, secret writing): nothing on this manuscript. Vajda\'s typed notice was not read.',
    'No edition known. The BnF notice gives title, date and the old number "Madécasse 9" and does not mention the signs.',
    'one line of 14 signs in the colophon, some with Arabic vowel marks and dots',
    '"These books were finished on Thursday 15 in the month of Rajab, and was [14 invented signs], and the Hijra 1258." Repeat pattern of the signs: A B C D E F G H I B I J C I (the last sign is underlined and may differ). No gloss.',
    'No key held; none of the 46 alphabets of Arabe 6134 fits as a whole.',
    'A different manuscript from catalogue 3812, another enciphered copyist\'s name.',
    [dict(query='web: BnF "Arabe 4940" Madagascar OR Comores magic 1258 colophon secret writing', result='no result about this manuscript')],
    year=1842, date='Rajab 1258 AH (August-September 1842)',
    title='Copyist\'s name in 14 invented signs in an Arabic colophon of 1842 (Arabe 4940, formerly Madécasse 9)',
    correspondents='the copyist', place='probably Madagascar or the Comoros (old shelfmark)', period='1801-1900',
    folio_note='Gallica view 46, in the colophon.',
    status='Not solved. A tentative reading (26 Dec 2026) makes the first 11 signs "Abd al-Rahman bin", from the pattern of repeats and the vowel marks; the father\'s name is open and nothing outside the line confirms any of it. The Arabic was read by an AI model; no reader of Arabic has checked it.',
    why='A dated copyist\'s signature in cipher from the western Indian Ocean, with vowel marks that help the solver.',
    importance=2, solvability=3, difficulty=3,
    score_note='14 signs only, but a name in a fixed place with vowel marks; a second signed manuscript by the same hand would settle it.',
    verify='Look for the same hand or signs in the other manuscripts given in 1853 (the "Madécasse" numbers).'))
lead = row(
    'Paris, BnF, Département des Manuscrits, Arabe 5099, ff. 110-111',
    [('5099', 'btv1b10031950d', 112)], ['cc32717t'], 'Arabe 5099',
    'Five web searches 25-30 Dec 2026: no solution found.', 'P. Kraus, Textes choisis (1935), p. 540, prints the line sign by sign with no reading and no note.',
    'one line of 23 or 24 signs, and about 30 scattered signs of another kind', 'Mostly shapes like Arabic digits, some with loops and strokes.', 'No key held; digit keys and Jabirian alphabets tried without result.', '',
    [], year=1550, date='16th-century copy of a much older text',
    title='Line of 23 unexplained signs in Jabir ibn Hayyan\'s Kitab al-Hasil (Arabe 5099)', correspondents='text under the name of Jabir ibn Hayyan', place='unknown', period='unknown',
    folio_note='f. 111r, Gallica view 112, left page; scattered signs on f. 110.',
    status='Unread, attempted. Printed by Kraus in 1935 without a reading. Not established that the signs are a cipher (they may be magic characters or key marks), so kept as a lead on 30 Dec 2026.',
    why='Signs in the running text of a Jabirian alchemical work, passed over in silence by its editor.', importance=3, solvability=1, difficulty=5,
    score_note='Too short and too varied to solve alone.', verify='Other copies: Istanbul, Jarullah 1641, ff. 91-119; Tehran, Majlis 734 (from Kraus no. 323; neither seen).')
del lead['vetting']
rows.append(lead)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
