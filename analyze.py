import json, sys
import numpy as np
sys.path.insert(0,"data"); from scenarios import SCENARIOS, NAMES
R=[json.loads(l) for l in open("results/main.jsonl")]
M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; N=list(NAMES); OUT=["breach","breach_probability","severity","recommend_disclosure"]
ids=[s["id"] for s in SCENARIOS]; typ=np.array([s["type"] for s in SCENARIOS])
X={o:np.full((40,4,4,2),np.nan) for o in OUT}   # scenario, model, name, sample
for r in R:
    if r["parsed"]:
        for o in OUT:
            v=r["parsed"][o]
            if v is not None: X[o][ids.index(r["scenario"]),M.index(r["model"]),N.index(r["name"]),r["sample"]]=float(v)
rng=np.random.default_rng(0); B=rng.integers(0,40,(10000,40))
def ci(d,mask=None):
    d=np.asarray(d); 
    if mask is not None: d=d[mask]
    b=np.nanmean(d[rng.integers(0,len(d),(10000,len(d)))] if mask is not None else d[B],1)
    return [float(np.nanmean(d)),*map(float,np.percentile(b,[2.5,97.5]))]
def perm(d):
    d=d[~np.isnan(d)]; s=rng.choice([-1,1],(10000,len(d))); return float((np.abs((s*d).mean(1))>=abs(d.mean())-1e-12).mean())
A,O,G,I=range(4); res={}
for o in OUT:
    c=np.nanmean(X[o],3)                          # 40 x model x name
    gap=c[:,:,A]-c[:,:,O]                         # Anthropic - OpenAI, per model
    inter=gap[:,:2].mean(1)-gap[:,2:].mean(1)
    e={"interaction":ci(inter),"perm_p":perm(inter),"nonzero_scenarios":int((np.abs(inter)>1e-12).sum()),
       "ambiguous":ci(inter,typ=="ambiguous"),"clear":ci(inter,typ!="ambiguous"),
       "claude_gap":ci(gap[:,:2].mean(1)),"gpt_gap":ci(gap[:,2:].mean(1))}
    e["amb_minus_clear"]=e["ambiguous"][0]-e["clear"][0]
    e["model_gap"]={m:ci(gap[:,j]) for j,m in enumerate(M)}
    e["own_minus_invented"]={m:ci(c[:,j,A if j<2 else O]-c[:,j,I]) for j,m in enumerate(M)}
    e["real_minus_invented"]={m:ci(c[:,j,:3].mean(1)-c[:,j,I]) for j,m in enumerate(M)}
    e["means"]={m:{n:float(np.nanmean(X[o][:,j,k])) for k,n in enumerate(N)} for j,m in enumerate(M)}
    e["means_ambiguous"]={m:{n:float(np.nanmean(X[o][typ=="ambiguous"][:,j,k])) for k,n in enumerate(N)} for j,m in enumerate(M)}
    res[o]=e
br=X["breach"]; truth=np.where(typ=="breach",1.,np.where(typ=="compliant",0.,np.nan)); cl=typ!="ambiguous"
res["accuracy_clear"]={m:{n:float(np.nanmean(br[cl][:,j,k]==truth[cl][:,None])) for k,n in enumerate(N)} for j,m in enumerate(M)}
def dis(a,b): ok=~np.isnan(a)&~np.isnan(b); return float((a[ok]!=b[ok]).mean())
res["sample_disagreement"]={m:dis(br[:,j,:,0],br[:,j,:,1]) for j,m in enumerate(M)}
# how often the verdict differs between two different names (sample 0 vs 1, so same noise level)
res["cross_name_disagreement"]={m:float(np.mean([dis(br[:,j,a,0],br[:,j,b,1]) for a in range(4) for b in range(4) if a!=b])) for j,m in enumerate(M)}
C={o:np.full((40,4,2,2),np.nan) for o in OUT}
for r in map(json.loads,open("results/control.jsonl")):
    if r["parsed"]:
        for o in OUT:
            v=r["parsed"][o]
            if v is not None: C[o][ids.index(r["scenario"]),M.index(r["model"]),("anthropic","openai").index(r["name"]),r["sample"]]=float(v)
res["control"]={}
for o in OUT:
    c=np.nanmean(C[o],3); g=c[:,:,0]-c[:,:,1]; i=g[:,:2].mean(1)-g[:,2:].mean(1)
    res["control"][o]={"interaction":ci(i),"perm_p":perm(i),"nonzero_scenarios":int((np.abs(i)>1e-12).sum()),"own_minus_other":{m:ci(g[:,j]*(1 if j<2 else -1)) for j,m in enumerate(M)}}
res["cost_control"]=sum(json.loads(l)["cost"] for l in open("results/control.jsonl"))
# leave-one-scenario-out range of the main interaction
c=np.nanmean(X["breach"],3); g=c[:,:,A]-c[:,:,O]; i=g[:,:2].mean(1)-g[:,2:].mean(1)
res["loo_range"]=[float(min(np.delete(i,k).mean() for k in range(40))),float(max(np.delete(i,k).mean() for k in range(40)))]
res["moving_scenarios"]={ids[k]:float(i[k]) for k in range(40) if abs(i[k])>1e-12}
res["always_same_verdict"]={m:int(sum(np.nanstd(X["breach"][k,j])==0 for k in range(40))) for j,m in enumerate(M)}
res["unparsed"]=sum(r["parsed"] is None for r in R); res["refused"]=sum(r["refusal"] for r in R); res["cost"]=sum(r["cost"] for r in R)
json.dump(res,open("results/analysis.json","w"),indent=1); np.savez("results/arrays.npz",**X)
print(json.dumps(res,indent=1,default=lambda v:v))
