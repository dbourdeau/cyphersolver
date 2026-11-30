import sys
from playwright.sync_api import sync_playwright
B='http://localhost:8766/ljs51-book/index.html?book=voynich&embed&dbg&open='
# leaf index -> shot name; open=N shows leaves[N] on the right and leaves[N-1] on the left
cases=[(61,'f68'),(65,'f72'),(78,'f86'),(60,'f67'),(63,'f70')]
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,name in cases:
        pg=b.new_page(viewport={'width':1300,'height':850}); logs=[]
        pg.on('pageerror',lambda e:logs.append(str(e)[:300]))
        pg.goto(B+str(n),wait_until='load'); pg.wait_for_timeout(18000)
        vis=pg.evaluate("!document.getElementById('unfold').hidden")
        print(name,'unfold button',vis,pg.inner_text('#lblL'),'|',pg.inner_text('#lblR'))
        if vis:
            pg.click('#unfold'); pg.wait_for_timeout(9000)
        pg.screenshot(path=f'fo_{name}.png')
        for l in logs: print('ERR',l)
        pg.close()
    b.close()
