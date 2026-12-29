from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000})
 page.goto('http://localhost:8094');page.wait_for_selector('#boot.done',state='attached');page.screenshot(path='docs/home.png',full_page=True)
 page.get_by_role('button',name='Open The writer’s alcove').click();page.screenshot(path='docs/project.png')
 page.get_by_role('button',name='Use this room brief idea').click()
 for name,value in [('type','Apartment'),('budget','₹1–3 lakh')]:page.locator(f'[name={name}]').select_option(value)
 page.locator('[name=area]').fill('240');page.get_by_label('Storage',exact=True).check();page.get_by_label('Daylight',exact=True).check();page.locator('[name=notes]').fill('A quiet reading and study area with closed storage for books, warm task lighting, and a durable easy-clean desk.')
 page.get_by_role('button',name='Generate private brief').click();page.get_by_role('heading',name='Your room brief.').wait_for();page.screenshot(path='docs/brief.png');page.pdf(path='docs/sample-brief.pdf',format='A4')
 page.get_by_role('button',name='Close brief').click();page.get_by_role('button',name='Clear',exact=True).click();page.set_viewport_size({'width':390,'height':844});page.goto('http://localhost:8094/#top');page.wait_for_selector('#boot.done',state='attached');page.screenshot(path='docs/mobile.png',full_page=True);b.close()
