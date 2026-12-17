"""Build RC1 provenance candidate from frozen Beta 3 and source-transcribed audit batches.
No network or GitHub writes. The FNV fingerprints compare transferred metadata, not raw audio.
"""
import csv, hashlib, json, re, uuid
from collections import Counter
from pathlib import Path
P=Path(__file__).resolve().parent
# Run from extracted package alongside the frozen Beta 3 HTML and registry,
# or the original workspace with provenance batches in RC1_work.
BASE=P if (P/'Beta_3_recording_registry.csv').exists() else P.parent
B=BASE/'The_Architecture_of_Feeling_V4_0_Beta_3_The_Assured_Experience.html'
OUT=BASE/'The_Architecture_of_Feeling_V4_0_RC1_Provenance_Review.html'
REG=BASE/'Beta_3_recording_registry.csv'
EXPECTED='7420a48e8f26ee79f9fc10ba5fcab2589d605080bf3e24076ebc61bad4ef4f57'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def fnv(t):
 h=2166136261
 for c in t:h=((h^ord(c))*16777619)&0xffffffff
 return f'{h:08x}'
assert sha(B)==EXPECTED,sha(B)
records={}; checks={}
for i,(n,h) in enumerate([(50,'b1d9f5f9'),(50,'63a467e7'),(48,'a5fb89c8')],1):
 t=(P/f'provenance_{i}.txt').read_text().rstrip('\n');assert len(t.splitlines())==n and fnv(t)==h
 checks[f'batch_{i}_fingerprint']=True
 for line in t.splitlines():
  k,m,d,c,b=line.split();assert k not in records and re.fullmatch('[0-9a-f]{64}',d)
  records[k]={'acoustic_mbid':str(uuid.UUID(hex=m)),'raw_source_sha256':d,'codec':{'f':'flac','m':'mp3','l':'alac','a':'aac'}[c[0]],'extractor':'2.1-beta'+c[1],'source_bit_rate':int(b)}
assert len(records)==148 and len({r['acoustic_mbid'] for r in records.values()})==148 and len({r['raw_source_sha256'] for r in records.values()})==148
assert Counter(r['codec'] for r in records.values())=={'flac':93,'mp3':43,'alac':11,'aac':1}
assert Counter(r['extractor'] for r in records.values())=={'2.1-beta1':116,'2.1-beta2':32}
rows=list(csv.DictReader(REG.open(encoding='utf-8-sig')));assert len(rows)==168
eligible=[r for r in rows if r['evidence_status'].startswith('eligible_')];assert len(eligible)==147
assert set(records)=={r['canonical_id'] for r in rows if r['evidence_status'].startswith('eligible_') or r['evidence_status']=='identity_flagged'}
cols=list(rows[0])+['source_bit_rate','archive_metadata_status','raw_bytes_reverified','master_identity_verified']
# Exact source flags inspected at the pinned blob, preserving blank flags independently of codec.
flag_groups={
 'retrieved_source_but_album_identity_incompatible':'a01_t01 a01_t11 a02_t07 a10_t07 a12_t03',
 'lossy_source':'a07_t01 a08_t08 a09_t03 a11_t01 a11_t02',
 'album_mismatch_or_missing_tag; title_mismatch_or_missing_tag':'a07_t06',
 'candidate_not_selected; highlevel_missing_reference; lowlevel_missing_reference':'a08_t01',
 'lossy_source; low_bitrate_source':'a09_t01 a09_t04',
 'lossy_low_bitrate':'a09_t02 a09_t05 a09_t06 a09_t07 a09_t09 a09_t11 a09_t12 a10_t01 a10_t02 a10_t03 a10_t04 a10_t05 a10_t06 a10_t08 a10_t09 a10_t10 a10_t11 a10_t12 a10_t13',
 'no_exact_album_candidate_in_search_not_proof_of_absence':'a12_t11',
 'post_2022_submission_window':' '.join(f'a15_t{i:02d}' for i in range(1,13))}
source_flags={i:f for f,ids in flag_groups.items() for i in ids.split()}
for r in rows:
 k=r['canonical_id']; d=records.get(k)
 r.update(source_bit_rate='',archive_metadata_status='no_selected_archive_source',raw_bytes_reverified='false',master_identity_verified='false')
 if d:
  for field in ['acoustic_mbid','raw_source_sha256','codec','extractor']:
   assert not r[field] or r[field]==d[field],(k,field,r[field],d[field])
  r.update(d);r['archive_metadata_status']='archived_metadata_reconciled';r['provenance_detail']='Pinned V3.2 evidence; source-side checked; raw bytes not reverified'
  if r['listening_join']=='exact_id':
   assert not r['listening_mbid'] or r['listening_mbid']==r['acoustic_mbid'];r['listening_mbid']=r['acoustic_mbid']
  if r['evidence_status'].startswith('eligible_'):
   assert (r['evidence_status']=='eligible_lossless')==(r['codec'] in ('flac','alac'))
 else:
  r['provenance_detail']='No selected source in pinned archive; preserve missing status' if r['source_track_id'] else 'Outside archived registry; no verified source identity'
 if r['source_track_id']:r['source_flags']=source_flags.get(k,'')
