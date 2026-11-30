from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,name,view in [(78,'f86',None),(40,'p40',None)]:
        pg=b.new_page(viewport={'width':1300,'height':850})
        pg.goto('http://localhost:8766/ljs51-book/index.html?book=voynich&embed&dbg&open=%d'%n,wait_until='load'); pg.wait_for_timeout(18000)
        if name=='f86': pg.click('#unfold'); pg.wait_for_timeout(10000)
        pg.screenshot(path=f'z_{name}.png'); pg.close()
    b.close()
