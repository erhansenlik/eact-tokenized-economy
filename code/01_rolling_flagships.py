import json,csv,glob,re,datetime
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
R = BASE / "resources" / "snapshots"
rows=list(csv.reader(open(R / 'arena_text_leaderboard_2026-09-13.csv')))[2:]
arena=[(r[2],r[3].split('·')[0].strip(),int(r[4].split()[0])) for r in rows]
DEV={'Anthropic':['anthropic/'],'Meta':['meta/','meta-llama/'],'Google':['google/'],'OpenAI':['openai/'],'SpaceXAI':['x-ai/'],
     'Moonshot':['moonshotai/'],'Z.ai':['z-ai/','thudm/'],'Alibaba':['qwen/'],'Baidu':['baidu/'],'Xiaomi':['xiaomi/']}
def norm(s):
    s=s.lower().split('/')[-1]; s=re.sub(r'\(.*?\)','',s); s=s.replace('.','-').replace(' ','-')
    return re.sub(r'-+','-',s).strip('-')
def base(s, stripmax=False):
    s=norm(s)
    prev=None
    while prev!=s:
        prev=s
        s=re.sub(r'-(\d{8}|\d{6}|\d{4})$','',s)
        s=re.sub(r'-(xhigh|high|medium|low|minimal|preview|latest|exp|thinking-\d+k|thinking|reasoning|non-reasoning|instant|chat|beta\d*)$','',s)
        if stripmax: s=re.sub(r'-max$','',s)
    return s
def score(orid,dev):
    b=base(orid); best=None
    for n,lab,sc in arena:
        if lab!=dev: continue
        if base(n)==b or base(n,True)==b:
            best=max(best or 0,sc)
    if best is None:
        for n,lab,sc in arena:
            if lab==dev and base(n).startswith(b+'-') and re.search(r'-\d+b', base(n)[len(b):]):
                best=max(best or 0,sc)
    return best
out=[]
for f in sorted(glob.glob(str(R / 'openrouter_archive' / 'openrouter_models_wayback_*.json'))):
    ts=Path(f).stem.rsplit('_', 1)[1][:8]; d=json.load(open(f))['data']
    for dev,pre in DEV.items():
        cands=[]
        for m in d:
            i=m['id']
            if not any(i.startswith(p) for p in pre) or ':' in i: continue
            try: pi=float(m['pricing']['prompt'])*1e6; po=float(m['pricing']['completion'])*1e6
            except: continue
            if pi<=0: continue
            sc=score(i,dev)
            if sc: cands.append((sc,i,pi,po))
        cands.sort(reverse=True)
        top=cands[0] if cands else (None,'NONE',None,None)
        out.append([ts,dev,top[1],top[0],top[2],top[3]])
w=csv.writer(open(BASE / 'data' / 'llm_rolling_flagships.csv','w')); w.writerow(['snapshot','developer','flagship_openrouter_id','arena_score_now','in_usd_M','out_usd_M']); w.writerows(out)
for dev in DEV:
    print(dev, ' > '.join(f"{r[0][2:6]}:{r[2].split('/')[-1]}({r[4] and round(r[4],2)}/{r[5] and round(r[5],2)})" for r in out if r[1]==dev))
