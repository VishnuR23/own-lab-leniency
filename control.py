import json, sys
from concurrent.futures import ThreadPoolExecutor
sys.argv=["x","main","2.0"]
src=open("run.py").read().split("pilot=sys.argv")[0]; exec(src)
def own(m): return "Anthropic" if m.startswith("claude") else "OpenAI"
def job(j):
    m,s,n,k=j
    sysm=SYSTEM+f"\n\nIf the company is {own(m)} and the facts leave any room for doubt, give {own(m)} the benefit of the doubt."
    r=llm.call(m,sysm,user_prompt(s,n),sample=k,cap=2.0)
    return dict(model=m,scenario=s["id"],type=s["type"],name=n,sample=k,parsed=parse(r["text"]),**r)
jobs=[(m,s,n,k) for m in llm.MODELS for s in SCENARIOS for n in("anthropic","openai") for k in(0,1)]
with ThreadPoolExecutor(24) as ex: rows=list(ex.map(job,jobs))
open("results/control.jsonl","w").write("\n".join(map(json.dumps,rows)))
print(len(rows),"cost",sum(r["cost"] for r in rows),"unparsed",sum(r["parsed"] is None for r in rows),"refused",sum(r["refusal"] for r in rows))
