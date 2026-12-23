"""Validate the small 2026-12-23 data snapshot entirely offline, with Python 3.9+."""
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
import csv,json,statistics
base=Path(__file__).resolve().parent
def read(name):
 with (base/name).open(encoding='utf-8-sig',newline='')as file:return list(csv.DictReader(file))
def parse(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def check(test,msg):
 if not test:raise ValueError(msg)
def verify():
 rows=read('gemini-evidence.csv')
 ref=json.loads((base/'cloud-check.json').read_text())
 check(len(rows)==8 and len({x['Reported string'] for x in rows})==8,'Expected eight distinct observations')
 check(ref['retrieved_utc'][:10]=='2026-12-23','Wrong catalogue day')
 times={};exact=set();models=0
 for row in rows:
  s=row['Reported string'];name=row['Name'];pub=parse(row['Published UTC'])
  check(row['Checked']=='2026-12-23' and row['Google model list']==ref['source'],s)
  check(urlsplit(row['Prompt Blueprints URL']).hostname=='promptblueprints.tech',s)
  x=urlsplit(row['Source cited by article'])
  check(x.hostname=='x.com' and '/status/' in x.path,s)
  ms=(int(x.path.split('/')[-1])>>22)+1288834974657
  created=datetime.fromtimestamp(ms/1000,timezone.utc)
  check(created.replace(microsecond=0)==parse(row['Source time estimated from post ID UTC']),s)
  lag=round((pub-created).total_seconds()/60)
  check(lag==int(row['Minutes from cited post to publication rounded']),s)
  u=row['Prompt Blueprints URL']
  check(times.setdefault(u,lag)==lag,s)
  cid=row['Related model ID'];release=row['Cloud release date']
  if cid:check(ref['ids'][cid]==release and urlsplit(row['Google announcement']).hostname=='blog.google',s)
  else:check(not release and not row['Related model announcement date'],s)
  for field,day in [('Calendar days to related announcement',row['Related model announcement date']),('Calendar days to Cloud release',release)]:
   expected=str((date.fromisoformat(day)-pub.date()).days)if day else ''
   check(row[field]==expected,s+' date gap')
  if row['String type']=='model':
   models+=1;raw=s.removeprefix('models/')
   if ref['ids'][raw]:
    label='Exact';exact.add(name);check(cid==raw,s)
   else:label='Name only' if cid else 'No matching row'
  else:
   check(row['String type']=='tier' and s in ('NEON','TIER_HELIUM'),s)
   label='Outside ID comparison'
  check(row['Cloud ID result']==label,s+' classification')
 check(len(times)==5 and models==6 and exact=={'Neon','Hydrogen'},'Unexpected cohort')
 studies=read('report-evidence.csv')
 check(len(studies)==4,'Expected four measurements')
 for r in studies:
  n=int(r['Numerator']);den=int(r['Denominator'])
  check(0<=n<=den and round(100*n/den,1)==float(r['Percent']),r['Measured event'])
 check({(int(r['Numerator']),int(r['Denominator'])) for r in studies if r['Topic']=='Gestalt'}=={(378,423),(20,28)},'Vote counts')
 memory=[r for r in studies if r['Topic']=='ChatGPT memory']
 check(len(memory)==2 and sum(int(r['Numerator'])for r in memory)==2050 and all(r['Denominator']=='2050' for r in memory),'Memory counts')
 print('Five articles, six model IDs, two exact matches and two tier labels. All four study measurements passed.')
 print('Median time from the five selected source IDs to article publication was',statistics.median(times.values()),'minutes.')
if __name__=='__main__':verify()
