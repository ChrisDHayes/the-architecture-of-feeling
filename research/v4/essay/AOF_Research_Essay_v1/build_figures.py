from pathlib import Path
import json, html, math, textwrap
import pandas as pd
import cairosvg
P=Path(__file__).parent; F=P/'figures'; F.mkdir(exist_ok=True)
r=json.load(open(P/'data'/'RA02_results.json'))
C={'bg':'#0b0b0d','panel':'#16171b','line':'#3b3c44','fg':'#f3f0ea','muted':'#bbb9ba','red':'#eb6875','warm':'#e7c4ba','blue':'#9fc0d5','green':'#a9c9ba','gold':'#e2bb80'}
def esc(s):return html.escape(str(s))
def t(x,y,s,size=24,color='fg',weight=400,anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{C.get(color,color)}">{esc(s)}</text>'
def lines(x,y,s,width=45,size=22,color='muted',leading=29,weight=400):
 return ''.join(t(x,y+i*leading,a,size,color,weight) for i,a in enumerate(textwrap.wrap(s,width)))
def rect(x,y,w,h,fill='panel',stroke='line',rx=12):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{C.get(fill,fill)}" stroke="{C.get(stroke,stroke)}"/>'
def line(x,y,x2,y2,c='line',w=1,dash=''):return f'<path d="M{x} {y}L{x2} {y2}" stroke="{C.get(c,c)}" stroke-width="{w}" fill="none" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def make(name,k,title,sub,body,notes,H=790):
 a=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H}" viewBox="0 0 1200 {H}" font-family="DejaVu Sans,Arial,sans-serif"><rect width="1200" height="{H}" fill="{C["bg"]}"/>'+t(42,42,'THE ARCHITECTURE OF FEELING   /   '+k,18,'red',700)+t(42,94,title,39,'fg',700)+t(42,131,sub,21,'muted')+line(42,153,1158,153)+body+line(42,H-92,1158,H-92)+t(42,H-63,'Christopher Hayes (2026) · Original research synthesis',17,'warm',700)+lines(42,H-36,notes,128,15,'muted',19)+'</svg>'
 (F/(name+'.svg')).write_text(a);cairosvg.svg2png(bytestring=a.encode(),write_to=str(F/(name+'.png')),output_width=1800)
# F1: epistemic levels with evidence requirements
b=''; rows=[('01','MEASUREMENT','Archived descriptors','Tempo, onsets, spectral centroid, loudness.','Source ID, codec, extractor, eligibility.','blue'),('02','COMPUTATION','Relationships','Distance, cohesion, hierarchy, neighbours.','Normalization, weights, cohort, sensitivity.','warm'),('03','INTERPRETATION','Musical reading','Named families, contrast, creative context.','Editorial rationale and historical testimony.','gold'),('04','LIVED MEANING','Personal experience','Preference, memories, belonging, emotion.','Listener testimony; not inferred from sound.','red')]
for i,(n,lab,h,d,req,c) in enumerate(rows):
 y=176+i*112;b+=rect(42,y,1116,99)+t(62,y+39,n,31,c,700)+t(135,y+29,lab,15,c,700)+t(135,y+63,h,28,'fg',700)+lines(470,y+30,d,30,20,'fg',25)+lines(850,y+28,req,27,18,'muted',22)
 if i<3:b+=line(88,y+99,88,y+112,c,2)
b+=t(42,654,'A transition between levels requires additional evidence; it is not an automatic inference.',20,'warm',700)
make('F01_Layers_of_Musical_Identity','F01','The layers of musical identity','Separate the object measured from the meaning attributed to it.',b,'Conceptual framework. Sources: Porter et al. (2015); Bogdanov et al. (2013); Juslin & Västfjäll (2008); Janata (2009).',770)
# F2: actual consecutive distances, annotation and attribution
b=''; adj=list(r['adjacent'].items()); labs=['81→82','82→83','83→84','84→86','86→87','87→90','90→93','93→97','97→01','01→05','05→09','09→13','13→17','17→23']; X=82; Y=460; W=1050; H=220; step=W/14
for val in [0,.25,.5,.75,1]:
 y=Y-val*H;b+=line(X,y,1135,y,'line');b+=t(X-13,y+6,f'{val:.2f}',16,'muted',anchor='end')
for i,l in enumerate(labs):
 x=X+i*step+9
 if i<13:
  v=adj[i][1];h=v*H;c='red' if i==6 else ('gold' if i==8 else 'blue');b+=rect(x,Y-h,step-18,h,c,c,2)+t(x+(step-18)/2,Y-h-8,f'{v:.2f}',16,c,700,'middle')
 else:b+=rect(x,Y-28,step-18,28,'bg','muted',2)+t(x+(step-18)/2,Y-38,'N/A',16,'muted',700,'middle')
 b+=t(x+(step-18)/2,Y+25,l,16,'muted',anchor='middle')
