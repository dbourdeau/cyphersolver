"""tables2.py : tables.py + deux formes hors liste (AVENANT-2), avant décodage."""
from tables import *
import tables as _t
_t.TO_REPO.update({'Bz':'B','gq':'g'}); _t.A.update({'Bz':_t.REPO['B'],'gq':_t.REPO['g']}); _t.B.update({'Bz':'r','gq':'q'}); _t.SWAP.update({'Bz':'m','gq':'y'})
