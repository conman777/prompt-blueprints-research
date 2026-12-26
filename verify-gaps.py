"""Reconstruct a two-run statistic from the printed Table 3 of arXiv 2612.35119v1.
With no arguments, verify the saved rows offline. --source also checks the public
preprint. Standard library only, Python 3.9 or later.
"""
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from html import unescape
from urllib.request import urlopen,Request
import csv,re,sys
h=Path(__file__).resolve().parent
paper='https://arxiv.org/html/2612.35119v1'
file=h/'senior-swe-gaps.csv'
columns=['Paper tier','Model','Effort','Mean task maximum','Mean task minimum','Mean absolute pair gap in points','Source']
def check(ok,msg):
 if not ok:raise ValueError(msg)
def gap(a,b):return str(((D(a)-D(b))*2/3).quantize(D('0.01'),rounding=ROUND_HALF_UP))
def clean(s):return ' '.join(unescape(re.sub(r'<[^>]*>',' ',s)).split())
def source():
 request=Request(paper,headers={'User-Agent':'PromptBlueprints source review (+https://promptblueprints.tech/)'})
 with urlopen(request,timeout=25)as r:
  check(r.status==200 and r.geturl()==paper,'Unverified paper location')
  body=r.read(3500000).decode('utf-8')
 fig=re.search(r'<figure id="S5.T3"[^>]*>(.*?)</figure>',body,re.S)
 check(fig is not None and '95 tasks' in clean(body) and 'Overall' in clean(fig[1]),'Unexpected table')
 data=[[clean(c)for c in re.findall('<t[dh][^>]*>(.*?)</t[dh]>',row,re.S)]for row in re.findall('<tr[^>]*>(.*?)</tr>',fig[1],re.S)]
 check(len(data)==17 and data[0][3]=='Overall' and data[1][4:6]==['pass@3','pass 3'],'Unexpected columns')
 tier=None
 for r in data[2:]:
  check(len(r)==12,'Unexpected row width')
  tier=r[0] or tier
  best,worst=r[4],r[5]
  mid=D(r[3].split(' ')[0])
  check(D(best)>=mid>=D(worst),'Check max/mean/min order')
  yield [tier,r[1],r[2],best,worst,gap(best,worst),paper+'#S5.T3']
def verify():
 # Enumerate all 176,851 ordered-by-value triples on a 0–100 integer grid, including ties.
 trials=0
 for triple in combinations_with_replacement(range(101),3):
  total=sum(abs(a-b) for a,b in combinations(triple,2))
  check(total==2*(max(triple)-min(triple)),'Pair identity')
  trials+=1
 check(trials==176851,'Wrong number of triples')
 with file.open(encoding='utf-8-sig') as f:
  rows=list(csv.reader(f))
 check(rows[0]==columns,'Column mismatch')
 records=rows[1:];check(len(records)==len({row[1] for row in records})==15,'Incomplete sample')
 for tier,model,effort,best,worst,result,url in records:
  check(tier in ('1','2','3') and D(100)>=D(best)>=D(worst)>=D(0) and result==gap(best,worst) and url==paper+'#S5.T3','Unexpected '+model)
 leaders=[(r[1],r[5]) for r in records if r[0]=='1']
 check(leaders==[('Claude Fable 5','15.13'),('Claude Fable 5.1','14.53'),('Claude Opus 5','12.20'),('GPT-5.6 Sol','15.47')],'Check first tier')
 print('Verified 15 printed rows, four in tier one, plus 176,851 sample triples.')
 return records
if __name__=='__main__':
 if sys.argv[1:]==['--write']:
  listed=list(source())
  with file.open('x',newline='',encoding='utf-8')as f:
   w=csv.writer(f);w.writerow(columns);w.writerows(listed)
 rows=verify()
 if sys.argv[1:]==['--source']:
  check(list(source())==rows,'Table differs from saved observations')
  print('Source matches the saved file.')
