"""etiquette.py DRAFT SIGNS A|B KEY > READING : étiquetage S/P mécanique (autotag.py du dépôt, sans changement) avec la table A ou B."""
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','cle-gelee'))
import tables2, tables as T, decode_lot3 as L
S=getattr(T,sys.argv[3]); L.SIGN.clear(); L.SIGN.update(S); L.NULLS.clear(); L.NULLS.update(T.NULLS)
import autotag
sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],sys.argv[4]]; autotag.main()
