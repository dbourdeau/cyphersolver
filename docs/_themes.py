"""The curated collections: short sets of write-ups on one subject, for a reader who has no date or method in mind.

They open writeups.html (one card each) and are the "Read" column of the home page; writeups.html#set=<key> shows one.
A write-up belongs in a set only when its own blurb in _manifest.py says so (a siege, a love note, a spy's report): the set
makes no new claim. check() drops nothing silently: a slug that is not a listed write-up stops the build.
"""
COLLECTIONS = [       # key, title, one line, slugs (the first with a picture of its own gives the card its image)
    ('love', 'Love in code', 'Notices in the newspapers, postcards, a binding spell and a royal bride on offer.',
     '''philadelphia10a132 siena12 tsnsj479 timesfanny1853 timesaibara1854 times1874kate blackseal1874 figaro1882linette figaro1887polyphone figaro1893rmay
        benedictsson1887 jessze1900 kottler1900 schnaitheim1902 berlinpostcard1902 ticha1903 dederding1903'''),
    ('spies', 'Spies and informers', 'Reports from people who could not sign their names.',
     '''behn1666 nicolobologna1472 sarzana1477 ferducci1532 chauni1567 letellier1644 beuningen1676 schoning1783 jordan1861 greenhow1861 reyes1890'''),
    ('siege', 'Under siege', 'Malta, Dole, Smolensk, Paris: letters from inside the walls and from the armies outside.',
     '''toledo1565 smolensk1633 osnabruck1633 dole1636 strasbourg1642 colbert1650 ferdinand1552 mayenne1586c2 sega1590 torstenson1645 rakoczi1659
        vilaflor1663 paets1674-oct24 wackerbarth1717 amherst1759 johnston1863 pigeongrammes1870'''),
    ('secret', 'Spells, cures and alchemy', 'Recipes and charms their owners did not want read.',
     '''klogesoren1858 philadelphia10a132 tsk2423 vienna1134 arabe2562 wellcome105 gerlach1252 r4817 receptari1687 qusuny1700 fossey1710 dresdenj345
        wolfenbuettel80 mellon136 fr14765p351'''),
    ('mexico', 'The Mexican Revolution', 'Generals and presidents by telegraph, 1910 to 1923.',
     '''madero1910 mccarty1911 mexico1911 ernestomadero1911 rubionavarrete1913 rubio1913 veracruz1914 carranza1914 dieguez1914 ornelas1914 medina1915
        carranza1915 carranza1916 castro1916 pablogonzalez1916 gonzalez1916 millan1916 pesqueira1916 cabrera1916 washington1916 murguia1916 trevino1916
        estrada1916 obregon1916_calles calles1916 eaglepass1917 pesqueira1917 atoyac1918 maiocotte1920 zertuche1920 villarreal1920 gutierrez1923
        obregon1923 amaro1923 colunga1923 tijuana1923'''),
    ('unaided', 'Broken from the ciphertext alone', 'No key, no crib, no earlier reading used, and at least 95% of the text deciphered.', None),
]


def build(pages, ct):
    """[(key, title, line, [slug])] for the listed pages; 'unaided' is counted from the method and extent, not listed by hand."""
    by = {p['slug']: p for p in pages}
    out = []
    for key, title, line, slugs in COLLECTIONS:
        if slugs is None:
            got = [p['slug'] for p in sorted(pages, key=lambda p: p['y']) if p.get('method') == ct and p.get('extent') == 'complete']
        else:
            got = slugs.split()
            bad = [s for s in got if s not in by]
            if bad: raise SystemExit(f'_themes.py, collection {key}: not listed write-ups: {", ".join(bad)}')
        out.append((key, title, line, got))
    return out
