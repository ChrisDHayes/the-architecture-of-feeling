"""RA-01 local reconciliation. Python 3 stdlib. Run in artifact directory.
Optional --source path to the GitHub V3.2 docs/index.html at recorded blob SHA to enrich the register with complete row-level provenance.
Does not edit the creative milestone. FNV fingerprints are reconciliation checks, not cryptographic proofs.
"""
import argparse,base64,csv,hashlib,json,math,re,zipfile
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
B='The_Architecture_of_Feeling_V4_0_Beta_2_6_The_Memory_Layer.html'
Z='Architecture_of_Feeling_Beta_2_6_Private_Milestone.zip'
SHA='343c9250af36662dd3a76da3cbdb26d03ee9e751c8c0ecfbdd3c91c68af83851'
GITHUB='https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/ad7de1b0d8fce24a89097382fe985281d1ba9b97/docs/index.html'
EXPECTED={'metadata':'01e45c99','reach':'51ff9ebe','normalized':'d5f3fda3'}
ALBUM_HASH={'Speak & Spell':'d6e9f1f7','A Broken Frame':'43bd7c9f','Construction Time Again':'13858673','Some Great Reward':'db9f152b','Black Celebration':'0bd1172b','Music for the Masses':'a82fbb14','Violator':'a58557f4','Songs of Faith and Devotion':'370ef784','Ultra':'b629d00b','Exciter':'20acee79','Playing the Angel':'6dd25c8f','Sounds of the Universe':'cb835aa6','Delta Machine':'84d8cd34','Spirit':'c5c85e32','Memento Mori':'811c9dc5'}
MISSING_IDS=['a01_t01','a01_t11','a02_t07','a07_t06','a08_t01','a10_t07','a12_t03','a12_t11','a15_t01','a15_t02','a15_t03','a15_t04','a15_t05','a15_t06','a15_t07','a15_t08','a15_t09','a15_t10','a15_t12','a15_t11']
# Explicit alias map: local order differs from studio track order for last two.
MISSING_FLAGS=['retrieved source incompatible with album identity']*3+['album/title identity flagged']+['candidate not selected; missing high/low-level reference']+['retrieved source incompatible with album identity']*2+['no exact album candidate found; not proof of absence']+['post-2022 submission window']*12
PROXY={ 'a07_t03':('bbbc7e9e-0bd8-4a12-a7a5-9a1c9bb6f52d','695d0c34-e5da-4f0a-b27c-67ae9ae0e8f4'), 'a09_t03':('42f01cf7-2fdc-4f22-bf08-58e791ffdb22','9dd8ea73-de16-449b-93a6-b6b775231bdb'), 'a09_t10':('2f42e6c7-beb9-4983-9dc9-25180e8e3e36','d5fe2bd9-365d-46c2-b949-91bb51d30286') }
EXT_M='d53c5384-7f7b-4e36-8cff-1b332cf73b51'
def grab(s,name): return json.JSONDecoder().raw_decode(s[re.search(r'\b'+re.escape(name)+r'\s*=\s*',s).end():])[0]
def fnv(lines):
 h=2166136261
 for c in '\n'.join(sorted(lines)): h=((h^ord(c))*16777619)&0xffffffff
 return f'{h:08x}'
