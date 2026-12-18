"""Build an offline sign sheet from the original JPEG using Pillow. No marks drawn on ink."""
import base64
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import random
import sys
from PIL import Image, ImageOps

DIGEST = 'd458c966d1339199f2b715d406e61d42dd7648779d6df8e9987180f32fed77f7'
BOXES = """site role expected left top right bottom
5.2 test W 1300 1072 1477 1185
10.1 test W 1790 1194 1964 1301
11.2 test W 2914 1190 3082 1302
12.2 test T 872 1301 1042 1417
13.6 test T 1718 1300 1886 1410
7.6 test I 2740 1053 2874 1182
8.1 test I 3070 1037 3235 1170
6 test M 1704 1066 1961 1188
2.2 extra W 3195 822 3382 931
4.3 extra U 1608 948 1760 1062
9.7 compare I 1616 1192 1737 1308
10.6 compare I 2430 1190 2564 1300
16.2 compare C 1905 1415 2016 1522
15.1 control C 1491 1430 1617 1532
15.2 control S 1616 1410 1758 1528
14.2 control B 910 1430 1040 1534
14.3 control F 1040 1426 1190 1534
14.4 control X 1204 1432 1302 1530
14.5 control A 1305 1434 1429 1530
20.3 control E 1713 1548 1829 1652
3.3 compare V 1136 961 1255 1064
4.2 control S 1505 947 1642 1061
13.3 control S 1346 1304 1471 1416
9.2 control F 947 1179 1108 1311
9.5 compare O 1303 1193 1445 1306
10.3 control X 2068 1193 2185 1304
10.4 control Z 2185 1195 2304 1355
10.7 compare N 2569 1197 2706 1299
7.1 control G 2049 1057 2185 1175
7.3 compare V 2370 1086 2477 1170
7.4 control E 2470 1072 2597 1175
7.5 compare F 2585 1070 2744 1170
13.5 control Q 1590 1324 1705 1414
13.7 control E 1884 1300 2018 1417
19.4 control N 1168 1548 1283 1654
17.2 control F 2712 1415 2870 1517
18.2 control B 3147 1427 3271 1523
20.1 control F 1398 1545 1566 1641
20.2 compare A 1589 1557 1706 1645
20.4 compare U 1846 1548 1988 1649"""

HTML = """<!doctype html>
<html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Handwriting study · 1865</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1040px;background:#f5f3ef;color:#202a2b;font:17px/1.5 system-ui;padding:1rem}
h1{font:2.2rem Georgia;margin:.4em 0}p{max-width:76ch}header{position:sticky;top:0;background:#f5f3ef;padding:.6rem 0;display:flex;flex-wrap:wrap;align-items:center;gap:1em;border-bottom:1px solid #bfbab2}
main{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,295px),1fr));padding:1rem 0}
article{background:white;border:1px solid #d3cec3;border-radius:.6em;padding:.7rem}
figure{height:200px;margin:0;display:grid;place-items:center}img{width:100%;height:100%;max-height:200px;object-fit:contain}
input,button,select{border:1px solid #a9b0ab;border-radius:.4em;font:inherit;padding:.4rem}
input[type=text]{width:49%}select{width:48%}button{color:white;background:#245953;cursor:pointer}
button:disabled{opacity:.55}small{color:#526367}
</style>
<h1>Reading handwritten capitals</h1>
<p>Record the central ink in each crop. Enter one or more letters, or ? if uncertain. Use a slash for alternatives.
Ignore dashes, stray marks and fragments at the edges. Each crop comes from the same 1865 manuscript passage.
Go by the strokes alone. Avoid consulting a transcription. Select confidence for each response.</p>
<p>These are shuffled extracts from U.S. National Archives, RG 109. Contrast mode uses the same pixels in grayscale
with stretched brightness. Everything stays in this tab until you save a file. Save before closing or reloading.</p>
<header><label><input id=contrast type=checkbox> Contrast</label>
<span id=progress></span><button id=save>Save responses</button><small id=state></small></header>
<main></main>
<script>
const data = REPLACE_IMAGES
const tag = 'REPLACE_ID'
const items = data.map(([a,b],i)=>{
 const box=document.createElement('article')
 const n='Item '+String(i+1).padStart(2,'0')
 box.innerHTML='<b>'+n+'</b><figure><img alt="Manuscript crop"></figure><input type=text maxlength=18 placeholder="Reading" autocomplete=off spellcheck=false> <select><option value="">Confidence</option><option>High</option><option>Medium</option><option>Low</option><option>Unreadable</option></select>'
 const image=box.querySelector('img'), field=box.querySelector('input'), level=box.querySelector('select')
 field.setAttribute('aria-label',n+' reading')
 level.setAttribute('aria-label',n+' confidence')
 function refresh(){ image.src='data:image/png;base64,'+(document.querySelector('#contrast').checked?b:a) }
 refresh()
 document.querySelector('#contrast').addEventListener('change',refresh)
 document.querySelector('main').append(box)
 return {id:i+1,field,level}
})
function response(){return items.map(({id,field,level})=>({id,reading:field.value.trim(),confidence:level.value}))}
function update(){
 const n=response().filter(r=>r.reading&&r.confidence).length
 document.querySelector('#progress').textContent=n+' / '+items.length+' complete'
 document.querySelector('#state').textContent=''
}
document.querySelector('main').addEventListener('input',update)
update()
document.querySelector('#save').onclick=()=>{
 const file=new Blob([JSON.stringify({study:tag,answers:response()},null,2)],{type:'application/json'})
 const link=document.createElement('a')
 link.href=URL.createObjectURL(file)
 link.download='responses-'+tag+'.json'
 link.click()
 setTimeout(()=>URL.revokeObjectURL(link.href),2000)
 document.querySelector('#state').textContent='Download requested'
}
</script></html>
"""


def encode(im):
    buf = BytesIO()
    im.save(buf, 'PNG', icc_profile=None)
    return base64.b64encode(buf.getvalue()).decode('ascii')


def build(source, out, seed):
    data = source.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError('Use the original vol. 11 frame 0046')
    page = Image.open(BytesIO(data))
    lines = BOXES.splitlines()
    rows = lines[1:]
    random.Random(seed).shuffle(rows)
    images = []
    for line in rows:
        tile = page.crop(tuple(map(int, line.split()[3:])))
        images.append([encode(tile), encode(ImageOps.autocontrast(tile.convert('L'), cutoff=(0.8,6)))])
    tag = sha256(json.dumps(images).encode()).hexdigest()[:12]
    out.mkdir(parents=True, exist_ok=True)
    html = HTML.replace('REPLACE_ID',tag).replace('REPLACE_IMAGES',json.dumps(images))
    (out/'sheet.html').write_text(html, encoding='utf-8')
    key = 'study item '+lines[0]+'\n'+''.join(f'{tag} {i} {r}\n' for i,r in enumerate(rows,1))
    (out/'private-key.tsv').write_text(key.replace(' ','\t'))
    print(tag, len(rows), 'crops', sha256(html.encode()).hexdigest())


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]))
