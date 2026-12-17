from pathlib import Path
P=Path(__file__).parent
src=P/'The_Architecture_of_Feeling_V4_0_RC1_Provenance_Review.html'
out=P/'The_Architecture_of_Feeling_V4_0_RC1_Experience_Assurance.html'
s=src.read_text()
assert s.count("behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'")==1
s=s.replace("behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'","behavior:(document.body.classList.contains('reduce-motion')||matchMedia('(prefers-reduced-motion: reduce)').matches)?'instant':'smooth'")
# Body-level reduced motion must also disable smooth scrolling on root.
css='''<style id="rc0203-style">body:not(.light){--rc-text-accent:#ed7580}body.light{--rc-text-accent:#9c293a;--muted:#656262}.red,#side nav a span{color:var(--rc-text-accent)}body:not(.light) .btn.primary{background:#be3947;border-color:#be3947}html:has(body.reduce-motion){scroll-behavior:auto!important}svg [role="button"]:focus-visible,svg [tabindex]:focus-visible{outline:2px solid var(--ink);outline-offset:3px} .rc-expanded[role="dialog"]:focus-visible{outline:2px solid var(--accent)}</style>'''
s=s.replace('</head>',css+'</head>',1)
patch='''<script id="rc0203-experience">(()=>{
const E=id=>document.getElementById(id); const photo=E('ml-dialog');
photo?.setAttribute('aria-label','Expanded Toronto 2023 concert photograph');
const photoButton=E('ml-expand'); photoButton?.setAttribute('aria-haspopup','dialog');photoButton?.setAttribute('aria-controls','ml-dialog');
for(const id of ['openUniverse','openUniverseNative']){const b=E(id);b?.setAttribute('aria-haspopup','dialog');b?.setAttribute('aria-controls','universeDialog')}
for(const b of document.querySelectorAll('[data-lab]')){b.setAttribute('aria-haspopup','dialog');b.setAttribute('aria-controls','labDialog')}
// Restore the triggering control on native dialog close, including keyboard Escape.
let triggers=new Map();document.addEventListener('click',e=>{let b=e.target.closest('button');if(!b)return;let id=b.id==='ml-expand'?'ml-dialog':b.id==='openUniverse'||b.id==='openUniverseNative'||b.hasAttribute('data-universe-family')?'universeDialog':b.hasAttribute('data-lab')?'labDialog':null;if(id)triggers.set(id,b)},true);
for(const id of ['ml-dialog','labDialog','universeDialog']){E(id)?.addEventListener('close',()=>{let b=triggers.get(id);if(b?.isConnected)b.focus({preventScroll:true});triggers.delete(id)})}
// Expanded analytical panels previously behaved visually like modals but left the rest of the page keyboard reachable.
let active=null,returnTo=null,hidden=[];
function release(){for(const [el,was] of hidden)el.inert=was;hidden=[];if(active){active.removeAttribute('role');active.removeAttribute('aria-modal');active.removeAttribute('aria-label');active.removeAttribute('tabindex');active.classList.remove('rc-expanded')}active=null;let b=returnTo;returnTo=null;if(b?.isConnected)b.focus({preventScroll:true})}
function apply(){let next=document.querySelector('.a2instrument.b2focus');if(next===active)return;if(active)release();if(!next)return;active=next;returnTo=next.querySelector('[data-focus]');next.setAttribute('role','dialog');next.setAttribute('aria-modal','true');next.setAttribute('aria-label',next.querySelector('h3,h4')?.textContent?.trim()||'Expanded analytical exhibit');next.setAttribute('tabindex','-1');next.classList.add('rc-expanded');let n=next;while(n.parentElement&&n!==document.body){for(const sib of n.parentElement.children){if(sib===n||sib.matches('script,style,dialog'))continue;hidden.push([sib,sib.inert]);sib.inert=true}n=n.parentElement}returnTo?.focus({preventScroll:true})}
new MutationObserver(apply).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']});
document.addEventListener('keydown',e=>{if(e.key!=='Tab'||!active||document.querySelector('dialog[open]'))return;let f=[...active.querySelectorAll('button:not([disabled]),a[href],input:not([disabled]),select:not([disabled]),summary,[tabindex="0"]')].filter(x=>x.getClientRects().length&&!x.closest('[inert]'));if(!f.length){e.preventDefault();active.focus();return}let first=f[0],last=f.at(-1),el=document.activeElement;if(!active.contains(el)||(!e.shiftKey&&el===last)||(e.shiftKey&&el===first)){e.preventDefault();(e.shiftKey?last:first).focus()}},true);
// The companion is a separate surface; leave expanded mode before opening it.
document.addEventListener('click',e=>{if(!active||!e.target.closest('[data-open-companion]'))return;active.querySelector('[data-focus]')?.click();release();queueMicrotask(()=>E('songCompanion')?.querySelector('summary')?.focus({preventScroll:true}))},true);
// Let the skip link move keyboard focus to the start of the content, not just scroll it.
const opening=E('opening');opening?.setAttribute('tabindex','-1');document.querySelector('a.skip')?.addEventListener('click',()=>opening?.focus({preventScroll:true}));
for(const [id,label] of [['theme','Toggle light and dark theme'],['motion','Toggle reduced motion']])E(id)?.setAttribute('aria-label',label);
// Clarify directional buttons for assistive technologies.
function labelArrows(){for(const b of document.querySelectorAll('[data-pan]')){const m={'-1,0':'Pan left','1,0':'Pan right','0,-1':'Pan up','0,1':'Pan down',reset:'Reset view'};if(m[b.dataset.pan])b.setAttribute('aria-label',m[b.dataset.pan])}}
labelArrows();new MutationObserver(labelArrows).observe(document.body,{subtree:true,childList:true});
document.title='The Architecture of Feeling · V4.0 RC1 — Experience Assurance';
const flag=document.querySelector('.topbar .caption');if(flag)flag.textContent='● V4.0 / RC1 EXPERIENCE REVIEW';
})();</script>'''
assert s.count('</body>')==1
s=s.replace('</body>',patch+'</body>')
out.write_text(s)
print(out,out.stat().st_size)
