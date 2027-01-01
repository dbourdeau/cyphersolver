"""usage: python3 -I -B mesure_1575.py sheet_5085 notice_5085 sheet_1575 notice_1575
Descriptive only: the table learned on the whole of 5085 is applied to 1575."""
import importlib.util,os,sys
s=importlib.util.spec_from_file_location('mesure',os.path.join(os.path.dirname(os.path.abspath(__file__)),'mesure.py'))
M=importlib.util.module_from_spec(s); s.loader.exec_module(M)
a,b,c,d=sys.argv[1:5]
t,_=M.learn(M.sheet(a),M.notice(b)); print(f'table learned on the whole of 5085: {len(t)} numbers')
M.test(M.sheet(c),M.notice(d),t,0,1575,'1575 (descriptive, the "criterion met" flag does not apply)')
