"""tables5.py : tables4 + e9 (petit d ou e retourné et bouclé, ∂), c dans la table du dépôt et dans le dessin (AVENANT-LOT3)."""
import tables4, tables as _t
_t.TO_REPO['e9']='e9'; _t.A['e9']=_t.REPO['e9']; _t.B['e9']='c'; _t.SWAP['e9']='d'
