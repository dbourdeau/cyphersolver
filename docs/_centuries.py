"""The century buckets shared by the landing page's phone chart and table (_build_stats.py) and by the Century filter of
writeups.html (_build_site.py): (key, name, short label for a narrow column). The key is the one in a #century= link.
From 1000 every century has its own; site.js still understands the old key 'early' (before 1400), kept in shared links.
"""
CENTURIES = [('bc', 'BC', 'BC'), ('first', 'AD 1&ndash;999', '&lt;1000')] + [(f'{c}00s',) * 3 for c in range(10, 20)]

def key_of(y):
    """The bucket of a year; a year BC is negative."""
    return 'bc' if y < 0 else 'first' if y < 1000 else f'{int(y) // 100}00s'
