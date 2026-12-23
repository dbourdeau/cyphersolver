"""count.py READINGDIR... : v10_relabel.measure_text on every reading file, unchanged code (tools/v10_relabel.py, tools/v2_score.py)."""
import sys,glob,os
h=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[h+'/../../../docs',h]
import v10_relabel as v
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/READING_*.md')):
        m=v.measure_text(open(f,encoding='utf-8').read()); print(f,m['words'],m['holes'],m['doubtful'],m['share'],m['quoted'],m['split'])
