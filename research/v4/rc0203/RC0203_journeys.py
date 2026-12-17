from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
P=Path(__file__).parent; f=P/'The_Architecture_of_Feeling_V4_0_RC1_Experience_Assurance.html'; s=f.read_text(); checks=[]
def ck(w,n,v,d=''):checks.append({'width':w,'check':n,'passed':bool(v),'detail':str(d)});print(w,n,bool(v),d,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w,h in [(1440,900),(768,1024),(390,844),(320,720)]:
  p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p.set_default_timeout(2000);p.set_content(s);p.wait_for_timeout(150)
  if w in (1440,390):p.screenshot(path=str(P/f'RC1_opening_{w}.png'))
  for i in range(4):
   x=p.locator(f'.memory-step[data-moment="{i}"]'); x.evaluate('(e,f)=>{let r=e.getBoundingClientRect();window.scrollBy({top:(r.top+r.bottom)/2-innerHeight*f,behavior:"instant"})}',.77 if w<=900 else .55);p.wait_for_timeout(110);ck(w,f'Prologue scene {i+1}',p.locator('#memoryStage').get_attribute('data-moment')==str(i))
  p.locator('#passport').evaluate("e=>{let d=e.closest('details');if(d)d.open=true;e.scrollIntoView({behavior:'instant'})}");p.locator('#songSearch').fill('But Not Tonight');p.wait_for_timeout(60);result=p.locator('#songResults [data-song="ext-166"]');ck(w,'Passport search finds edition extension',result.count()==1);result.click();p.wait_for_timeout(180);ck(w,'Shared selection updates Passport', 'But Not Tonight' in p.locator('#passportContent').inner_text());ck(w,'Companion shows same selection','But Not Tonight' in p.locator('#b2selected').text_content(),p.locator('#b2selected').text_content())
  p.locator('#songSearch').fill('Wagging Tongue');p.wait_for_timeout(50);result=p.locator('#songResults button').first;result.click();ck(w,'Missing-data song can be selected', 'Wagging Tongue' in p.locator('#passportContent').inner_text() and 'No eligible acoustic observation' in p.locator('#passportContent').inner_text());ck(w,'Page fits viewport',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
  p.close()
 b.close()
(P/'RC0203_journey_results.json').write_text(json.dumps({'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks)},indent=2))