def normline(x): return '|'.join([x['id']]+[f'{v:.4f}' for v in x['v'][3:]])
def sha(b): return hashlib.sha256(b).hexdigest()
def write_csv(path,rows):
 with path.open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path);args=ap.parse_args()
 b=(P/B).read_bytes();s=b.decode();data=grab(s,'const data');r=data['rows'];core=[x for x in r if x['v'] is not None]; extvec=json.loads(re.sub(r'(?<![0-9])\.(?=[0-9])','0.',re.search(r'const extension=\{.*?v:(\[.*?\])\}',s).group(1)));ext={**next(x for x in r if x['id']=='ext-166'),'v':extvec,'loss':True,'proxy':False,'u':15634,'l':105899}
 checks={};checks['milestone_sha256']=sha(b)==SHA
 with zipfile.ZipFile(P/Z) as z:
  man=json.loads(z.read('Beta_2_6_Milestone_manifest.json'));checks['archive_files']=all(sha(z.read(f['name']))==f['sha256'] and len(z.read(f['name']))==f['bytes'] for f in man['files']);checks['archive_html_equals_local']=z.read(B)==b
 hashes={'metadata':fnv(['|'.join(map(str,[x['id'],x['t'],x['a'],x['y']])) for x in core]),'reach':fnv(['|'.join(map(str,[x['id'],int(x['loss']),int(x['proxy']),x['u'],x['l']])) for x in core]),'normalized':fnv([normline(x) for x in core])}
 checks.update({'github_'+k+'_fingerprint':hashes[k]==v for k,v in EXPECTED.items()})
 album_hash={a:fnv([normline(x) for x in core if x['a']==a]) for a in ALBUM_HASH};checks['github_all_album_vector_fingerprints']=album_hash==ALBUM_HASH
 checks['extension_vector_matches_rounded_source']='|'.join(f'{z:.4f}' for z in extvec[3:])=='0.6105|0.3411|-0.6380|0.7132|-0.7500|-0.6586|-0.4368|-0.7014|0.1657|-0.5669'
 checks['local_unique_ids']=len(set(x['id'] for x in r))==168
 checks['vector_finite_and_counts_valid']=all(len(x['v'])==13 and all(math.isfinite(t) for t in x['v']) and 0<x['u']<=x['l'] for x in core)
 for i in (2,3,5):
  a=json.loads((P/f'LAB-0{i}_evidence.json').read_text());rr={x['id']:x for x in a['rows']};checks[f'LAB0{i}_rows_match']=len(rr)==len(core) and all(x['id'] in rr and (x['v'][3:]==rr[x['id']]['z'] if i==2 else all(x[k]==rr[x['id']][k] for k in ['v','loss','proxy','u','l'])) for x in core)
 checks['LAB04_embedded_equals_file']=grab(s,'const J')==json.loads((P/'LAB-04_evidence.json').read_text())
 lab=grab(s,'const labPayload');checks['six_embedded_labs_byte_identical']=all(base64.b64decode(v)==next(P.glob(f'LAB-0{k}_*.html')).read_bytes() for k,v in lab.items()) and len(lab)==6
 q=base64.b64decode(re.search(r'frame.srcdoc=new TextDecoder\(\).decode\(Uint8Array.from\(atob\("([A-Za-z0-9+/=]+)"\)',s)[1]).decode();checks['explorer_base_equals_main']=grab(q,'const data')==data;checks['explorer_extension_equals_main']=json.loads(re.sub(r'(?<![0-9])\.(?=[0-9])','0.',re.search(r'const extension=\{.*?v:(\[.*?\])\}',q).group(1)))==extvec
 families=grab(q,'const curatedFamilies');members={i:v['name'] for k,v in families.items() for i in k.split('|')};checks['named_family_partition_complete']=len(members)==147 and set(members)=={x['id'] for x in core+[ext]} and sum(len(k.split('|')) for k in families)==147
 # Membership coverage only: independent clustering reproduction is RA-02.
 source_map={};source_reach={};source_proxy={}
 if args.source:
  raw=args.source.read_bytes();gitsha=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest();assert gitsha=='ff897e122c946d094ec44620f91394b66b160265',f'Unexpected Git blob {gitsha}'
  t=raw.decode();src=grab(t,'window.AOF_V3_EVIDENCE');source_map={x['track_id']:x for x in src['records']};source_reach={x[0]:x for x in grab(t,'const REACH32')['rows']};source_proxy={x['track_id']:x for x in grab(t,'const ALBUM_PROXY32')['proxy_rows']}
 rows=[]
 for x in r:
  ident=x['id']; y=ext if ident=='ext-166' else x; scope='studio_core' if not ident.startswith('ext-') else 'edition_extension'; canonical=ident;flag='';status='eligible_lossless' if y.get('loss') else 'eligible_lossy' if y.get('v') else 'missing';
  if ident.startswith('missing-'):
   j=int(ident.split('-')[1])-146;canonical=MISSING_IDS[j];flag=MISSING_FLAGS[j];status='outside_archive' if j>=8 else 'identity_flagged' if j==3 else 'unresolved_historical'
  elif ident=='ext-166': canonical='a05_us_extension_01';flag='Runtime extension; base data placeholder; reconcile all views'
  elif ident=='ext-167':canonical='';flag='Not in V3.2 source population; needs edition and MBID reconciliation';status='extension_unreconciled'
  ab,lb=PROXY.get(canonical,('',''));ab=EXT_M if ident=='ext-166' else ab;lb=EXT_M if ident=='ext-166' else lb
  a=source_map.get(canonical,{}); ab=a.get('selected_mbid') or ab;lb=source_proxy.get(canonical,{}).get('listening_recording_mbid') or (source_reach[canonical][1] if canonical in source_reach and source_reach[canonical][2] is not None else lb)
  rows.append({'local_id':ident,'source_track_id':canonical,'title':x['t'],'album':x['a'],'year':x['y'],'scope':scope,'evidence_status':status,'acoustic_mbid':ab,'listening_mbid':lb,'codec':a.get('codec',''),'extractor':a.get('extractor',''),'raw_source_sha256':a.get('raw_source_sha256',''),'source_flags':'; '.join(a.get('flags',[])) or flag,'listening_join':'alternate_id_proxy' if y.get('proxy') else 'exact_id' if y.get('v') else 'not_in_analysis','unique_listeners':y.get('u',''),'total_listens':y.get('l',''),'listens_per_listener':round(y['l']/y['u'],8) if y.get('u') else '', 'author_favourite':x['fav'],'named_family_balanced':members.get(ident,''),'source_reference':GITHUB if canonical else '', 'provenance_detail':'local row + remote aggregate reconciliation; optional source export enriches fields' if not args.source else 'source snapshot joined by canonical ID','notes':flag,**{f'z_{i+1}':v for i,v in enumerate(y['v'][3:] if y.get('v') else ['']*10)}})
 rows.sort(key=lambda x:(x['year'],x['source_track_id'] or 'zz',x['local_id']));write_csv(P/'RA01_recording_register.csv',rows)
 coverage=[]
 for album in ALBUM_HASH:
  xs=[x for x in rows if x['album']==album];n=len(xs);l=sum(x['evidence_status']=='eligible_lossless' for x in xs);lossy=sum(x['evidence_status']=='eligible_lossy' for x in xs);coverage.append({'album':album,'year':xs[0]['year'],'studio_tracks':n,'eligible_lossless':l,'eligible_lossy':lossy,'missing_or_flagged':n-l-lossy,'eligible_pct':round(100*(l+lossy)/n,2)})
 write_csv(P/'RA01_album_coverage.csv',coverage)
 result={'baseline_sha256':sha(b),'source_blob_sha':'ff897e122c946d094ec44620f91394b66b160265','source_url':GITHUB,'source_mode':'full source locally verified' if args.source else 'connector-read source; aggregate fingerprints computed remotely; local full source unavailable','checks':checks,'local_hashes':hashes,'source_hashes':EXPECTED,'local_album_hashes':album_hash,'source_album_hashes':ALBUM_HASH,'coverage':dict(Counter(x['evidence_status'] for x in rows)),'family_counts':dict(Counter(members.values())),'studio_core':len(core),'selected_population':len(rows),'exact_listening_eligible_including_extension':sum(x['listening_join']=='exact_id' for x in rows),'proxy_count':sum(x['listening_join']=='alternate_id_proxy' for x in rows),'source_archive_remote_summary':{'records':167,'observations':148,'lossless':103,'lossy':44,'flagged':1,'missing':7,'outside_window':12,'approved_masters':0,'raw_hash_fields_present':148,'feature_parity_flags_true':148,'duplicate_selected_mbid':0,'exact_id_join_mismatch':0,'invalid_counts':0},'note':'Structural checks only; no original raw feature files or live listening snapshot re-acquired; RA-02 independent findings reproduction pending.'}
 (P/'RA01_reconciliation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
