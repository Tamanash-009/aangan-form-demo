from playwright.sync_api import sync_playwright
from pathlib import Path
import os
checks=0
def check(expr):
 global checks
 assert expr
 checks+=1
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),headless=True,args=['--no-sandbox'])
 c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True)
 page=c.new_page();errors=[];non_get=[];external=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:non_get.append(r.url) if r.method!='GET' else None)
 page.on('request',lambda r:external.append(r.url) if not r.url.startswith(('http://localhost:8094','blob:','data:')) else None)
 page.goto('http://localhost:8094');page.wait_for_selector('#boot.done',state='attached')
 check(page.get_by_role('heading',name='Rooms that hold the everyday.').is_visible())
 check(page.locator('.project').count()==4)
 check(page.locator('.project img').evaluate_all('(imgs)=>imgs.every(i=>i.complete&&i.naturalWidth>0)'))
 page.screenshot(path='docs/home.png',full_page=True)
 page.get_by_role('button',name='Work',exact=True).click();check(page.locator('.project').count()==1)
 page.get_by_role('button',name='Open The writer’s alcove').click();check(page.get_by_role('dialog').is_visible())
 check(page.get_by_role('heading',name='The writer’s alcove').last.is_visible())
 page.screenshot(path='docs/project.png',full_page=False)
 page.get_by_role('button',name='Use this room brief idea').click();check(page.locator('[name=room]').input_value()=='Study')
 page.locator('[name=type]').select_option('Apartment')
 page.locator('[name=area]').fill('240')
 page.locator('[name=budget]').select_option('₹1–3 lakh')
 page.locator('[name=notes]').fill('<img src=x onerror="alert(1)"> Quiet reading')
 page.get_by_role('button',name='Generate private brief').click();check(page.get_by_text('Choose at least one room priority.').is_visible())
 page.get_by_label('Storage',exact=True).check();page.get_by_label('Daylight',exact=True).check()
 page.get_by_role('button',name='Generate private brief').click();check(page.get_by_role('heading',name='Your room brief.').is_visible())
 check(page.get_by_text('240 sq ft',exact=True).is_visible())
 check(page.locator('#printable img').count()==0)
 check(page.get_by_text('<img src=x onerror="alert(1)"> Quiet reading',exact=True).is_visible())
 with page.expect_download() as download:page.get_by_role('button',name='Download Markdown').click()
 md=Path(download.value.path()).read_text();check('240 sq ft' in md);check('&lt;img' in md);check('Daylight, Storage' in md)
 page.screenshot(path='docs/brief.png',full_page=False);page.pdf(path='docs/sample-brief.pdf',format='A4')
 check(Path('docs/sample-brief.pdf').read_bytes().startswith(b'%PDF'))
 page.get_by_role('button',name='Close brief').click()
 page.get_by_role('button',name='Clear',exact=True).click();check(page.locator('[name=area]').input_value()=='')
 page.wait_for_function('navigator.serviceWorker.controller!==null')
 c.set_offline(True);page.goto('http://localhost:8094');page.wait_for_selector('#boot.done',state='attached')
 check(page.locator('.project').count()==4)
 check(page.locator('.project img').evaluate_all('(imgs)=>imgs.every(i=>i.complete&&i.naturalWidth>0)'))
 check(page.locator('[name=notes]').input_value()=='')
 c.set_offline(False)
 for width in [320,390,768]:
  page.set_viewport_size({'width':width,'height':844});page.goto('http://localhost:8094/#top');page.wait_for_selector('#boot.done',state='attached')
  check(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
  if width==390:page.screenshot(path='docs/mobile.png',full_page=True)
 check(page.get_by_role('button',name='Menu').is_visible())
 page.get_by_role('button',name='Menu').click();check(page.get_by_role('link',name='Approach').is_visible())
 page.get_by_role('link',name='Approach').click();check(page.locator('#nav').is_hidden())
 check(not non_get);check(not external);check(not errors)
 b.close()
print(f'{checks} browser assertions passed')
