import re,html,glob,os
D={}
for f in glob.glob('wz/desc/*.html'):
    t=open(f,encoding='utf8',errors='replace').read(); i=t.find('id="inhalt"')
    s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',t[i:],flags=re.S)))
    D[os.path.basename(f)[:-5]]=s