assert sum(bool(r['acoustic_mbid']) for r in rows)==148
assert sum(bool(r['listening_mbid']) for r in rows)==147
assert sum(r['listening_join']=='exact_id' for r in rows)==144
assert sum(r['listening_join']=='alternate_id_proxy' for r in rows)==3
assert sum(r['evidence_status']=='identity_flagged' and not r['listening_mbid'] for r in rows)==1
rp=BASE/'RC1_recording_provenance.csv'
with rp.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
s=B.read_text();m=re.search(r'const recordingMetadata=(\{.*?\});\nconst r=data.rows',s,re.S);assert m
meta=json.loads(m[1]);assert len(meta)==168
for r in rows:
 x=meta[r['runtime_id']];assert x['canonical_id']==r['canonical_id']
 for field in ['acoustic_mbid','listening_mbid','raw_source_sha256','codec','extractor','source_flags','source_bit_rate','archive_metadata_status','raw_bytes_reverified','master_identity_verified']:
  x[field]=r[field]
new=s[:m.start(1)]+json.dumps(meta,ensure_ascii=False,separators=(',',':'))+s[m.end(1):]
def once(old,rep):
 global new
 assert new.count(old)==1,(old,new.count(old));new=new.replace(old,rep)
once('V4.0 Beta 3 — The Assured Experience</title>','V4.0 RC1 — Provenance Review</title>')
once("flag.textContent='● V4.0 / BETA 3'","flag.textContent='● V4.0 / RC1 REVIEW'")
once("${x.source_flags?esc(x.source_flags):'Source-level export and raw-file hash verification remain incomplete.'}","${x.source_flags?esc(x.source_flags):'No additional archive flags recorded for this selected candidate.'}${x.raw_source_sha256?' Stored archival hash is recorded; raw bytes and original master have not been independently reverified.':''}")
once('<p class="caption">Codec: ${esc(x.codec)} · Extractor: ${esc(x.extractor||\'not exported\')}</p>', '<p class="caption">Codec: ${esc(x.codec)} · Extractor: ${esc(x.extractor||\'not exported\')} · Source bitrate: ${x.source_bit_rate?esc(String(x.source_bit_rate))+\' bps\':\'not reported (0)\'}</p><p class="caption" style="overflow-wrap:anywhere">Stored raw-source SHA-256: ${esc(x.raw_source_sha256||\'not available\')}</p>')
# Avoid a misleading 'no flags' message on missing candidates.
new=new.replace("x.source_flags?esc(x.source_flags):'No additional archive flags recorded for this selected candidate.'","x.source_flags?esc(x.source_flags):x.acoustic_mbid?'No additional archive flags recorded for this selected candidate.':'No selected archive source for this entry.'")
once('Detailed assurance reports, claim register and reproducible calculations are included in the separate private Beta 3 assurance package.','The RC1 provenance register reconciles all 148 selected archival observations, including one excluded identity-flagged candidate; all 147 eligible candidates have recording-level listening provenance. Stored source hashes have not been reverified against original raw files. Detailed assurance reports and the claim register remain in the separate research package.')
assert re.findall(r'[A-Za-z0-9+/=]{500,}',new)==re.findall(r'[A-Za-z0-9+/=]{500,}',s)
assert re.search(r'const data=(\{.*?\});const labPayload',new,re.S)[1]==re.search(r'const data=(\{.*?\});const labPayload',s,re.S)[1]
OUT.write_text(new)
checks.update({'beta3_sha256':True,'all_selected_provenance_complete':True,'all_eligible_listening_ids_complete':True,'eligibility_unchanged':True,'base_data_unchanged':True,'embedded_assets_unchanged':True,'known_existing_metadata_matches':True})
report={'source_commit':'ad7de1b0d8fce24a89097382fe985281d1ba9b97','source_blob':'ff897e122c946d094ec44620f91394b66b160265','local_checks':checks,'counts':{'selectable':168,'selected_archive_sources':148,'eligible':147,'flagged':1,'exact_listening':144,'alternate_listening':3,'missing_or_no_selected_source':20,'verified_raw_bytes':0,'verified_masters':0},'codec_counts':dict(Counter(r['codec'] for r in records.values())),'extractor_counts':dict(Counter(r['extractor'] for r in records.values())),'beta3_sha256':sha(B),'rc1_sha256':sha(OUT),'registry_sha256':sha(rp)}
(BASE/'RC01_local_validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
