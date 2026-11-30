import sys
from playwright.sync_api import sync_playwright
B='http://localhost:8766/ljs51-book/'
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1300, 'height': 850})
    logs=[]
    pg.on('console', lambda m: logs.append(m.type+': '+m.text[:200]) if m.type=='error' else None)
    pg.on('pageerror', lambda e: logs.append('PAGEERROR '+str(e)[:300]))
    pg.goto(B+'index.html?book=voynich&embed&open=10&dbg', wait_until='load'); pg.wait_for_timeout(15000)
    # turn forward with the button, mid-animation shot
    pg.click('#fwd'); pg.wait_for_timeout(450); pg.screenshot(path='i1.png'); pg.wait_for_timeout(2500)
    print('after fwd:', pg.inner_text('#lblMid'))
    # drag the right page leftwards
    pg.mouse.move(850,420); pg.mouse.down(); 
    for x in range(850,350,-50): pg.mouse.move(x,400); pg.wait_for_timeout(60)
    pg.screenshot(path='i2.png'); pg.mouse.up(); pg.wait_for_timeout(2500)
    print('after drag:', pg.inner_text('#lblMid'))
    pg.click('#back'); pg.wait_for_timeout(2500); print('after back:', pg.inner_text('#lblMid'))
    # slider jump
    pg.evaluate("window.__b.goTo(70)"); pg.wait_for_timeout(5000); print('goTo70:', pg.inner_text('#lblMid'))
    pg.keyboard.press('Home'); pg.wait_for_timeout(5000); print('home:', pg.inner_text('#lblMid'))
    pg.keyboard.press('End'); pg.wait_for_timeout(5000); print('end:', pg.inner_text('#lblMid')); pg.screenshot(path='i3.png')
    # rooms page
    pg.goto(B+'rooms.html?book=voynich&open=40&room=mogila&dbg', wait_until='load'); pg.wait_for_timeout(30000)
    pg.screenshot(path='i4.png')
    print('rooms title/btn:', pg.inner_text('#openDesk'), '|', [pg.get_attribute(i,'aria-current') for i in ('#pickLjs51','#pickVoynich')])
    for l in logs[:15]: print(l)
    b.close()
