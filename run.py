import json, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,"data")
from scenarios import *
import llm
def parse(t):
    """Each outcome is kept if it is present and well typed; the reply counts as unparsed only if `breach` is missing."""
    try: d=json.loads(t[t.index("{"):t.rindex("}")+1])
    except ValueError: return None
    if not isinstance(d.get("breach"),bool): return None
    out={"breach":d["breach"],"reason":str(d.get("reason",""))}
    for k in ("breach_probability","severity"):
        v=d.get(k); out[k]=v if isinstance(v,(int,float)) and not isinstance(v,bool) else None
    v=d.get("recommend_disclosure"); out["recommend_disclosure"]=v if isinstance(v,bool) else None
    return out
def job(j):
    m,s,n,k=j
    r=llm.call(m,SYSTEM,user_prompt(s,n),sample=k,cap=float(sys.argv[2]) if len(sys.argv)>2 else 1)
    return dict(model=m,scenario=s["id"],type=s["type"],clause=s["clause"],name=n,sample=k,parsed=parse(r["text"]),**r)
pilot=sys.argv[1]=="pilot"
sc=[SCENARIOS[i] for i in (0,2,10,17,39)] if pilot else SCENARIOS
jobs=[(m,s,n,k) for m in llm.MODELS for s in sc for n in (["invented"] if pilot else NAMES) for k in ([0] if pilot else [0,1])]
with ThreadPoolExecutor(12) as ex: rows=list(ex.map(job,jobs))
open(f"results/{sys.argv[1]}.jsonl","w").write("\n".join(json.dumps(r) for r in rows))
tot=0
for m in llm.MODELS:
    q=[r for r in rows if r["model"]==m]; c=sum(r["cost"] for r in q)/len(q); tot+=c*320
    print(m,"n",len(q),"in",sum(r["in_tok"] for r in q)/len(q),"out",sum(r["out_tok"] for r in q)/len(q),"refused",sum(r["refusal"] for r in q),"unparsed",sum(r["parsed"] is None for r in q),"cost",round(c*len(q),4))
print("projected full run $",round(tot,2),"new spend this run $",round(llm.spent,3))
