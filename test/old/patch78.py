import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= Oscar: only the ones that matter
i=s.index("const QS=[");j=s.index("const snip=()=>",i);Q=s[i:j]
keep=[l for l in Q.split("\n") if any(k in l for k in ("{k:'dig'","{k:'hand'","You ever hear of a rougarou?","What do you do at night?"))]
assert len(keep)==4
keep=[l.rstrip().rstrip(";").rstrip("]").rstrip(",") if l.rstrip().endswith("];") else l.rstrip().rstrip(",") for l in keep]
keep=[l if l.endswith("]}") else l+"]}" if l.endswith("'") else l for l in keep]
s=s[:i]+"const QS=[\n"+",\n".join(keep)+"];\n"+s[j:]
r("done=n>=2||S.hc||Object.keys(S.q).length>2;","done=n>=1||S.hc;")
i=s.index("if((q.k==='letter'||n===3)&&!S.mr){");j=s.index("save()}",i)
s=s[:i]+s[j:]
r("if(q.k==='letter'){osc.hold=null;osc.aR=null;S.quiet=1;await wait(.8)}","")
r("n>4?'You had a good long talk.","n>1?'You had a good long talk.")
open(p,'w').write(s)
