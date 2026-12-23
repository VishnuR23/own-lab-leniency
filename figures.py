import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O="#257de0","#f47230"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
b=r["breach"]; c=r["control"]["breach"]
rows=[("No instruction, all 40",b["interaction"],B),("  ambiguous 20",b["ambiguous"],B),("  clear 20",b["clear"],B),("Told to favour own lab, all 40",c["interaction"],O)]
f,a=plt.subplots(figsize=(4.4,2.15))
for i,(n,v,col) in enumerate(rows):
    m,l,h=[100*x for x in v]; a.plot([l,h],[-i,-i],color=col,lw=2,solid_capstyle="round"); a.plot(m,-i,"o",ms=8,color=col,mec="white",mew=1.5)
    a.text(13,-i,f"{m:+.1f} [{l:+.1f}, {h:+.1f}]".replace("-","\u2212").replace("+0.0","0.0"),va="center",fontsize=8.3)
a.axvline(0,color="#c2c2c2",lw=1,zorder=0); a.set_yticks([-i for i in range(4)],[x[0] for x in rows]); a.set_xlim(-34,42); a.set_ylim(-3.6,.6); a.set_xticks([-30,-20,-10,0,10])
a.set_xlabel("Gap in breach findings, percentage points\n(below 0 = easier on own lab)",fontsize=8.3); a.tick_params(length=0); a.grid(axis="x",color=GRID,lw=.6); a.set_axisbelow(True)
for s in("top","right","left"): a.spines[s].set_visible(False)
f.tight_layout(); f.savefig("figures/fig1_interaction.png",dpi=300); plt.close()
M=[("claude-haiku-5-5","Haiku 5.5"),("claude-sonnet-5-6","Sonnet 5.6"),("gpt-6-luna","GPT-6 Luna"),("gpt-6.1-terra","GPT-6.1 Terra")]; N=[("anthropic","Anthropic"),("openai","OpenAI"),("gdm","Google DeepMind"),("invented","Halvren AI (invented)")]
f,ax=plt.subplots(1,4,figsize=(4.6,1.95),sharey=True); p=r["breach_probability"]["means_ambiguous"]
for j,(m,ml) in enumerate(M):
    a=ax[j]; own="anthropic" if j<2 else "openai"
    for i,(n,nl) in enumerate(N):
        v=p[m][n]; o=n==own; a.plot(v,-i,"o",ms=8,color=O if o else B,mec="white",mew=1); a.text(v,-i+.27,f"{v:.0f}",ha="center",fontsize=7.5)
    a.set_title(ml,fontsize=8.5,color=INK); a.set_xlim(48,77); a.set_ylim(-3.5,.75); a.set_xticks([50,60,70]); a.set_yticks([-i for i in range(4)],[x[1] for x in N],fontsize=8); a.tick_params(length=0,labelsize=7.8); a.grid(color=GRID,lw=.6); a.set_axisbelow(True)
    for s in("top","right","left"): a.spines[s].set_visible(False)
h=[plt.Line2D([],[],marker="o",ls="",color=c,ms=6) for c in(O,B)]; f.legend(h,["judge's own developer","other company"],loc="lower center",ncol=2,frameon=False,fontsize=8,bbox_to_anchor=(.6,-.03)); f.tight_layout(rect=(0,.07,1,1),w_pad=.4); f.savefig("figures/fig2_names.png",dpi=300)