b+=t(82,193,'Weighted ten-dimensional distance between consecutive album centroids',20,'fg',700)+t(82,516,'Largest observed departure: Violator → Songs of Faith and Devotion',24,'red',700)+t(82,549,'190/200 near-balanced weight draws · 0.927 lossless-tagged comparison',20,'warm')
b+=t(82,591,'Squared distance by feature family',18,'muted',700)
vals=r['Violator_SOFD']['family_squared_contribution']; xx=82
for v,c in zip(vals,['blue','gold','green','red']):b+=rect(xx,607,1050*v,25,c,c,0);xx+=1050*v
for x,lab,v,c in zip([82,345,608,871],['Rhythm','Timbre','Harmony','Dynamics'],vals,['blue','gold','green','red']):b+=t(x,663,f'{lab}  {v*100:.1f}%',20,c,700)
make('F02_Continuity_and_Departure','F02','Continuity and departure','Chronology, distance and recurrence describe different aspects of change.',b,'Measured panel: Hayes (2026), RA-02 / LAB-04. No interpolation to Memento Mori. Sensitivity frequencies are not confidence levels.',780)
# F3: empirical scatter of 143 exact IDs, log reach, linear intensity
b=''; df=pd.read_csv(P/'data'/'LAB-05_preference_evidence.csv');df=df[(~df.proxy)&df.users.notna()&df.intensity.notna()].copy();assert len(df)==143
xmin=math.floor(math.log10(df.users.min())*10)/10;xmax=math.ceil(math.log10(df.users.max())*10)/10;ymax=math.ceil(df.intensity.max()/2)*2
X,Y,W,H=110,540,730,330
sx=lambda u:X+(math.log10(u)-xmin)/(xmax-xmin)*W
sy=lambda v:Y-v/ymax*H
for u in [1000,3000,10000,30000,100000]:
 if xmin<=math.log10(u)<=xmax:b+=line(sx(u),210,sx(u),Y)+t(sx(u),Y+25,f'{u:,}',15,'muted',anchor='middle')
for v in range(0,ymax+1,4):b+=line(X,sy(v),X+W,sy(v))+t(X-12,sy(v)+5,str(v),16,'muted',anchor='end')
med=df.users.median();q=df.intensity.quantile(.75)
b+=line(sx(med),210,sx(med),Y,'gold',2,'7 5')+line(X,sy(q),X+W,sy(q),'gold',2,'7 5')
for _,a in df.sort_values('declared_favourite').iterrows():
 c='red' if a.declared_favourite else 'blue';b+=f'<circle cx="{sx(a.users):.2f}" cy="{sy(a.intensity):.2f}" r="{5 if a.declared_favourite else 3.5}" fill="{C[c]}" opacity="{.95 if a.declared_favourite else .58}"/>'
b+=t(110,189,'Listens per listener',18,'fg',700)+t(475,590,'Unique listeners (logarithmic scale)',18,'fg',700,'middle')
for x,c,lab in [(110,'blue','Other recordings'),(390,'red','Author favourites')]:b+=f'<circle cx="{x+7}" cy="622" r="6" fill="{C[c]}"/>'+t(x+21,628,lab,18,'muted')
b+=rect(865,184,293,462)+t(884,219,'BEYOND THE PLOT',16,'gold',700)+lines(884,260,'Reach: how many distinct accounts listened.',24,21,'fg',28)+lines(884,350,'Repetition: listens divided by listeners.',24,21,'fg',28)+lines(884,441,'Preference: declared by the author, not predicted.',24,21,'fg',28)+lines(884,551,'Resonance: personal meaning is not measured here.',24,20,'red',27,700)
b+=t(110,662,'Gold dashed lines: median reach and 75th percentile repetition (editorial thresholds).',16,'muted')
make('F03_Reach_Resonance_Divide','F03','The reach–resonance divide','Behaviour is observable; emotional attachment needs its own evidence.',b,'Hayes (2026), LAB-05 exact-ID cohort, n=143; ListenBrainz snapshot 9 Nov 2026. Conceptual boundary informed by Salganik et al. (2006) and Rentfrow et al. (2011).',790)
# F4: narrative synthesis noncausal, three channels plus author role
b=''; cards=[(42,'blue','SOUND','Acoustic evidence','Recording structure and similarity','What the model can describe'),(428,'gold','BEHAVIOUR','Listening evidence','Reach and repeated listening','What the counts can describe'),(814,'warm','MEMORY','Personal testimony','Life events, concerts, relationships','What the listener can articulate')]
for x,c,k,h,d,tag in cards:
 b+=rect(x,180,344,214)+t(x+20,213,k,16,c,700)+t(x+20,252,h,26,'fg',700)+lines(x+20,295,d,28,22,'muted',29)+lines(x+20,367,tag,34,16,c,20,700)
 b+=line(x+172,394,x+172,449,c,2,'5 5')+line(x+172,449,600,449,c,2,'5 5')
b+=line(600,449,600,472,'warm',2,'5 5')+rect(210,472,780,130,'panel','red')+t(600,515,'THE LISTENER IN CONTEXT',26,'red',700,'middle')+t(600,551,'Meaning is interpreted, not computed from the other channels.',21,'fg',400,'middle')+t(600,581,'The same recording can matter differently across a lifetime.',19,'muted',400,'middle')+t(600,644,'Discovery invites reflection; reflection may lead to further listening.',20,'warm',700,'middle')
make('F04_Architecture_of_Feeling','F04','The architecture of feeling','An interpretive synthesis, not a tested causal or psychological model.',b,'Conceptual framework: Hayes (2026), informed by Juslin & Västfjäll (2008), Janata (2009), Rentfrow et al. (2011), and the project’s declared favourites and memories.',780)
print('4 figures generated, exact listening cohort:',len(df))
