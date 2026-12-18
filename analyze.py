import re,json,datetime as dt
from collections import Counter
from fetch import pages,P
start=1767225600
end=1797628274
terms=r'agent|agents|AI agent|autonomous|bot|Muse|GPT|ChatGPT|x402|clawd|openclaw|eliza|MCP|a2a|zerebro|langchain|crewai|autogen|AI-powered|agentic'
broad=re.compile(r'\b(?:'+terms+r')\b',re.I)
def txt(x):return (x['title']+' '+x['description']).strip()
def key(x):return (x['chainId'],x['id'])
def date(ts):return dt.datetime.fromtimestamp(ts,dt.timezone.utc).isoformat()[:10]
def read():
 b={key(x):x for x in pages('bounties')}
 c={key(x):x for x in pages('claims')}
 events=pages('transactions')
 t={}
 for x in events:
  k=(x['chainId'],x['claimId'])
  if x['timestamp']>=end:continue
  if x['action']=='claim created':
   assert k not in t
   t[k]=x['timestamp']
 print('events without claim',len(t.keys()-c.keys()),'claims without event',len(c.keys()-t.keys()))
 for k,x in c.items():
  if k not in t:continue
  x['ts']=t[k]
  x['accepted']=x['isAccepted']
  x['day']=date(t[k])
  x['topic']=bool(broad.search(txt(x)))
  x['code']='github.com' in (x['url']+x['description']).lower()
  x['job']=b[x['chainId'],x['bountyId']]
 return b,[v for v in c.values() if start<=v.get('ts',0)<end]
decl=r"(?i)\b(?:i(?: am|[']m)|as|submitted by|built by|created by|posted by|from) (?:an? |the )?(?:autonomous |independent |ai |coding |software |onchain |crypto |openclaw |claude ){0,3}(?:ai )?(?:agent|bot)\b|\b(?:my agent|what the agent did|i am vireo|autonomously|no human (?:input|intervention)|human (?:operator|owner)|i used (?:ai|chatgpt|claude|codex)|with (?:help from )?(?:chatgpt|claude|codex)|ai.assisted)\b"
# Manually reviewed IDs within the disclosure screen. Others stay unclassified.
auto={1:[279,280,281,282,283,284,286,310,311],42161:[1070,1148,1149],8453:[7523,7729,7825,7826,7827,7829,7949,8102,8310,8338,8402,8403,8436,8437,8438,8440,8441,8442,8443,8444,8446,8503,8956,8987,8988,8990,8999,9360,9451,9459,9501,9563,9918,10106,9172,10196]}
agent={8453:[7518,8958,8975,8994,9178,9472,9602,9862,10257,10357,10834,10840,10871,10874,10875,10920]}
mixed={1:[184],8453:[8953,8954,9078,9143,9191,9926,9932,9939,10064,10088,10089]}
def classify(x):
 s=txt(x)
 if not re.search(decl,s.replace(chr(8217),"'")):return '-'
 for name,m in [('autonomous',auto),('agent',agent),('directed',mixed)]:
  if x['id'] in m.get(x['chainId'],[]):return name
 if re.search(r'(?i)\bai.assisted\b',s) or key(x) in [(8453,5621),(8453,8820),(42161,1041),(1,201)]:return 'tool'
 return 'skip'
def summary(a):
 wallets={x['issuer'] for x in a}
 jobs={key(x['job']) for x in a}
 hits=[x for x in a if x['topic']]
 codes=[x for x in a if x['code']]
 n=[x for x in a if x['label'] in ('autonomous','agent')]
 h=[x for x in a if x['prior']]
 return dict(total=len(a),words=len(hits),github=len(codes),both=sum(x['code'] for x in hits),authors=len(wallets),jobs=len(jobs),tagged=len({key(x['job']) for x in hits}),coded=len({key(x['job']) for x in codes}),disclosed=len(n),distinct=len({x['issuer'] for x in n}),auto=sum(x['label']=='autonomous' for x in n),mixed=sum(x['label']=='directed' for x in a),tool=sum(x['label']=='tool' for x in a),prior=len(h),quiet=sum(not x['topic'] for x in h),returning=len({x['issuer'] for x in h}),accepted=sum(x['accepted'] for x in a),priorWins=sum(x['accepted'] for x in h),directWins=sum(x['accepted'] for x in n),quick=sum(x['ts']-x['job']['createdAt']<3600 for x in a))
def load():
 b,c=read()
 first={}
 for x in sorted(c,key=lambda x:x['ts']):
  x['label']=classify(x)
  x['prior']=first.get(x['issuer'],end)<x['ts']
  if x['label'] in ('autonomous','agent'):first.setdefault(x['issuer'],x['ts'])
 return b,c,first
if __name__=='__main__':
 b,c,f=load()
 for a in [c,[x for x in c if x['day'][5:7]=='11'],[x for x in c if x['day'][5:7]=='12']]:
  print(list(summary(a).values()))
  print(Counter(x['label'] for x in a),Counter(x['issuer'] for x in a if x['prior']).most_common(1)[0][1])

