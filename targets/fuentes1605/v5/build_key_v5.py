"""Key v5 (proposed): key v4 (v4/key_v4.tsv, unchanged) + values read AFTER the held-out measure of N15, off the
decodes of N15, N21, N22 and N24 against their clear leaves. Run from the target folder: python3 v5/build_key_v5.py
-> v5/key_v5.tsv. The fourth column counts the places in these four letters where the value was seen."""
key={l.split('\t')[0]:l.split('\t')[1] for l in open('v4/key_v4.tsv') if not l.startswith('group')}
ADD=[  # group, value, letters where seen (places)
('fur','frontera','N15'),('fes','mente','N15 x2, N22 x2'),('304','d','N15 x3'),('bu','amistad','N15'),('93','i','N15 x6'),
('fal','vasallo','N15 x2'),('rar','intencion','N15 x2 (once the clear leaf has instrucion)'),('192x','efecto','N15'),
('gis','mismo','N15 x2'),('2376','pare','N15 x2'),('275x','puerta','N15 x2'),('cal','tanto','N15, N22 x5'),
('110','confianza','N15'),('128','designio','N15'),('yir','italiano','N15'),('dor','frances','N15 x2'),('209','español','N15, N22'),
('119','conveniente','N15'),('gil','vuestro','N15 x2'),('te','fre','N15'),('244','pero','N15'),('pi','bri','N15 x2, N24'),
('83x','lle','N15'),('ma','cla','N15'),('213','execucion','N15'),('104','qu','N15'),('dal','trata','N15'),
('170','disimulacion','N15 x2'),('tes','satisfecho','N15'),('rir','intento','N15'),('164','dios','N15, N22'),
('p','h','N15, N24 x2'),('g','z','N15, N22 x2'),('b','t','N24 x4'),
('Zzus','su majestad','N22, N24 x3'),('gul','vuestra majestad','N22 x5'),('hel','vuestra excelencia','N24 x7'),
('195','embaxador','N22'),('tas','satisfaccion','N22 x2'),('ba_','alguna','N22'),('ba','algunos','N22 x2'),('257','porque','N22'),
('gir','fundamento','N22'),('160','diferencia','N22 x2'),('Ki','pri','N22 x3'),('241','particular','N22 x2'),('xes','seguridad','N22'),
('nos','numero','N22'),('quas','relacion','N22'),('nas','noticia','N22'),('co','agora','N22 x2'),('ra_','cavallero','N22'),
('60_','ña','N22 x2'),('227','distrito','N22'),('dos','marquesa','N22 x4'),('xus','siempre','N21, N22'),('208','españa','N22'),
('ges','ministro','N22'),('tras','correspondencia','N22'),('nus','nunca','N22'),('229','ofrecimiento','N22'),('mos','ninguno','N22'),
('ri','causa','N22'),('cir','forma','N22'),('si','dri','N22'),('236','papa','N24'),('382','h','N24'),('tu','fru','N21'),('gol_','vuestro','N21')]
new=0
for t,v,w in ADD:
    if t not in key: new+=1
    key[t]=v
src={t:w for t,v,w in ADD}
with open('v5/key_v5.tsv','w') as f:
    f.write('group\tvalue\tstatus\tseen_v5\n')
    for t,v in key.items(): f.write(f"{t}\t{v}\t{'v5 (read after the N15 test)' if t in src else 'v4'}\t{src.get(t,'-')}\n")
print(len(key),'values,',new,'new')
