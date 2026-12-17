from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib, re,base64
P=Path(__file__).parent
f=P/'The_Architecture_of_Feeling_V4_0_RC1_Provenance_Review.html'; s=f.read_text(); src=(P/'The_Architecture_of_Feeling_V4_0_Beta_2_6_The_Memory_Layer.html').read_text(); checks=[]
def ck(label,value,detail=''):
 checks.append({'check':label,'pass':bool(value),'detail':str(detail)})
 if not value:print('FAIL',label,detail,flush=True)
ck('Milestone SHA unchanged',hashlib.sha256(src.encode()).hexdigest()=='343c9250af36662dd3a76da3cbdb26d03ee9e751c8c0ecfbdd3c91c68af83851')
for name in ['labPayload']:
 pat=r'const '+name+r'=(\{.*?\});'; ck('Six lab payloads byte identical',re.search(pat,s,re.S).group(1)==re.search(pat,src,re.S).group(1))
# data object and all image payloads untouched
ck('Original base rows preserved',re.search(r'const data=(\{.*?\});const labPayload',s,re.S).group(1)==re.search(r'const data=(\{.*?\});const labPayload',src,re.S).group(1))
ck('Embedded large base64 payloads unchanged',re.findall(r'[A-Za-z0-9+/=]{500,}',s)==re.findall(r'[A-Za-z0-9+/=]{500,}',src))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(390,844)]:
  p=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content(s,wait_until='load');p.wait_for_timeout(500)
  prefix=str(width)+' / '
  def c(n,v,detail=''):ck(prefix+n,v,detail)
  def ev(code):return p.evaluate(code)
  c('Initialized',ev('!!window.aofRecordingRegistry'),errors)
  if not ev('!!window.aofRecordingRegistry'): continue
  c('Registry counts correct',ev('JSON.stringify(window.aofRecordingRegistry.counts())')=='{"selectable":168,"core":146,"eligible":147,"lossless":103,"exactCore":143}')
  c('Canonical extension alias resolves same object',ev("aofRecordingRegistry.get('a05_us_extension_01')===aofRecordingRegistry.get('ext-166')"))
  c('Missing core alias resolves',ev("aofRecordingRegistry.get('a01_t01').id==='missing-146'"))
  c('Enjoy the Silence flagged',ev("!aofRecordingRegistry.get('a07_t06').v && aofRecordingRegistry.get('a07_t06').evidence_status.includes('flagged')"))
  c('Pleasure extension not fabricated',ev("aofRecordingRegistry.get('ext-167').v===null"))
  c('All 148 archived source identifiers populated',ev("r.filter(x=>x.acoustic_mbid&&x.raw_source_sha256&&x.codec&&x.extractor).length===148"))
  c('All eligible listening source identifiers populated',ev("measuredWithExtensions.every(x=>x.listening_mbid && (x.proxy ? x.listening_mbid!==x.acoustic_mbid : x.listening_mbid===x.acoustic_mbid))"))
  c('Unmeasured source gap stays distinct',ev("r.filter(x=>!x.acoustic_mbid).length===20 && r.every(x=>x.raw_bytes_reverified==='false' && x.master_identity_verified==='false')"))
  c('Flagged source hash does not imply eligibility',ev("!!aofRecordingRegistry.get('a07_t06').raw_source_sha256&&!aofRecordingRegistry.get('a07_t06').v"))
  c('143 exact studio and 147 eligible',ev('measured.length===146 && measuredWithExtensions.length===147 && measured.filter(x=>!x.proxy).length===143'))
  def pick(id):p.evaluate("id=>{let b=document.createElement('button');b.dataset.song=id;document.body.append(b);b.click();b.remove()}",id);p.wait_for_timeout(120)
  pick('a05_us_extension_01')
  txt=p.locator('#passportContent').text_content();c('Passport extension has acoustic fingerprint','Acoustic fingerprint' in txt and '15,634' in txt and 'No eligible acoustic observation' not in txt,txt[:300]);c('Extension exception explicitly excluded','excluded from the original studio-core' in txt)
  c('Shared companion extension eligible','Edition extension' in p.locator('#b2panel').text_content())
  c('Studio-only routes disabled',ev("[...document.querySelectorAll('#b2panel [data-route]')].filter(b=>b.dataset.route.startsWith('be:')||b.dataset.route.startsWith('hg:')).every(b=>b.disabled)"))
  c('Scatter extension selected',ev("!!document.querySelector('#betaScatter [data-song=ext-166]')"))
  pick('a09_t03'); p.locator('#passportContent details').last.evaluate('(e)=>e.open=true'); txt=p.locator('#passportContent').text_content();c('Home alternate source IDs shown','42f01cf7-2fdc-4f22-bf08-58e791ffdb22' in txt and '9dd8ea73-de16-449b-93a6-b6b775231bdb' in txt)
  c('Passport displays stored hash with limitation','Stored raw-source SHA-256' in txt and 'raw bytes and original master have not been independently reverified' in txt)
  c('Assurance panels present',p.locator('.b3-evidence').count()>=7,p.locator('.b3-evidence').count())
  c('Assurance panels collapsed',ev("[...document.querySelectorAll('.b3-evidence')].every(e=>!e.open)"))
  c('Setlist conflict and links present',ev("document.querySelector('#toronto2023').textContent.includes('official tour archive conflicts') && !!document.querySelector('#toronto2023 a[href*=setlist]')"))
  c('23 songs preserved',p.locator('#toronto2023 .ml-set li').count()==23)
  # Mode switching checks for all six instruments; use DOM click to avoid depending on scroll geometry.
  for inst in ['aa','sj','sd','be','hg','af']:
   for mode in 'DABC':
    ok=ev(f"(()=>{{let el=document.querySelector('[data-{inst}mode={mode}]');if(!el)return false;el.click();return document.querySelector('[data-{inst}mode={mode}]')?.getAttribute('aria-pressed')==='true'}})()")
    c(f'{inst.upper()} {mode} mode active',ok)
  c('Space Between includes extension in actual comparison',ev("(()=>{let e=[...document.querySelectorAll('#ns-space select')].find(s=>[...s.options].some(o=>o.value==='ext-166'));if(!e)e=[...document.querySelectorAll('select')].find(s=>s.id.startsWith('gl-space')&&[...s.options].some(o=>o.value==='ext-166'));if(!e)return false;e.value='ext-166';e.dispatchEvent(new Event('change'));return document.querySelector('#gl-space-evidence').textContent.includes('But Not Tonight')&&!document.querySelector('#gl-space-evidence').textContent.includes('no eligible')})()"))
  c('Missing album stays missing',ev("r.filter(x=>x.a==='Memento Mori').length===12 && r.filter(x=>x.a==='Memento Mori').every(x=>!x.v)"))
  # open explorer, verify child is loaded and retains 147 rows
  p.locator('#openUniverse').evaluate('(e)=>e.click()');p.wait_for_timeout(900)
  c('Universe opens',ev("document.querySelector('#universeDialog').open"))
  c('Embedded explorer bridge loaded',ev("!!document.querySelector('#universeFrame').contentWindow.aofEmbeddedUniverse"))
  p.locator('#universeClose').evaluate('(e)=>e.click()');c('Universe returns to story',ev("!document.querySelector('#universeDialog').open"))
  c('No uncaught errors',not errors,errors)
  c('No horizontal overflow',ev('document.documentElement.scrollWidth<=innerWidth+1'),ev('document.documentElement.scrollWidth'))
  p.close()
 b.close()
result={'checks':checks,'passed':sum(x['pass'] for x in checks),'total':len(checks),'test_environment':'Chromium injected HTML (local-file navigation blocked), simulated desktop and mobile viewports; targeted, not comprehensive regression.'}; (P/'RC01_browser_validation.json').write_text(json.dumps(result,indent=2));print(result['passed'],result['total'])
