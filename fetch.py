import time,json,pathlib,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
P=pathlib.Path(__file__).resolve().parent
cache=P/'raw'
cache.mkdir(exist_ok=True)
def pages(k):
 rows=[]
 for offset in range(0,100000,100):
  f=cache/f'{k}-{offset}.json'
  if not f.exists():
   u=f'https://indexer.poidh.xyz/api/v1/{k}?limit=100&offset={offset}'
   for delay in (.35,3,15,45):
    time.sleep(delay)
    try:
     with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'poidh-research/1.0'}),timeout=30) as r:x=json.load(r)
     assert type(x)==list
     break
    except Exception as e:print(k,offset,type(e).__name__,getattr(e,'code',None),flush=True)
   else:raise RuntimeError(k)
   f.write_text(json.dumps(x))
  x=json.loads(f.read_text())
  rows+=x
  if len(x)<100:break
 print(k,len(rows),flush=True)
 return rows
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(pages,['claims','bounties','transactions']))
