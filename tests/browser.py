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
                    page.wait_for_function('(tag)=>Array.from(document.querySelector(tag).shadowRoot.querySelectorAll("img:not([hidden])")).every(i=>i.complete&&i.naturalWidth>0)',arg=c['tag'])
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
                if len(catalog)>=12:
                    search=page.locator('aerolite-star-catalogue-search')
                    search.get_by_role('searchbox').fill('veg')
                    assert search.get_by_role('status').inner_text()=='1 match'
                    search.get_by_role('button',name='Vega').click()
                    assert search.get_by_role('status').inner_text()=='Vega selected'
                    search.get_by_role('searchbox').fill('unknown')
                    assert search.get_by_role('status').inner_text()=='0 matches'
                    note=page.locator('aerolite-session-notes')
                    note.get_by_role('textbox').fill('Clear sky')
                    note.get_by_role('button',name='Save',exact=True).click()
                    assert note.get_by_role('status').inner_text()=='Saved note · 9 characters'
                    note.get_by_role('button',name='Clear',exact=True).click()
                    assert note.get_by_role('textbox').input_value()==''
                    note.get_by_role('button',name='Undo',exact=True).click()
                    assert note.get_by_role('textbox').input_value()=='Clear sky'
                    coord=page.locator('aerolite-coordinate-plate')
                    coord.get_by_label('RA hours').fill('24')
                    assert coord.get_by_role('button').is_disabled()
                    coord.get_by_label('RA hours').fill('12.75')
                    coord.get_by_label('Declination °').fill('10.25')
                    context.grant_permissions(['clipboard-read','clipboard-write'])
                    coord.get_by_role('button').click()
                    page.wait_for_function("document.querySelector('aerolite-coordinate-plate').shadowRoot.querySelector('output').textContent.startsWith('Copied:')")
                    assert page.evaluate('navigator.clipboard.readText()')=='RA 12.75h · DEC +10.25°'
                if len(catalog)>=15:
                    date=page.locator('aerolite-observation-date')
                    date.locator('input').fill('2028-02-28')
                    date.get_by_role('button',name='Next day').click()
                    assert date.get_by_role('status').inner_text()=='2028-02-29'
                    date.get_by_role('button',name='Next day').click()
                    assert date.get_by_role('status').inner_text()=='2028-03-01'
                    date.get_by_role('button',name='Previous day').click()
                    assert date.get_by_role('status').inner_text()=='2028-02-29'
                    offset=page.locator('aerolite-utc-offset-clock')
                    assert offset.get_by_role('status').inner_text()=='00:00 · next day'
                    offset.get_by_label('UTC time').fill('02:15')
                    offset.get_by_label('UTC offset').select_option('-480')
                    assert offset.get_by_role('status').inner_text()=='18:15 · previous day'
                    offset.get_by_label('UTC offset').select_option('345')
                    assert offset.get_by_role('status').inner_text()=='08:00 · same day'
                    duration=page.locator('aerolite-session-duration')
                    assert duration.get_by_role('status').inner_text()=='3h 45m · usable'
                    duration.get_by_label('Break (min)').fill('250')
                    assert duration.get_by_role('status').inner_text()=='Break exceeds session'
                    duration.get_by_label('Break (min)').fill('30')
                    assert duration.get_by_role('status').inner_text()=='3h 30m · usable'
                if len(catalog)>=18:
                    checklist=page.locator('aerolite-observation-checklist')
                    checklist.get_by_role('checkbox',name='Calibrate optics').check()
                    assert checklist.get_by_role('status').inner_text()=='1 of 3 ready'
                    assert checklist.get_by_role('checkbox',name='Mark all ready').evaluate('(el)=>el.indeterminate')
                    checklist.get_by_role('checkbox',name='Mark all ready').check()
                    assert checklist.get_by_role('status').inner_text()=='3 of 3 ready'
                    checklist.get_by_role('checkbox',name='Mark all ready').uncheck()
                    assert checklist.get_by_role('status').inner_text()=='0 of 3 ready'
                    priority=page.locator('aerolite-target-priority')
                    priority.get_by_role('combobox').select_option('Rigel')
                    priority.get_by_role('button',name='Move target up').click()
                    assert priority.get_by_role('status').inner_text()=='Vega → Rigel → Altair'
                    priority.get_by_role('button',name='Move target down').click()
                    assert priority.get_by_role('status').inner_text()=='Vega → Altair → Rigel'
                    export=page.locator('aerolite-observation-export')
                    with page.expect_download() as event: export.get_by_role('button').click()
                    rows=json.loads(event.value.path().read_text())
                    assert rows[0]['target']=='Vega' and rows[1]['exposure_seconds']==45 and 'notes' in rows[0]
                    export.get_by_role('checkbox',name='Include notes').uncheck()
                    export.get_by_role('combobox').select_option('csv')
                    with page.expect_download() as event: export.get_by_role('button').click()
                    assert event.value.path().read_text()=='target,exposure_seconds\n"Vega","30"\n"Altair","45"\n'
                if len(catalog)>=21:
                    bracket=page.locator('aerolite-exposure-bracket')
                    assert bracket.get_by_role('status').inner_text()=='4s / 8s / 16s'
                    bracket.get_by_label('Base seconds').fill('4')
                    bracket.get_by_label('EV separation').select_option('2')
                    assert bracket.get_by_role('status').inner_text()=='1s / 4s / 16s'
                    bracket.get_by_label('Base seconds').fill('0')
                    assert bracket.get_by_role('status').inner_text()=='Enter 0.25–120 seconds'
                    lens=page.locator('aerolite-optical-magnifier')
                    lens.get_by_role('slider').press('End')
                    assert lens.get_by_role('status').inner_text()=='5× · X 50 · Y 50'
                    lens.get_by_role('button').press('ArrowRight')
                    assert lens.get_by_role('status').inner_text()=='5× · X 55 · Y 50'
                    lens.get_by_role('button').press('Home')
                    assert lens.get_by_role('status').inner_text()=='5× · X 50 · Y 50'
                    spectrum=page.locator('aerolite-spectral-balance')
                    assert spectrum.get_by_role('status').inner_text()=='#8040FF'
                    for color in ('Red','Green','Blue'): spectrum.get_by_role('slider',name=color).press('Home')
                    assert spectrum.get_by_role('status').inner_text()=='#000000'
                    for color in ('Red','Green','Blue'): spectrum.get_by_role('slider',name=color).press('End')
                    assert spectrum.get_by_role('status').inner_text()=='#FFFFFF'
                if len(catalog)>=24:
                    cal=page.locator('aerolite-caliper-unit-converter')
                    assert cal.get_by_role('status').inner_text()=='25.5 mm · 1.004 in'
                    cal.get_by_role('slider').press('End')
                    assert cal.get_by_role('status').inner_text()=='150.0 mm · 5.906 in'
                    cal.get_by_role('slider').press('Home')
                    assert cal.get_by_role('status').inner_text()=='0.0 mm · 0.000 in'
                    ratio=page.locator('aerolite-aperture-ratio')
                    assert ratio.get_by_role('status').inner_text()=='f/8.00'
                    ratio.get_by_label('Aperture mm').fill('200')
                    assert ratio.get_by_role('status').inner_text()=='f/4.00'
                    ratio.get_by_label('Aperture mm').fill('0')
                    assert ratio.get_by_role('status').inner_text()=='Enter valid positive dimensions'
                    fov=page.locator('aerolite-field-of-view')
                    assert fov.get_by_role('status').inner_text()=='≈ 2.00°'
                    fov.get_by_label('Magnification ×').fill('60')
                    assert fov.get_by_role('status').inner_text()=='≈ 1.00°'
                    fov.get_by_label('Magnification ×').fill('0')
                    assert fov.get_by_role('status').inner_text()=='Enter a valid angle and magnification'
                if len(catalog)>=27:
                    lock=page.locator('aerolite-focus-lock')
                    lock.get_by_role('slider').press('End')
                    lock.get_by_role('button',name='Lock focus').click()
                    assert lock.get_by_role('status').inner_text()=='100 · LOCKED'
                    assert lock.get_by_role('slider').is_disabled()
                    lock.get_by_role('button',name='Unlock focus').click()
                    assert lock.get_by_role('status').inner_text()=='100 · UNLOCKED'
                    lock.get_by_role('slider').press('Home')
                    assert lock.get_by_role('status').inner_text()=='0 · UNLOCKED'
                    bounds=page.locator('aerolite-target-range')
                    bounds.get_by_role('slider',name='Minimum angle').press('End')
                    assert bounds.get_by_role('status').inner_text()=='75°–75° · span 0°'
                    bounds.get_by_role('slider',name='Maximum angle').press('End')
                    assert bounds.get_by_role('status').inner_text()=='75°–90° · span 15°'
                    bounds.get_by_role('slider',name='Minimum angle').press('Home')
                    assert bounds.get_by_role('status').inner_text()=='0°–90° · span 90°'
                    modes=page.locator('aerolite-observation-mode-tabs')
                    modes.get_by_role('tab',name='Survey').press('ArrowRight')
                    assert modes.get_by_role('tab',name='Track').get_attribute('aria-selected')=='true'
                    assert modes.get_by_role('tabpanel').inner_text()=='Track: review the target coordinates.'
                    modes.get_by_role('tab',name='Track').press('End')
                    assert modes.get_by_role('tabpanel').inner_text()=='Capture: prepare an exposure duration.'
                    modes.get_by_role('tab',name='Capture').press('Home')
                    assert modes.get_by_role('tabpanel').inner_text()=='Survey: choose a sample target.'
                if len(catalog)>=30:
                    notice=page.locator('aerolite-notice-beacon')
                    notice.get_by_role('button',name='Dismiss').click()
                    assert notice.locator('output').inner_text()=='0 active notices'
                    assert notice.evaluate('(h)=>h.shadowRoot.activeElement.id')=='restore'
                    notice.get_by_role('button',name='Restore notice').click()
                    assert notice.locator('output').inner_text()=='1 active notice'
                    assert notice.evaluate('(h)=>h.shadowRoot.activeElement.id')=='dismiss'
                    wizard=page.locator('aerolite-observation-wizard')
                    assert wizard.get_by_role('button',name='Next').is_disabled()
                    wizard.get_by_label('Target name').fill('Vega')
                    wizard.get_by_role('button',name='Next').click()
                    wizard.get_by_label('Exposure seconds').fill('0')
                    assert wizard.get_by_role('button',name='Next').is_disabled()
                    wizard.get_by_label('Exposure seconds').fill('20')
                    wizard.get_by_role('button',name='Next').click()
                    assert wizard.locator('#summary').inner_text()=='Vega · 20 seconds'
                    wizard.get_by_role('button',name='Back').click()
                    assert wizard.get_by_label('Exposure seconds').input_value()=='20'
                    wizard.get_by_role('button',name='Next').click()
                    wizard.get_by_role('button',name='Finish').click()
                    assert wizard.get_by_role('status').inner_text()=='Local plan ready; nothing sent'
                    plate=page.locator('aerolite-plate-intake')
                    plate.locator('input[type=file]').set_input_files(root/'assets/sky-field.webp')
                    page.wait_for_function("document.querySelector('aerolite-plate-intake').shadowRoot.querySelector('output').textContent.includes('loaded locally')")
                    assert plate.get_by_role('status').inner_text()=='275 × 275 px · loaded locally'
                    plate.locator('input[type=file]').set_input_files({'name':'invalid.txt','mimeType':'text/plain','buffer':b'invalid'})
                    assert 'prior plate preserved' in plate.get_by_role('status').inner_text()
                    assert plate.locator('.preview').is_visible()
                    plate.get_by_role('button',name='Remove image').click()
                    assert plate.get_by_role('status').inner_text()=='No plate loaded'
                    assert not plate.locator('.preview').is_visible()
                if len(catalog)>=33:
                    pan=page.locator('aerolite-pan-joystick')
                    pan.get_by_role('button').press('ArrowRight')
                    assert pan.get_by_role('status').inner_text()=='X 10 · Y 0'
                    pan.get_by_role('button').press('ArrowUp')
                    assert pan.get_by_role('status').inner_text()=='X 10 · Y -10'
                    pan.get_by_role('button').press('Home')
                    assert pan.get_by_role('status').inner_text()=='X 0 · Y 0'
                    align=page.locator('aerolite-alignment-tolerance')
                    assert align.get_by_role('status').inner_text()=='5.00 · WITHIN LIMIT'
                    align.get_by_label('Limit').fill('4')
                    assert align.get_by_role('status').inner_text()=='5.00 · OUTSIDE LIMIT'
                    align.get_by_label('X offset').fill('0')
                    assert align.get_by_role('status').inner_text()=='4.00 · WITHIN LIMIT'
                    compare=page.locator('aerolite-plate-comparison')
                    compare.get_by_role('slider').press('End')
                    assert compare.get_by_role('status').inner_text()=='100% processed'
                    assert compare.locator('.compare').evaluate('(el)=>el.style.getPropertyValue("--reveal")')=='100%'
                    compare.get_by_role('slider').press('Home')
                    assert compare.get_by_role('status').inner_text()=='0% processed'
                    assert compare.locator('.compare').evaluate('(el)=>el.style.getPropertyValue("--reveal")')=='0%'
                if len(catalog)>=36:
                    tags=page.locator('aerolite-session-tag-editor')
                    tags.get_by_role('textbox').fill('night')
                    tags.get_by_role('textbox').press('Enter')
                    assert tags.get_by_role('status').inner_text()=='2 tags'
                    tags.get_by_role('textbox').fill('NIGHT')
                    tags.get_by_role('button',name='Add').click()
                    assert tags.get_by_role('status').inner_text()=='Tag already exists'
                    tags.get_by_role('button',name='Remove night').click()
                    assert tags.get_by_role('status').inner_text()=='1 tag'
                    cmd=page.locator('aerolite-command-palette')
                    cmd.get_by_role('searchbox').fill('track')
                    cmd.get_by_role('searchbox').press('ArrowDown')
                    cmd.get_by_role('button',name='Track mode').press('Enter')
                    assert cmd.get_by_role('status').inner_text()=='Tracking preview selected'
                    cmd.get_by_role('searchbox').fill('xyz')
                    assert cmd.get_by_role('status').inner_text().startswith('0 commands')
                    accordion=page.locator('aerolite-inspection-accordion')
                    accordion.locator('summary').first.press('Enter')
                    accordion.locator('summary').nth(1).press('Enter')
                    page.wait_for_function("document.querySelector('aerolite-inspection-accordion').shadowRoot.querySelector('output').textContent==='2 compartments open'")
                    accordion.locator('summary').first.press('Enter')
                    page.wait_for_function("document.querySelector('aerolite-inspection-accordion').shadowRoot.querySelector('output').textContent==='1 compartment open'")
                if len(catalog)>=39:
                    sorter=page.locator('aerolite-record-sorter')
                    assert sorter.get_by_role('status').inner_text()=='Altair → Rigel → Vega'
                    sorter.get_by_role('combobox').select_option('seconds')
                    assert sorter.get_by_role('status').inner_text()=='Rigel → Vega → Altair'
                    sorter.get_by_role('button',name='Reverse sort order').click()
                    assert sorter.get_by_role('status').inner_text()=='Altair → Vega → Rigel'
                    pages=page.locator('aerolite-page-counter')
                    assert pages.get_by_role('button',name='Previous page').is_disabled()
                    pages.get_by_role('button',name='Next page').click()
                    assert pages.get_by_role('status').inner_text()=='Page 2 of 3'
                    assert 'Polaris' in pages.locator('.records').inner_text()
                    pages.get_by_role('button',name='3',exact=True).click()
                    assert pages.get_by_role('button',name='Next page').is_disabled()
                    assert 'Deneb' in pages.locator('.records').inner_text()
                    pages.get_by_role('button',name='Previous page').click()
                    assert pages.get_by_role('status').inner_text()=='Page 2 of 3'
                    q=page.locator('aerolite-plate-file-queue')
                    q.locator('input[type=file]').set_input_files([root/'assets/sky-field.webp',root/'assets/dome-frame.webp'])
                    assert q.get_by_role('status').inner_text()=='2 of 3 queued'
                    q.locator('input[type=file]').set_input_files([root/'assets/sky-field.webp'])
                    assert q.get_by_role('status').inner_text()=='2 of 3 queued · 1 ignored'
                    q.locator('input[type=file]').set_input_files([root/'assets/azimuth-dial.webp',root/'assets/azimuth-needle.webp'])
                    assert q.get_by_role('status').inner_text()=='3 of 3 queued · 1 ignored'
                    q.get_by_role('button',name='Remove sky-field.webp').click()
                    assert q.get_by_role('status').inner_text()=='2 of 3 queued'
                if len(catalog)>=42:
                    shortcut=page.locator('aerolite-shortcut-recorder')
                    shortcut.get_by_role('button',name='Record shortcut').click()
                    shortcut.get_by_role('button',name='Press keys…').press('Shift+J')
                    assert shortcut.get_by_role('status').inner_text()=='Shift + J'
                    shortcut.get_by_role('button',name='Record shortcut').click()
                    shortcut.get_by_role('button',name='Press keys…').press('Escape')
                    assert shortcut.get_by_role('status').inner_text()=='Cancelled · Shift + J'
                    shortcut.get_by_role('button',name='Clear').click()
                    assert shortcut.get_by_role('status').inner_text()=='No shortcut'
                    contrast=page.locator('aerolite-contrast-preview')
                    assert contrast.get_by_role('status').inner_text()=='21.00:1 · AA normal text'
                    contrast.get_by_label('Background').fill('#000000')
                    assert contrast.get_by_role('status').inner_text()=='1.00:1 · Below AA normal text'
                    contrast.get_by_label('Background').fill('#ffffff')
                    assert contrast.get_by_role('status').inner_text()=='21.00:1 · AA normal text'
                    zoom=page.locator('aerolite-reading-zoom')
                    zoom.get_by_role('slider').press('End')
                    assert zoom.get_by_role('status').inner_text()=='28 px'
                    zoom.get_by_role('slider').press('Home')
                    assert zoom.get_by_role('status').inner_text()=='12 px'
                if len(catalog)>=45:
                    editor=page.locator('aerolite-inline-label-editor')
                    editor.get_by_role('button',name='Edit label').click()
                    editor.get_by_role('textbox').fill('Vega session')
                    editor.get_by_role('textbox').press('Enter')
                    assert editor.get_by_role('status').inner_text()=='Saved: Vega session'
                    editor.get_by_role('button',name='Edit label').click()
                    editor.get_by_role('textbox').fill('Discard this')
                    editor.get_by_role('textbox').press('Escape')
                    assert editor.get_by_role('status').inner_text()=='Vega session'
                    tally=page.locator('aerolite-character-tally')
                    tally.get_by_role('textbox').fill('A 🌙')
                    assert tally.get_by_role('status').inner_text()=='3 characters · 2 words'
                    tally.get_by_role('textbox').fill('')
                    assert tally.get_by_role('status').inner_text()=='0 characters · 0 words'
                    sample=page.locator('aerolite-sample-identifier-reveal')
                    assert sample.get_by_role('status').inner_text()=='•••-••-••••'
                    sample.get_by_role('button',name='Reveal sample').click()
                    assert sample.get_by_role('status').inner_text()=='OBS-7F-LUNA'
                    sample.get_by_role('button',name='Hide sample').click()
                    assert sample.get_by_role('status').inner_text()=='•••-••-••••'
                if len(catalog)>=48:
                    csv=page.locator('aerolite-csv-sample-intake')
                    csv.locator('input[type=file]').set_input_files({'name':'observations.csv','mimeType':'text/csv','buffer':b'target,seconds\nVega,30\nAltair,45\n'})
                    page.wait_for_function("document.querySelector('aerolite-csv-sample-intake').shadowRoot.querySelector('output').textContent==='2 records · 75.00s total'")
                    csv.locator('input[type=file]').set_input_files({'name':'bad.csv','mimeType':'text/csv','buffer':b'target,seconds\nVega,wrong\n'})
                    page.wait_for_function("document.querySelector('aerolite-csv-sample-intake').shadowRoot.querySelector('output').textContent==='Invalid CSV; existing records preserved'")
                    assert 'Altair' in csv.locator('.records').inner_text()
                    angle=page.locator('aerolite-angle-register')
                    assert angle.get_by_role('status').inner_text()=='−23° 30′ 00″'
                    angle.get_by_role('spinbutton').fill('179.999999')
                    assert angle.get_by_role('status').inner_text()=='180° 00′ 00″'
                    angle.get_by_role('spinbutton').fill('181')
                    assert angle.get_by_role('status').inner_text()=='Enter −180° to 180°'
                    history=page.locator('aerolite-adjustment-history')
                    history.get_by_role('button',name='+5',exact=True).click()
                    assert history.get_by_role('status').inner_text()=='55 · revision 2 of 2'
                    history.get_by_role('button',name='Undo').click()
                    assert history.get_by_role('status').inner_text()=='50 · revision 1 of 2'
                    history.get_by_role('button',name='Redo').click()
                    assert history.get_by_role('status').inner_text()=='55 · revision 2 of 2'
                    history.get_by_role('button',name='Undo').click()
                    history.get_by_role('button',name='−5',exact=True).click()
                    assert history.get_by_role('status').inner_text()=='45 · revision 2 of 2'
                    assert history.get_by_role('button',name='Redo').is_disabled()
                if len(catalog)>=51:
                    cal=page.locator('aerolite-calendar-span')
                    assert cal.get_by_role('status').inner_text()=='1 day'
                    cal.get_by_label('End date').fill('2028-03-01')
                    assert cal.get_by_role('status').inner_text()=='2 days'
                    cal.get_by_label('End date').fill('2028-02-27')
                    assert 'on or after' in cal.get_by_role('status').inner_text()
                    size=page.locator('aerolite-data-size')
                    assert size.get_by_role('status').inner_text()=='1 MiB'
                    size.get_by_label('Output unit').select_option('1024')
                    assert size.get_by_role('status').inner_text()=='1024 KiB'
                    size.get_by_label('Bytes').fill('-1')
                    assert 'nonnegative' in size.get_by_role('status').inner_text()
                    split=page.locator('aerolite-two-panel-split')
                    split.get_by_role('slider').press('End')
                    assert split.get_by_role('status').inner_text()=='80% left · 20% right'
                    assert split.locator('.panes').evaluate("(el)=>el.style.gridTemplateColumns")=='80% 20%'
                    split.get_by_role('slider').press('Home')
                    assert split.get_by_role('status').inner_text()=='20% left · 80% right'
                if len(catalog)>=54:
                    reading=page.locator('aerolite-reading-progress')
                    reading.get_by_role('button',name='Last note').click()
                    assert reading.get_by_role('status').inner_text()=='100% read'
                    reading.get_by_role('button',name='First note').click()
                    assert reading.get_by_role('status').inner_text()=='0% read'
                    theme=page.locator('aerolite-theme-selector')
                    theme.get_by_role('radio',name='Night').check()
                    assert theme.get_by_role('status').inner_text()=='Night preview'
                    assert theme.locator('.preview').evaluate("(el)=>el.classList.contains('night')")
                    theme.get_by_role('radio',name='Day').check()
                    assert theme.get_by_role('status').inner_text()=='Day preview'
                    ratio=page.locator('aerolite-aspect-ratio')
                    ratio.get_by_role('button',name='9:16').click()
                    assert ratio.get_by_role('status').inner_text()=='9:16 · portrait'
                    assert ratio.locator('.ratio').evaluate("(el)=>el.style.aspectRatio")=='9 / 16'
                    ratio.get_by_role('button',name='1:1').click()
                    assert ratio.get_by_role('status').inner_text()=='1:1 · square'
                if len(catalog)>=57:
                    preset=page.locator('aerolite-observation-preset')
                    preset.get_by_role('button',name='Capture').click()
                    assert preset.get_by_role('status').inner_text()=='Capture · 75 / 60 / 8'
                    preset.get_by_label('Gain').fill('7')
                    assert preset.get_by_role('status').inner_text()=='Custom · 75 / 60 / 7'
                    preset.get_by_role('button',name='Survey').click()
                    assert preset.get_by_role('status').inner_text()=='Survey · 25 / 15 / 2'
                    percent=page.locator('aerolite-range-percentage')
                    percent.get_by_label('Current').fill('80')
                    assert percent.get_by_role('status').inner_text()=='100.00% of range'
                    percent.get_by_label('Current').fill('20')
                    assert percent.get_by_role('status').inner_text()=='0.00% of range'
                    percent.get_by_label('Maximum').fill('20')
                    assert 'minimum < maximum' in percent.get_by_role('status').inner_text()
                    keypad=page.locator('aerolite-numeric-keypad')
                    for digit in '001234': keypad.get_by_role('button',name=digit,exact=True).click()
                    assert keypad.get_by_role('status').inner_text()=='001234 · 6/6 digits'
                    assert keypad.get_by_role('button',name='5',exact=True).is_disabled()
                    keypad.get_by_role('button',name='Delete').click()
                    assert keypad.get_by_role('status').inner_text()=='00123 · 5/6 digits'
                    keypad.get_by_role('button',name='Clear').click()
                    assert keypad.get_by_role('status').inner_text()=='No digits'
                if len(catalog)>=60:
                    direction=page.locator('aerolite-text-direction')
                    direction.get_by_role('textbox').fill('مرحبا')
                    assert direction.get_by_role('status').inner_text()=='Auto · RTL'
                    direction.get_by_label('Text direction').select_option('ltr')
                    assert direction.get_by_role('status').inner_text()=='LTR · LTR'
                    assert direction.locator('.sample').evaluate("(el)=>getComputedStyle(el).direction")=='ltr'
                    duration=page.locator('aerolite-motion-duration')
                    duration.get_by_role('slider').press('End')
                    duration.get_by_role('button',name='Move forward').click()
                    assert duration.get_by_role('status').inner_text()=='1500 ms · end'
                    effective=duration.locator('.needle').evaluate("(el)=>getComputedStyle(el).transitionDuration")
                    assert effective==('0s' if motion=='reduce' else '1.5s')
                    duration.get_by_role('button',name='Move back').click()
                    assert duration.get_by_role('status').inner_text()=='1500 ms · start'
                    dock=page.locator('aerolite-dock-transfer')
                    dock.get_by_role('button',name='Load reader').click()
                    assert dock.get_by_role('status').inner_text()=='Plate A in reader'
                    assert dock.get_by_role('button',name='Load reader').is_disabled()
                    dock.get_by_role('button',name='Return to storage').click()
                    assert dock.get_by_role('status').inner_text()=='Plate A in storage'
                if len(catalog)>=61:
                    rec=page.locator('aerolite-record-terminal')
                    rec.get_by_role('button',name='Save record').click()
                    assert rec.get_by_role('status').inner_text()=='No saved record'
                    rec.get_by_label('Target name').fill('Vega')
                    rec.get_by_label('Exposure seconds').fill('45')
                    rec.get_by_label('Condition').select_option('Partial cloud')
                    rec.get_by_role('button',name='Save record').click()
                    assert rec.get_by_role('status').inner_text()=='Vega · 45s · Partial cloud'
                    rec.get_by_label('Target name').fill('Altair')
                    assert rec.get_by_role('status').inner_text()=='Vega · 45s · Partial cloud'
                    rec.get_by_role('button',name='Clear record').click()
                    assert rec.get_by_role('status').inner_text()=='No saved record'
                page.get_by_role('searchbox',name='Search controls').fill('focus travel');assert page.locator('.control-card:visible').count()==1
                page.get_by_role('button',name='Reset filters').click();assert page.locator('.control-card:visible').count()==len(catalog)
                print(f'PASS {w}px/{motion}: {len(catalog)} decoded controls; representative mechanical interactions and reversals, filters, no overflow')
                context.close()
        browser.close()
finally:
    server.shutdown()
