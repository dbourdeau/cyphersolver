"""tiers_amen.py: same as tiers.py / make_read.py, with the key of frozen/SYSTEM_AMEN.md (1,12,5,13). Digits are clear and break runs, as in decode.py; for this letter only the date line has digits."""
import sys; sys.path.insert(0,'code'); import decode; decode.K=(1,12,5,13)
import tiers
if __name__=='__main__':
    if sys.argv[1]=='--read':
        sys.argv=[sys.argv[0]]+sys.argv[2:]; exec(open('code/make_read.py').read())
    else: tiers.main()
