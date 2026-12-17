"""Independent RA-02 calculations on frozen RA-01 register. Run in directory containing inputs. No network or mutation of milestone."""
from pathlib import Path
import json,re,hashlib,itertools
import numpy as np,pandas as pd
from scipy.spatial.distance import pdist,squareform,cdist
from scipy.cluster.hierarchy import linkage,to_tree
from scipy.stats import rankdata,spearmanr
from sklearn.metrics import adjusted_rand_score
P=Path(__file__).parent
read=lambda f:json.loads((P/f).read_text())
r=pd.read_csv(P/'RA01_recording_register.csv'); z=[f'z_{i}' for i in range(1,11)]; allr=r[r[z].notna().all(axis=1)].copy().reset_index(drop=True); core=allr[allr.scope=='studio_core'].copy().reset_index(drop=True)
assert len(allr)==147 and len(core)==146
W=np.repeat(np.array([.25,.25,.25,.25])/np.array([3,3,2,2]),[3,3,2,2]); A=read('LAB-02_evidence.json')['albums']; names=[a['name'] for a in A];features=read('LAB-02_evidence.json')['features']; rng=np.random.default_rng(20261209)
def dmat(df,w=W):return squareform(pdist(df[z].to_numpy()*np.sqrt(w)))
def dist(x,y,w=W):return float(np.sqrt(np.sum(w*(x-y)**2)))
def album_stats(df,w=W):
 out={}
 for a,g in df.groupby('album'):
  if len(g)>=3:out[a]=float(pdist(g[z].to_numpy()*np.sqrt(w)).mean())
 return out
def centroids(df):return {a:g[z].to_numpy().mean(0) for a,g in df.groupby('album') if len(g)>=3}
def album_pairs(df,w=W):
 c=centroids(df); return {(a,b):dist(c[a],c[b],w) for a,b in zip(names,names[1:]) if a in c and b in c}
def top(d,n=3,reverse=True):return sorted(d.items(),key=lambda x:x[1],reverse=reverse)[:n]
def exceptions(df,w=W):
 x=df[z].to_numpy();D=dmat(df,w); np.fill_diagonal(D,np.inf); med=np.median(x,axis=0);out=[]
 for i,row in df.reset_index(drop=True).iterrows():
  idx=np.flatnonzero(df.album.to_numpy()==row.album); idx=idx[idx!=i]
  out.append([dist(x[i],med,w),dist(x[i],x[idx].mean(0),w) if len(idx)>=2 else np.nan,np.sort(D[i])[:5].mean()])
 return np.array(out)
ex=exceptions(core); lab2=read('LAB-02_evidence.json')['rows']; ref=pd.DataFrame(lab2).set_index('id').loc[core.source_track_id]; errs=np.max(np.abs(ex-ref[['catalogue','album','knn']].to_numpy()),axis=0)
lab1={a['name']:a for a in read('lab01_album_statistics.json')}; disp=album_stats(core); loss=core[core.evidence_status=='eligible_lossless'].reset_index(drop=True);dl=album_stats(loss);disp_err=max(abs(v-lab1[a]['score']) for a,v in disp.items());disp_loss_err=max(abs(v-lab1[a]['lossScore']) for a,v in dl.items())
lab4=read('LAB-04_evidence.json'); pairs=album_pairs(core); pairs_l=album_pairs(loss);cs=centroids(core);allpairs={(a,b):dist(cs[a],cs[b]) for a,b in itertools.combinations(names[:-1],2)};err4=max(abs(allpairs[names[x['i']],names[x['j']]]-x['d']) for x in lab4['cohorts']['all']['pairs']);pca=np.linalg.svd(np.array([cs[a] for a in names[:-1]])*np.sqrt(W)-np.mean(np.array([cs[a] for a in names[:-1]])*np.sqrt(W),0),compute_uv=False);pca=pca*pca/(pca*pca).sum()
# Within-album rank correlation on centered fractional midranks; not global Spearman.
def rankwithin(df,cols):
 result=np.zeros((len(df),len(cols)))
 for _,idx in df.groupby('album').indices.items():
  for j,c in enumerate(cols):
   ranks=rankdata(df.iloc[idx][c]);result[idx,j]=(ranks-ranks.mean())/len(idx)
 return result
