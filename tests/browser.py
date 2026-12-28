from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
catalog=json.loads((root/'catalog.json').read_text())
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(root),**kwargs)
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        for w in (930,390,320):
            for motion in ('no-preference','reduce'):
                context=browser.new_context(viewport={'width':w,'height':920},reduced_motion=motion)
                page=context.new_page()
                page.goto(url)
                page.wait_for_function('(n)=>document.querySelectorAll(".control-card").length===n',arg=len(catalog))
                for c in catalog:
                    host=page.locator(c['tag'])
                    host.scroll_into_view_if_needed()
                    assert host.count()==1
                    assert host.evaluate('(h)=>!!h.shadowRoot')
                    page.wait_for_function('(tag)=>Array.from(document.querySelector(tag).shadowRoot.querySelectorAll("img")).every(i=>i.complete&&i.naturalWidth>0)',arg=c['tag'])
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                az=page.locator('aerolite-azimuth-bearing')
                az.get_by_role('slider').press('End');assert az.get_by_role('status').inner_text()=='359° N'
                az.get_by_role('slider').press('Home');assert az.get_by_role('status').inner_text()=='000° N'
                dome=page.locator('aerolite-dome-aperture')
                assert dome.evaluate('(h)=>getComputedStyle(h.shadowRoot.querySelector(".shutter")).zIndex')=='2'
                dome.get_by_role('button',name='Open aperture').click();assert dome.get_by_role('status').inner_text()=='OPEN'
                dome.get_by_role('button',name='Close aperture').click();assert dome.get_by_role('status').inner_text()=='CLOSED'
                focus=page.locator('aerolite-focus-travel')
                focus.get_by_role('slider').press('End');assert focus.get_by_role('status').inner_text()=='100 mm'
                focus.get_by_role('slider').press('Home');assert focus.get_by_role('status').inner_text()=='0 mm'
                page.locator('#control-focus-travel').get_by_role('button',name='Reset').click();assert focus.get_by_role('status').inner_text()=='50 mm'
                if len(catalog)>=6:
                    obj=page.locator('aerolite-objective-selector')
                    obj.get_by_role('button',name='50×').click();assert obj.get_by_role('status').inner_text()=='50× selected'
                    obj.get_by_role('button',name='10×').click();assert obj.get_by_role('status').inner_text()=='10× selected'
                    el=page.locator('aerolite-elevation-angle')
                    el.get_by_role('spinbutton').fill('90');el.get_by_role('spinbutton').press('Tab');assert el.get_by_role('status').inner_text()=='90°'
                    assert el.get_by_role('button',name='Increase five degrees').is_disabled()
                    el.get_by_role('button',name='Decrease five degrees').click();assert el.get_by_role('status').inner_text()=='85°'
                    ch=page.locator('aerolite-observation-channels')
                    for n in ('Infrared','Radio','Spectral'):ch.get_by_role('checkbox',name=n).check()
                    assert ch.get_by_role('status').inner_text()=='4 of 4 enabled'
                    for n in ('Visible','Infrared','Radio','Spectral'):ch.get_by_role('checkbox',name=n).uncheck()
                    assert ch.get_by_role('status').inner_text()=='0 of 4 enabled'
                    page.locator('#control-observation-channels').get_by_role('button',name='Reset').click()
                    assert ch.get_by_role('status').inner_text()=='1 of 4 enabled'
                if len(catalog)>=9:
                    timer=page.locator('aerolite-exposure-timer')
                    timer.get_by_role('spinbutton').fill('1')
                    timer.get_by_role('spinbutton').press('Tab')
                    timer.get_by_role('button',name='Start',exact=True).click()
                    page.wait_for_function("document.querySelector('aerolite-exposure-timer').shadowRoot.querySelector('output').textContent.includes('COMPLETE')")
                    assert timer.locator('output').inner_text()=='0.0 s · COMPLETE'
                    timer.get_by_role('button',name='Reset',exact=True).click()
                    assert timer.locator('output').inner_text()=='10.0 s · READY'
                    wheel=page.locator('aerolite-filter-wheel')
                    wheel.get_by_role('button',name='Blue').click();assert wheel.get_by_role('status').inner_text()=='BLUE'
                    wheel.get_by_role('button',name='Amber').click();assert wheel.get_by_role('status').inner_text()=='AMBER'
                    sky=page.locator('aerolite-sky-tile-navigator')
                    sky.get_by_role('button').press('ArrowRight');assert sky.get_by_role('status').inner_text()=='X 4 · Y 3'
                    sky.get_by_role('button').press('ArrowLeft');assert sky.get_by_role('status').inner_text()=='X 3 · Y 3'
                    sky.get_by_role('button').press('ArrowUp');assert sky.get_by_role('status').inner_text()=='X 3 · Y 2'
                    sky.get_by_role('button').press('Home');assert sky.get_by_role('status').inner_text()=='X 3 · Y 3'
                page.get_by_role('searchbox').fill('focus travel');assert page.locator('.control-card:visible').count()==1
                page.get_by_role('button',name='Reset filters').click();assert page.locator('.control-card:visible').count()==len(catalog)
                print(f'PASS {w}px/{motion}: {len(catalog)} decoded controls; representative mechanical interactions and reversals, filters, no overflow')
                context.close()
        browser.close()
finally:
    server.shutdown()
