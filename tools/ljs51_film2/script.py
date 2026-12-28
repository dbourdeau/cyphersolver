"""Narration of the LJS 51 film "Can you read a tree?" (second film, Dec 2026).

One entry per spoken line: id, caption text, seconds of silence before it, and (where the voice model needs help)
the spelling it is given. Sources: targets/ljs51corpus/NOTES.md (30v.7, 88v.10, 98v.10, 1r.2, 12v.8/11 sections),
keys_eye/63v.trees.json (tree rule and counts), docs/ljs51corpus.html (corpus counts, compiler), translation_0078_0101.md
(f. 39r quotation). Counts as of 28 Dec 2026.
"""
L = [
 # id, gap before, text, say
 ('a1', 1.8, 'This tree is a letter.', None),
 ('a2', 0.8, 'To read it, count the branches. On the right: one. On the left: one.', 'To read it, count the branches. On the right, one. On the left, one.'),
 ('a3', 1.0, 'The right side picks a word from the old alphabet mnemonic. The left side picks a letter in that word.', None),
 ('a4', 0.9, 'First word, first letter. Alif.', 'First word, first letter. [Alif](/ˈælɪf/).'),
 ('a5', 1.4, 'Three, and three. Third word, third letter. Ya.', 'Three, and three. Third word, third letter. [Ya](/jˈɑː/).'),
 ('b1', 7.6, 'Seventy-nine trees grow on this page. Together they spell two lines of verse. Rather rude ones.', None),
 ('b2', 2.0, 'The page belongs to a medieval book of ciphers, now at the University of Pennsylvania: manuscript LJS 51.', 'The page belongs to a medieval book of ciphers, now at the University of Pennsylvania. Manuscript L J S fifty-one.'),
 ('b3', 3.0, 'Arab scholars wrote the first known accounts of how to break a cipher. Al-Kindi did it in the ninth century. Europe took some six hundred years to catch up.', 'Arab scholars wrote the first known accounts of how to break a cipher. [Al-Kindi](/ælkˈɪndi/) did it in the ninth century. Europe took some six hundred years to catch up.'),
 ('b5', 1.2, 'Their treatises survive. The messages themselves almost never do.', None),
 ('b6', 1.3, 'This is a book of messages. More than two hundred of them, sent between the author, his patron and their colleagues.', None),
 # K. Schmeh, "Dan Bourdeau's greatest find", klausschmeh.net, 20 Dec 2026 (the second sentence is a paraphrase; he says "to my knowledge")
 ('b7', 1.5, 'The cipher expert Klaus Schmeh calls it a magnificent discovery. He knows of no other collection of encrypted messages so large, from so early a time.', 'The cipher expert Klaus [Schmeh](/ʃmˈeɪ/) calls it a magnificent discovery. He knows of no other collection of encrypted messages so large, from so early a time.'),
 ('b4', 2.0, 'The author copied out each cipher, wrote down the answer, and liked to say how fast it fell.', None),
 ('c1', 1.5, 'He never gives his name. But he calls a known treatise “my book”, and he names his ancestor: al-Durayhim.', 'He never gives his name. But he calls a known treatise, my book. And he names his ancestor: [al-Durayhim](/ældʊɹˈaɪhɪm/).'),
 ('c2', 1.0, 'So he is very probably the cryptologist Ibn al-Durayhim.', 'So he is very probably the cryptologist, [Ibn](/ˈɪbən/) [al-Durayhim](/ældʊɹˈaɪhɪm/).'),
 ('d1', 1.8, 'He left the answers, but not the keys. We rebuilt those, sign by sign. Two hundred alphabets. Fourteen thousand signs.', None),
 ('d2', 1.3, 'Until only seven ciphers were left without a full answer.', None),
 ('e1', 1.9, 'Two shared a page, with a note: solved, and nothing written on it.', None),
 ('e2', 1.2, 'So we searched nearly eight hundred thousand lines of Arabic poetry for the same pattern of repeated signs. And there it was: a poem already some five centuries old.', None),
 ('f1', 3.0, 'The third gave itself away. The line of plain Arabic just above it was its own opening.', None),
 ('f2', 1.1, 'And the author’s answer turned up on folio four. The leaves are bound out of order.', None),
 ('g1', 2.2, 'The fourth was only half a cipher. Its other half was forty-six leaves away.', None),
 ('g2', 1.9, 'Joined together, it sings of doves.', None),
 ('h1', 3.2, 'The fifth had its answer torn. A reader, Cameron Wendt, noticed two tiny dots. And a single verse, in a vast anthology, fitted.', None),
 ('i1', 3.2, 'The sixth had no answer anywhere: just fifty-one signs. The computer hunted for a text that fits. Out came a joke, about an old fur.', 'The sixth had no answer anywhere. Just fifty-one signs. The computer hunted for a text that fits. Out came a joke, about an old fur.'),
 ('i2', 1.4, 'I have a fur that did not please me; I turned its width to length. An old one, I made it do: now marvel, I have inherited its land!', 'I have a fur, that did not please me. I turned its width to length. An old one; I made it do. Now marvel: I have inherited its land!'),
 ('j1', 2.6, 'That leaves one. The very first page. A lion stands at the caliph’s gate; and then a second verse, too damaged to read.', 'That leaves one. The very first page. A lion stands at the [caliph’s](/kˈeɪlɪfs/) gate. And then, a second verse, too damaged to read.'),
 ('j2', 1.3, 'Thirty-six signs. Still silent.', None),
 ('m1', 2.2, 'What the treatises explain, this book shows: people sending each other ciphers, and breaking them, some six hundred and seventy years ago.', 'What the treatises explain, this book shows. People sending each other ciphers, and breaking them, some six hundred and seventy years ago.'),
 ('k1', 2.0, 'These readings were made with AI and checked against the photographs. Most still await an expert in Arabic.', 'These readings were made with A.I., and checked against the photographs. Most still await an expert in Arabic.'),
 ('z1', 2.0, 'Now, back to the trees. These four, side by side, make a word.', None),
 ('z2', 2.0, 'Kaf.', '[Kaf](/kˈɑːf/).'),
 ('z3', 0.95, 'Ba.', '[Ba](/bˈɑː/).'),
 ('z4', 0.95, 'Ya.', '[Ya](/jˈɑː/).'),
 ('z5', 0.95, 'Ra.', '[Ra](/ɹˈɑː/).'),
 ('z6', 1.2, 'Kabir. Big.', '[Kabir](/kæbˈɪə/). Big.'),
 ('z7', 2.0, 'Above the trees, the author left a note. I have written it in the tree script, so that whoever knows it may read it.', None),
 ('z8', 1.4, 'Now, you know it.', None),
]
TAIL = 6.5
