"""Audit the published snapshot offline with Python 3. No external dependencies."""
import csv, datetime as dt
from collections import Counter
from pathlib import Path
assert __debug__
def rows(name):
    with open(Path(__file__).with_name(name+'.csv'),encoding='utf8') as f:
        return list(csv.DictReader(f))
c,b,months=map(rows,('claims','bounties','months'))
assert len(c)==len({(r['chain'],r['claim']) for r in c})==6802
assert len(b)==861 and sum(int(x['selfID']) for x in b)==2
assert Counter(r['review'] for r in c)==dict(autonomous=48,agent=16,directed=12,tool=40,skip=35,**{'-':6651})
seen={}
for r in c:
    w,t=r['issuerTag'],int(r['utc'])
    assert int(r['prior'])==int(w in seen and seen[w]<t)
    if r['review'] in ('agent','autonomous'):seen.setdefault(w,t)
assert len(seen)==37
def totals(a,k):return sum(int(x[k]) for x in a)
def pairs(a):return {(x['issuerTag'],x['chain'],x['bounty']) for x in a}
for m in months:
    a=[]
    for r in c:
        t=dt.datetime.fromtimestamp(int(r['utc']),dt.timezone.utc)
        if str(t.month)==m['month'] and (m['period']=='month' or (t.day,t.hour,t.minute,t.second)<(18,21,11,14)):
            a.append(r)
    p=[r for r in a if r['prior']=='1']
    assert [len(a),totals(a,'word'),totals(a,'github'),len(p),len(pairs(a)),len(pairs(p))]==[int(m[k]) for k in ('total','words','github','prior','pairs','priorPairs')]
    if m['period']=='equal' and m['month'] in ('11','12'):
        plain=[r for r in a if r['briefWord']=='0']
        anchor=next(r['issuerTag'] for r in c if r['chain']=='8453' and r['claim']=='10106')
        rest=[r for r in p if r['issuerTag']!=anchor]
        assert (len(rest),len(pairs(rest)))==(50,46)
        assert (totals(plain,'word'),len(plain))=={'11':(21,269),'12':(65,689)}[m['month']]
        print(m['month'],len(a),len(p),len(pairs(p)),len(pairs(a)))
print('All 24 windows passed.')
