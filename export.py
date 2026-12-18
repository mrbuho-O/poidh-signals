from analyze import *
import csv,hashlib
b,c,f=load()
def write(name,rows):
 with open(P/name,'w',encoding='utf8',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
 print(name,hashlib.sha256((P/name).read_bytes()).hexdigest())
def window(x):
 return x['ts']%86400+(int(x['day'][8:])-1)*86400 < end%86400+17*86400
def jobword(x):return bool(broad.search(txt(x['job'])))
def build(a,lo,hi):
 s=summary(a)
 post=[x for x in b.values() if lo<=x['createdAt']<hi]
 s.update(opened=len(post),keyBrief=sum(bool(broad.search(txt(x))) for x in post),postedAfter=sum(f.get(x['issuer'],end)<x['createdAt'] for x in post))
 s.update(top=max(Counter(x['issuer'] for x in a if x['prior']).values(),default=0),prompted=sum(jobword(x) for x in a),echo=sum(x['topic'] and jobword(x) for x in a),early=sum(x['prior'] and x['ts']-x['job']['createdAt']<3600 for x in a))
 return s
c.sort(key=lambda x:(x['ts'],key(x)))
assert len(c)==6802 and all(x['ts']>=x['job']['createdAt'] for x in c)
anchor=next(x['issuer'] for x in c if key(x)==(8453,10106))
def anonymize(w):return hashlib.sha256(w.lower().encode()).hexdigest()[:12]
assert len({anonymize(x['issuer']) for x in c})==len({x['issuer'] for x in c})
write('claims.csv',[dict(utc=x['ts'],chain=x['chainId'],claim=x['id'],bounty=x['bountyId'],issuerTag=anonymize(x['issuer']),word=int(x['topic']),github=int(x['code']),briefWord=int(jobword(x)),review=x['label'],prior=int(x['prior']),acceptedSnapshot=int(x['accepted']),seconds=x['ts']-x['job']['createdAt']) for x in c])
write('bounties.csv',[dict(utc=x['createdAt'],chain=x['chainId'],bounty=x['id'],word=int(bool(broad.search(txt(x)))),prior=int(f.get(x['issuer'],end)<x['createdAt']),selfID=int(bool(re.search(r'(?i)\bi am an? (?:ai |autonomous )*agent\b',txt(x))))) for x in sorted(b.values(),key=lambda x:(x['createdAt'],key(x))) if start<=x['createdAt']<end])
monthly=[]
for m in range(1,13):
 lo=int(dt.datetime(2026,m,1,tzinfo=dt.timezone.utc).timestamp())
 hi=int(dt.datetime(2026,m+1,1,tzinfo=dt.timezone.utc).timestamp()) if m<12 else end
 for cut in ['month','equal']:
  cap=hi if cut=='month' else lo+17*86400+end%86400
  a=[x for x in c if lo<=x['ts']<cap]
  s=build(a,lo,cap)
  s['anchor']=sum(x['prior'] and x['issuer']==anchor for x in a)
  s['pairs']=len({(x['issuer'],key(x['job'])) for x in a})
  s['priorPairs']=len({(x['issuer'],key(x['job'])) for x in a if x['prior']})
  monthly.append(dict(month=m,period=cut,**s))
  if cut=='equal' and m>=11:print(m,s)
write('months.csv',monthly)
overall=build(c,start,end)
print(overall)
print('direct sources',[(x['chainId'],x['bountyId']) for x in c if x['id']==10106])
for chain in (1,8453,42161):
 print(chain,[summary([x for x in c if x['chainId']==chain])[v] for v in ['total','words','github','prior','disclosed']])
print('baseline',[(x['ts'],x['day']) for x in c if x['day'].startswith('2026-11')][498])
