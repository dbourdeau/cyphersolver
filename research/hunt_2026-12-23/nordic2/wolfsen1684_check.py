# Wolfsen, Lisbon, to Fagel, 29 Aug 1684: 3.01.18 inv. 406 scan 130 left. First number = table indicator (33).
# Values e n s v w l of table 33 come from targets/wolfsen1673/NOTES.md (evenswel = 21 15 21 26 14 16 21 28; key: G. Fagerlind, issue #3243).
# The rest (a c d g h i o t) were filled in from this passage; they lie on the table's own alphabetical run.
ct="33 22 21 26 23 9 26 30 26 32 31 15 24 26 21 26 32 21 28 24 26 22 13".split()
known={'21':'e','15':'v','26':'n','14':'s','16':'w','28':'l'}
new={'24':'a','23':'c','22':'d','32':'g','31':'h','30':'i','9':'o','13':'t'}
print('known only:',''.join(known.get(x,'.') for x in ct[1:]))
print('full      :',''.join({**known,**new}.get(x,'?') for x in ct[1:]))
