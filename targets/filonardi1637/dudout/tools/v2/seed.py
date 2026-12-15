# ajoute les codes de nomenclateur établis par concordance (≥ 3 occurrences concordantes)
import sys,json
SEEDS={'337':['cardinal'],'529':['legato'],'294':['arciuescouo'],'853':['suamaesta'],'934':['uostrasignoria'],'339':['cardinalantonio']}
K=json.load(open(sys.argv[1])); K.setdefault('nomen',{})
for t,v in SEEDS.items():
    K['nomen'][t]=v
    K['logfreq'][t]=min(K['logfreq'].get(t,-4.5),-4.0) if t in K['logfreq'] else -4.5
json.dump(K,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