core[['cat','loo','knn']]=ex;core['intensity']=core.total_listens/core.unique_listeners
cols=['cat','loo','knn']+z; outcomes=['unique_listeners','total_listens','intensity'];
def corrs(df):
 df=df.reset_index(drop=True); within=rankwithin(df,cols+outcomes);out={}
 for j,y in enumerate(outcomes):
  out[y]=[[float(spearmanr(df[c],df[y]).statistic),float(np.corrcoef(within[:,i],within[:,len(cols)+j])[0,1])] for i,c in enumerate(cols)]
 return out
exact=core[core.listening_join=='exact_id'].copy(); exl=exact[exact.evidence_status=='eligible_lossless']; cor=corrs(exact);cor_all=corrs(core);cor_l=corrs(exl);ref3=read('LAB-03_evidence.json')['stats']['exact'];corr_err=max(np.max(np.abs(np.array(cor[y])-np.array(ref3[k]))) for y,k in zip(outcomes,['users','listens','intensity']))
# leave-one-album-out and album-level bootstrap (descriptive, not sampling inference)
loo_corr={a:corrs(exact[exact.album!=a])['unique_listeners'] for a in names if a in set(exact.album)}
# rank by album and hidden gem definitions

def preference(df):
 df=df.copy();df['intensity']=df.total_listens/df.unique_listeners;df['reachrank']=df.groupby('album').unique_listeners.rank(pct=True);df['irank']=df.groupby('album').intensity.rank(pct=True)
 f=df[df.author_favourite];o=df[~df.author_favourite];return {'n':len(df),'fav_n':len(f),'others_n':len(o),'fav_median_reach':float(f.unique_listeners.median()),'other_median_reach':float(o.unique_listeners.median()),'fav_median_intensity':float(f.intensity.median()),'other_median_intensity':float(o.intensity.median()),'fav_median_album_reach_rank':float(f.reachrank.median()),'fav_median_album_intensity_rank':float(f.irank.median()),'catalogue_gems':df.loc[(df.unique_listeners<df.unique_listeners.median())&(df.intensity>=df.intensity.quantile(.75)),['title','author_favourite']].to_dict('records'),'album_gems':df.loc[(df.reachrank<.5)&(df.irank>=.75),['title','reachrank','irank','author_favourite']].to_dict('records')}
# independent average linkage, same partition rule (split largest groups above 32)
def parts(df,w=W,limit=32):
 t=to_tree(linkage(pdist(df[z].to_numpy()*np.sqrt(w)),method='average'));p=[t]
 while any(n.count>limit for n in p):
  n=max((n for n in p if not n.is_leaf()),key=lambda n:(n.count,n.dist));i=p.index(n);p[i:i+1]=[n.left,n.right]
 return [set(df.iloc[n.pre_order()].local_id) for n in p]
base=parts(allr);stored=[set(g.local_id) for _,g in allr.groupby('named_family_balanced')];stored_map={frozenset(g.local_id):a for a,g in allr.groupby('named_family_balanced')};match=sum(frozenset(x) in stored_map for x in base)
def labels(p,ids):return [next(i for i,a in enumerate(p) if id in a) for id in ids]
def stability(p,df):
 ids=list(df.local_id);base_sub=[a&set(ids) for a in base];return float(adjusted_rand_score(labels(base_sub,ids),labels(p,ids)))
def family_jaccard(p,ids):
 s=set(ids);return {name:max((len((set(a)&s)&b)/len((set(a)&s)|b) for b in p),default=0) for a,name in stored_map.items() if len(a)>=5 and len(set(a)&s)>0}
