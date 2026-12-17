from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re,hashlib,time
P=Path(__file__).parent; f=P/'The_Architecture_of_Feeling_V4_0_RC1_Experience_Assurance.html'; s=f.read_text(); old=(P/'The_Architecture_of_Feeling_V4_0_RC1_Provenance_Review.html').read_text(); checks=[]; perf=[]
def ck(n,v,d=''):
 checks.append(dict(check=n,passed=bool(v),detail=str(d)))
 if not v: print('FAIL',n,d,flush=True)
ck('All embedded large payloads preserved',re.findall(r'[A-Za-z0-9+/=]{500,}',s)==re.findall(r'[A-Za-z0-9+/=]{500,}',old))
ck('Frozen acoustic and laboratory data preserved',re.search(r'const data=(\{.*?\});const labPayload',s,re.S)[1]==re.search(r'const data=(\{.*?\});const labPayload',old,re.S)[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w,h in [(1440,900),(768,1024),(390,844)]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,reduced_motion='reduce');p.set_default_timeout(1700); errors=[];p.on('pageerror',lambda e:errors.append(str(e))); t=time.monotonic();p.set_content(s,wait_until='load');p.wait_for_timeout(120);perf.append({'width':w,'height':h,'load_plus_120ms_ms':round((time.monotonic()-t)*1000),'dom_nodes':p.locator('*').count()});
  def c(n,v,d=''):ck(f'{w} / {n}',v,d)
  def ev(js):return p.evaluate(js)
  def test(n,fn):
   try:c(n,fn())
   except Exception as ex:c(n,False,str(ex)[:150])
  def dc(sel):p.locator(sel).first.evaluate('(e)=>e.click()')
  def scroll(sel,frac):p.locator(sel).first.evaluate('(e,f)=>{let q=e.getBoundingClientRect();window.scrollBy({top:(q.top+q.bottom)/2-innerHeight*f,behavior:"instant"})}',frac);p.wait_for_timeout(80)
  c('Registry counts',ev('JSON.stringify(aofRecordingRegistry.counts())')=='{"selectable":168,"core":146,"eligible":147,"lossless":103,"exactCore":143}')
  c('Navigation targets',ev("[...document.querySelectorAll('nav a[href^=\"#\"]')].every(a=>document.getElementById(a.hash.slice(1)))"));c('Unique element IDs',ev("(()=>{let a=[...document.querySelectorAll('[id]')].map(x=>x.id);return new Set(a).size===a.length})()"))
  c('Named form controls',ev("[...document.querySelectorAll('input,select,textarea,iframe')].every(e=>e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.labels?.length||e.title)"));c('Named dialogs',ev("[...document.querySelectorAll('dialog')].every(e=>e.getAttribute('aria-label')||e.getAttribute('aria-labelledby'))"))
  p.keyboard.press('Tab');c('First keyboard target skip link',ev("document.activeElement.matches('a.skip')"));p.keyboard.press('Enter');c('Skip link focus',ev("document.activeElement.id==='opening'"))
  c('Dark text accent contrast on raised surface',ev("(()=>{const l=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);let c=getComputedStyle(document.body);return (l(c.getPropertyValue('--rc-text-accent').trim())+.05)/(l(c.getPropertyValue('--raised').trim())+.05)>=4.5})()"));dc('#theme');c('Light mode',ev("document.body.classList.contains('light')"));c('Light mode fit',ev('document.documentElement.scrollWidth<=innerWidth+1'));dc('#theme');dc('#motion');c('Reduced motion root',ev("document.body.classList.contains('reduce-motion')&&getComputedStyle(document.documentElement).scrollBehavior==='auto'"))
  if w<900:
   dc('#mobileMenu');c('Mobile menu opens',ev("document.body.classList.contains('menu-open')"));p.keyboard.press('Escape');c('Mobile menu closes',not ev("document.body.classList.contains('menu-open')"))
  for key in ['ns-flow','ns-plate','ns-tree','ns-space','ln-discovery']:
   for i in range(4):
    sel=f'#{key} [data-ln-step="{i}"]' if key=='ln-discovery' else f'#{key} [data-ns-step="{i}"]';test(f'{key} scroll {i+1}',lambda sel=sel:(scroll(sel,.77 if w<=900 else .5),p.locator(sel).evaluate("e=>e.classList.contains('active')"))[1])
  for i in range(6):
   sel=f'[data-ml-step="{i}"]';test(f'Memory scroll {i+1}',lambda sel=sel:(scroll(sel,.78 if w<=760 else .55),p.locator(sel).evaluate("e=>e.classList.contains('active')"))[1])
  dc('#ml-expand');c('Photo expands',ev("document.querySelector('#ml-dialog').open"));p.keyboard.press('Escape');p.wait_for_timeout(100);c('Photo close restores focus',ev("!document.querySelector('#ml-dialog').open&&document.activeElement.id==='ml-expand'"))
  for i in range(8):
   sel=f'[data-ln-home="{i}"]';test(f'Home scroll {i+1}',lambda sel=sel:(scroll(sel,.77 if w<=900 else .5),p.locator(sel).evaluate("e=>e.classList.contains('active')"))[1])
  c('Home convergence',ev("document.querySelector('#homeStage').dataset.focus==='all'"))
  for inst in ['aa','sj','sd','be','hg','af']:
   for mode in 'DABC':
    sel=f'[data-{inst}mode={mode}]';test(f'{inst.upper()} mode {mode}',lambda sel=sel:(dc(sel),p.locator(sel).first.get_attribute('aria-pressed')=='true')[1])
  def change(id,val):p.locator('#'+id).evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",val)
  change('a2scope','lossless');c('Shared lossless scope',ev("['a2scope','a3scope','a4scope'].every(id=>document.getElementById(id).value==='lossless')"));change('a2scope','all')
  dc('[data-gl-layer]');c('Subtraction toggles layer',p.locator('[data-gl-layer]').first.get_attribute('aria-pressed')=='false');dc('#gl-reset');change('gl-space-a','ext-166');c('Space measured extension','But Not Tonight' in p.locator('#gl-space-evidence').text_content())
  p.locator('#aaInstrument').evaluate("e=>{let d=e.closest('details');if(d)d.open=true}");dc('[data-focus=aa]');p.wait_for_timeout(80);c('Expanded modal semantics and background inert',ev("document.querySelector('#aaInstrument').getAttribute('aria-modal')==='true'&&document.querySelector('#side').inert"));p.keyboard.press('Tab');c('Keyboard stays in expanded view',ev("document.querySelector('#aaInstrument').contains(document.activeElement)"));p.keyboard.press('Escape');p.wait_for_timeout(90);c('Expanded view closes and restores background',ev("!document.querySelector('#aaInstrument').classList.contains('b2focus')&&!document.querySelector('#side').inert"))
  dc('[data-focus=aa]');p.wait_for_timeout(80);dc('#aaInstrument [data-open-companion]');p.wait_for_timeout(80);c('Companion opens from expanded view',ev("!document.querySelector('#aaInstrument').classList.contains('b2focus')&&document.querySelector('#songCompanion').open&&!document.querySelector('#songCompanion').inert"));p.keyboard.press('Escape')
  dc('[data-universe-family="a09_t03"]');p.wait_for_timeout(450);c('Named family opens explorer',ev("document.querySelector('#universeDialog').open&&!!document.querySelector('#universeFrame').contentWindow.aofEmbeddedUniverse"));fr=p.frame_locator('#universeFrame')
  test('Universe search',lambda:(fr.locator('#search').fill('Home'),p.wait_for_timeout(80),'Home' in fr.locator('body').inner_text())[2]);
  for id in ['focusBtn','nearBtn','allBtn','plus','rotate','reset','labels','balance']:
   test('Universe '+id,lambda id=id:(fr.locator('#'+id).evaluate("e=>{for(let n=e.parentElement;n;n=n.parentElement)if(n.tagName==='DETAILS')n.open=true}"),fr.locator('#'+id).click(),True)[2])
  for id in ['colour','reach','scope']:
   test('Universe '+id,lambda id=id:(fr.locator('#'+id).select_option(index=1),fr.locator('#'+id).evaluate('e=>e.selectedIndex===1'))[1])
  dc('#universeClose');p.wait_for_timeout(90);c('Universe closes',not ev("document.querySelector('#universeDialog').open"))
  dc('#afPreset');c('29 favourites',ev("window.aofCollection && r.filter(x=>aofCollection.has(x.id)).length===29"))
  for mode in ['afSVG','afPNG','afText']:
   try:
    with p.expect_download(timeout=1700) as d:dc('#'+mode)
    raw=Path(d.value.path()).read_bytes();c(mode+' actual download',len(raw)>30 and (raw.startswith(b'\x89PNG') if mode=='afPNG' else b'<svg' in raw[:1000] if mode=='afSVG' else b'Home' in raw),f'{len(raw)} bytes')
   except Exception as ex:c(mode+' actual download',False,str(ex)[:150])
  test('Portrait share payload',lambda:(dc('#afShare'),ev("JSON.parse(decodeURIComponent(document.querySelector('#afShareField').value.split('#portrait=')[1])).ids.length===29"))[1])
  for i in range(1,7):
   try:dc(f'[data-lab="{i}"]');p.wait_for_timeout(110);c(f'Lab {i} loads',ev("document.querySelector('#labDialog').open&&document.querySelector('#labFrame').contentDocument?.body?.textContent.length>100"));dc('#labClose');c(f'Lab {i} closes',not ev("document.querySelector('#labDialog').open"))
   except Exception as ex:c(f'Lab {i}',False,str(ex)[:140])
  c('No uncaught JS errors',not errors,errors);c('No horizontal overflow',ev('document.documentElement.scrollWidth<=innerWidth+1'));p.close();print('done',w,flush=True)
 b.close()
result={'candidate':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'performance_injected':perf,'environment':'Chromium injected HTML; viewport simulations, real scrolling/keyboard, DOM activation, download events. No hosted network or physical devices.'};(P/'RC0203_validation.json').write_text(json.dumps(result,indent=2));print(result['passed'],result['total'],flush=True)
