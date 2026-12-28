"""How long do new AI model catalogue entries last? Evidence: git history of github.com/anomalyco/models.dev.
python3 verify-listings.py              check the saved rows offline
python3 verify-listings.py --repo PATH  rebuild every row from a full local clone and compare
Python 3.9 or later, standard library only. --repo also needs git. It never writes to the clone.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import collections as co,csv,datetime as dt,re,statistics,subprocess,sys
here=Path(__file__).resolve().parent
PIN='add103a703a0ac0d921062cef5c9cbed6a90e6e5'
def stamp(s):return int(dt.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())
def iso(t):return dt.datetime.fromtimestamp(t,dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
START,STOP=stamp('2026-11-01T00:00:00Z'),stamp('2026-12-14T00:00:00Z')
WINDOW=14*86400
MOVED,PROVIDER='Same file name kept elsewhere in provider','Whole provider removed'
SAME,LEFT,OPEN='Linked model still listed under another ID','Linked model left the provider listing','No linked model, cannot classify further'
cols=['Provider','Entry file','First listed UTC','Adding commit','Removed UTC','Removing commit','Hours listed','Outcome','Linked model','Entries deleted by that commit','Entries added at provider by that commit','Listed again UTC']
pcols=['Provider','New entries','Removed within 14 days','Of which entry removed']
def need(ok,msg):
 if not ok:raise SystemExit('Check failed: '+msg)
def rebuild(repo):
 def git(*a,allow=(0,)):
  p=subprocess.run(['git','-C',repo,*a],capture_output=True,text=True,encoding='utf-8')
  need(p.returncode in allow,p.stderr.strip());return p.stdout
 need(git('rev-parse','--is-shallow-repository').strip()=='false','A shallow clone would misread old entries as new')
 log=git('log','--reverse','--first-parent','--no-renames','--name-status','--format=@%H %ct',PIN,'--','providers/*/models/**')
 commits=[]
 for line in log.splitlines():
  if line.startswith('@'):h,t=line[1:].split();commits.append((h,int(t),[],[]))
  elif line:
   k,p=line.split('\t')
   if p.endswith('.toml') and k in 'AD':commits[-1][2 if k=='A' else 3].append(p)
 need(all(a[1]<=b[1] for a,b in zip(commits,commits[1:])),'Commit times out of order')
 prov=lambda p:p.split('/')[1]
 name=lambda p:p.rsplit('/',1)[1].lower()
 live=co.defaultdict(set);seen=set();new=[];drops=co.defaultdict(list);adds=co.defaultdict(list);skipped=co.Counter()
 for h,t,A,D in commits:
  had={prov(p):len(live[prov(p)]) for p in A}
  for p in D:live[prov(p)].discard(p)
  for p in A:live[prov(p)].add(p);adds[p].append(t)
  touched={prov(p) for p in D};fresh=co.Counter(prov(p) for p in A)
  for p in A:
   # New means: path never listed before, provider already had entries, and the commit deleted nothing
   # at that provider. The last rule drops renames, swaps and restructures, which are not new listings.
   if p not in seen and START<=t<STOP:
    if not had[prov(p)]:skipped['arrived with a new provider']+=1
    elif prov(p) in touched:skipped['added while the same commit deleted entries at that provider']+=1
    else:new.append((p,h,t))
   seen.add(p)
  for p in D:
   why=PROVIDER if not live[prov(p)] else MOVED if name(p) in {name(q) for q in live[prov(p)]} else ''
   drops[p].append((h,t,why,len(D),fresh[prov(p)]))
 def finish(x):
  p,h,t=x;hit=[d for d in drops[p] if t<=d[1]<t+WINDOW]
  if not hit:return None
  dh,dtm,why,n,extra=hit[0]
  m=re.search(r'^base_model\s*=\s*"([^"]+)"',git('show',dh+'^:'+p),re.M);base=m[1] if m else ''
  if not why:
   why=OPEN if not base else SAME if git('grep','-l','-F','base_model = "'+base+'"',dh,'--','providers/'+prov(p)+'/models',allow=(0,1)) else LEFT
  back=[a for a in adds[p] if a>dtm]
  return [prov(p),p,iso(t),h,iso(dtm),dh,format((dtm-t)/3600,'.2f'),why,base,str(n),str(extra),iso(back[0]) if back else '']
 with ThreadPoolExecutor(6) as pool:rows=sorted((r for r in pool.map(finish,new) if r),key=lambda r:(r[2],r[1]))
 for k,v in skipped.items():print('Left out:',v,k)
 total=co.Counter(prov(p) for p,_,_ in new);rem=co.Counter(r[0] for r in rows);ent=co.Counter(r[0] for r in rows if r[7] in (SAME,LEFT,OPEN))
 return rows,[[k,str(total[k]),str(rem[k]),str(ent[k])] for k in sorted(total)]
def read(n,c):
 with (here/n).open(encoding='utf-8',newline='') as f:r=list(csv.reader(f))
 need(r[0]==c,n+' columns');return r[1:]
def summarise(rows,provs):
 need(len({r[1] for r in rows})==len(rows),'Duplicate entry')
 for r in rows:
  a,b=stamp(r[2]),stamp(r[4])
  need(START<=a<STOP and 0<=b-a<WINDOW and r[6]==format((b-a)/3600,'.2f'),'Time arithmetic '+r[1])
  need(not r[11] or stamp(r[11])>b,'Relisting order '+r[1])
  need(r[1].startswith('providers/'+r[0]+'/models/') and all(re.fullmatch('[0-9a-f]{40}',r[i]) for i in (3,5)),'Identifier '+r[1])
  need(r[7] in (MOVED,PROVIDER,SAME,LEFT,OPEN) and (r[7] not in (SAME,LEFT) or r[8]) and not (r[7]==OPEN and r[8]),'Outcome '+r[1])
 rem=co.Counter(r[0] for r in rows);ent=co.Counter(r[0] for r in rows if r[7] in (SAME,LEFT,OPEN))
 need(all(int(p[2])==rem[p[0]] and int(p[3])==ent[p[0]] and int(p[1])>=rem[p[0]] for p in provs) and set(rem)<={p[0] for p in provs},'Provider totals')
 n=sum(int(p[1]) for p in provs);kinds=co.Counter(r[7] for r in rows);e=[r for r in rows if r[7] in (SAME,LEFT,OPEN)];h=[float(r[6]) for r in e]
 print(n,'new entries at',len(provs),'existing providers')
 for k in (PROVIDER,MOVED,SAME,LEFT,OPEN):print(' ',kinds[k],k)
 print(len(e),'entry removals,',format(100*len(e)/n,'.1f')+'%, at',len(ent),'providers; top five providers',sum(v for _,v in ent.most_common(5)))
 print('Upper bound where the model may have left:',kinds[LEFT]+kinds[OPEN],format(100*(kinds[LEFT]+kinds[OPEN])/n,'.1f')+'%')
 print('Median hours listed',format(statistics.median(h),'.1f'),'| under 24 h:',sum(x<24 for x in h),'| listed again by the pinned commit:',sum(bool(r[11]) for r in e))
 print('Deleted by a commit that added nothing at that provider:',sum(r[10]=='0' for r in e))
 print('Expected misses for one daily check at a random time:',format(sum(max(0,1-x/24) for x in h),'.1f'))
if __name__=='__main__':
 a=sys.argv[1:]
 if a[:1]==['--repo'] and len(a) in (2,3):
  rows,provs=rebuild(a[1])
  if a[2:]==['--write']:
   for n,c,r in (('listing-removals.csv',cols,rows),('listing-providers.csv',pcols,provs)):
    with (here/n).open('x',newline='',encoding='utf-8') as f:w=csv.writer(f,lineterminator='\n');w.writerow(c);w.writerows(r)
  need(rows==read('listing-removals.csv',cols) and provs==read('listing-providers.csv',pcols),'Rebuilt rows differ from saved rows')
  print('Rebuilt from the pinned history. All rows match.')
 else:need(not a,'Unknown option')
 summarise(read('listing-removals.csv',cols),read('listing-providers.csv',pcols))