# Weight sensitivity: fixed scenarios, plus 200 random family weights near balanced (Dirichlet(8,8,8,8)).
scenarios={'balanced':np.array([.25]*4),'rhythm emphasis':np.array([.55,.15,.15,.15]),'timbre emphasis':np.array([.15,.55,.15,.15]),'harmony emphasis':np.array([.15,.15,.55,.15]),'dynamics emphasis':np.array([.15,.15,.15,.55]),'equal descriptor':np.array([.3,.3,.2,.2])};scenario=[]
for n,f in scenarios.items():
 w=np.repeat(f/np.array([3,3,2,2]),[3,3,2,2]);p=parts(allr,w); ap=album_pairs(core,w); di=album_stats(core,w);scenario.append({'name':n,'family_weights':f.tolist(),'groups':len(p),'ARI':stability(p,allr),'jaccard':family_jaccard(p,allr.local_id),'largest_transition':list(top(ap,1)[0]),'min_dispersion':list(top(di,1,False)[0]),'max_dispersion':list(top(di,1)[0])})
pl=parts(allr[allr.evidence_status=='eligible_lossless'].reset_index(drop=True));lossall=allr[allr.evidence_status=='eligible_lossless'].reset_index(drop=True);loss_stab={'groups':len(pl),'ARI':stability(pl,lossall),'jaccard':family_jaccard(pl,lossall.local_id)}
from collections import Counter
win=Counter(); low=Counter(); high=Counter();aris=[];jacc=[];knn_overlap=[];maxes=[Counter(),Counter(),Counter()];D=dmat(allr);np.fill_diagonal(D,np.inf);nn=np.argsort(D,axis=1)[:,:10]
for f in rng.dirichlet([8]*4,200):
 w=np.repeat(f/np.array([3,3,2,2]),[3,3,2,2]);p=parts(allr,w);aris.append(stability(p,allr));jacc.append(family_jaccard(p,allr.local_id));ap=album_pairs(core,w);di=album_stats(core,w);win[' → '.join(top(ap,1)[0][0])]+=1;low[top(di,1,False)[0][0]]+=1;high[top(di,1)[0][0]]+=1
 E=exceptions(core,w)
 for k in range(3):maxes[k][core.iloc[np.nanargmax(E[:,k])].title]+=1
 D2=dmat(allr,w);np.fill_diagonal(D2,np.inf);n2=np.argsort(D2,axis=1)[:,:10];knn_overlap.append(np.mean([len(set(a)&set(b))/10 for a,b in zip(nn,n2)]))
# leave one track out from each of the two albums (one omission at a time)
va=core[core.album=='Violator'];sa=core[core.album=='Songs of Faith and Devotion'];delta=cs['Songs of Faith and Devotion']-cs['Violator'];con=W*delta**2;con=con/con.sum();vr=[dist(g.drop(i)[z].to_numpy().mean(0),other[z].to_numpy().mean(0)) for g,other in [(va,sa),(sa,va)] for i in g.index]
# LAB06 fixed weighted PCA, input parity and example recommender checks
html=(P/'LAB-06_Your_Architecture_of_Feeling_v0.1.html').read_text();l6=json.loads(re.search(r'const D\s*=\s*(\{.*?\});',html,re.S)[1]);l6r=[x for x in l6['rows'] if x['z'] is not None];X=np.array([x['z'] for x in l6r])*np.sqrt(W);s=np.linalg.svd(X-X.mean(0),compute_uv=False);pca6=float(sum(s[:2]**2)/sum(s**2));
# examples with actual nearest/farthest distances; multi-anchor deterministic round robin from lab definition

def recommend(df,anchor_titles,far=False):
 df=df.reset_index(drop=True);a=[i for i,t in enumerate(df.title) if t in anchor_titles];D=dmat(df);c=[i for i in range(len(df)) if i not in a];ids=df.local_id.tolist()
 if not a:return []
 if far:out=sorted(c,key=lambda i:(-min(D[i,j] for j in a),ids[i]))[:6];return [(df.iloc[i].title,df.iloc[min(a,key=lambda j:D[i,j])].title,float(min(D[i,j] for j in a))) for i in out]
 rem=sorted(a,key=lambda i:(sum(D[i,j] for j in a),ids[i]));ordered=[rem.pop(0)]
 while rem:rem.sort(key=lambda i:(-min(D[i,j] for j in ordered),ids[i]));ordered.append(rem.pop(0))
 out=[]
 while c and len(out)<6:
  for j in ordered:
   if not c or len(out)==6:break
   i=min(c,key=lambda i:(D[i,j],ids[i]));c.remove(i);out.append((df.iloc[i].title,df.iloc[j].title,float(D[i,j])))
 return out
