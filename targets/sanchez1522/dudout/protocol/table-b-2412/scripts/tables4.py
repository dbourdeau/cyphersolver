"""tables4.py : tables3 + trois formes du lot 2 (AVENANT-LOT2). xl = x bouclé à droite ; xc = le même, barré ; nx = n lié à une croix."""
import tables3, tables as _t
_t.TO_REPO['xl']='xm'; _t.A['xl']=_t.REPO['xm']; _t.B.update({'xl':'m','xc':'x'})
_t.SWAP.update({'xl':'g','xc':'g'})