l6map={x['id']:x for x in l6r}; lab6_vector_error=max(float(np.max(np.abs(np.array(l6map[row.source_track_id]['z'])-row[z].to_numpy(dtype=float)))) for _,row in core.iterrows());
family_profiles=[{'name':name,'n':len(a),'mean':allr[allr.local_id.isin(a)][z].mean().tolist(),'lossless_n':int((allr[allr.local_id.isin(a)].evidence_status=='eligible_lossless').sum())} for a,name in stored_map.items()]
R={'inputs':{'core':len(core),'eligible':len(allr),'lossless_core':len(loss),'exact_core':len(exact),'exact_lossless':len(exl),'seed':20261209},'reproduction':{'LAB01_max_abs_error':disp_err,'LAB01_lossless_max_abs_error':disp_loss_err,'LAB02_max_abs_error':errs.tolist(),'LAB03_max_abs_error':float(corr_err),'LAB04_pair_max_abs_error':err4,'LAB04_PCA_variance':pca[:2].tolist(),'LAB06_PCA_variance':pca6,'LAB06_stored_PCA_variance':l6['pca_variance'],'LAB06_vector_max_abs_error':lab6_vector_error,'LAB06_eligible':len(l6r),'named_groups_reproduced':match,'groups':len(base)},'dispersion':disp,'dispersion_lossless':dl,'adjacent':{' → '.join(k):v for k,v in pairs.items()},'adjacent_lossless':{' → '.join(k):v for k,v in pairs_l.items()},'Violator_SOFD':{'distance':pairs['Violator','Songs of Faith and Devotion'],'lossless':pairs_l['Violator','Songs of Faith and Devotion'],'loo_range':[min(vr),max(vr)],'family_squared_contribution':[float(sum(con[:3])),float(sum(con[3:6])),float(sum(con[6:8])),float(sum(con[8:]))]},'Violator_SOTU':allpairs['Violator','Sounds of the Universe'],'exception_top':{k:[(core.iloc[i].title,float(ex[i,j])) for i in np.argsort(ex[:,j])[-5:][::-1]] for j,k in enumerate(['catalogue','album','knn'])},'correlation':{'labels':cols,'exact':cor,'all_with_proxies':cor_all,'lossless':cor_l,'leave_one_album_out':loo_corr},'preference':{'exact':preference(exact),'with_proxies':preference(core),'lossless':preference(exl)},'families':{'scenarios':scenario,'lossless':loss_stab,'profiles':family_profiles,'random_weights_ARI_quantiles':np.quantile(aris,[0,.1,.5,.9,1]).tolist(),'random_weights_jaccard_median':{k:float(np.median([d[k] for d in jacc])) for k in jacc[0]},'nearest10_overlap_quantiles':np.quantile(knn_overlap,[0,.5,1]).tolist(),'size_cap_sensitivity':{str(cap):len(parts(allr,limit=cap)) for cap in [20,24,32,40,50]}},'random_weights':{'draws':200,'largest_transition':dict(win),'lowest_dispersion':dict(low),'highest_dispersion':dict(high),'exception_winners':[dict(x) for x in maxes]},'discovery_examples':{'LAB06_core_Home':recommend(core,['Home']),'LAB06_core_Home_and_Stripped':recommend(core,['Home','Stripped']),'Home':recommend(allr,['Home']),'Home_and_Stripped':recommend(allr,['Home','Stripped']),'Home_contrast':recommend(allr,['Home'],True),'unmeasured_only':recommend(allr,['Wagging Tongue'])}}
(P/'RA02_results.json').write_text(json.dumps(R,indent=2,allow_nan=False));print(json.dumps({k:R[k] for k in ['inputs','reproduction','Violator_SOFD','Violator_SOTU','random_weights','families','discovery_examples']},indent=2)[:18000])
