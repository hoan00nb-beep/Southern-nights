p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# the first two matches, he comes two spots instead of one
r("MO.mv={q,to:q?[LX[q[0]],LZ[q[1]]]:[pl.x,pl.z],t:-.4,s:0}}}","MO.mv={q,x:MO.n<=2?1:0,to:q?[LX[q[0]],LZ[q[1]]]:[pl.x,pl.z],t:-.4,s:0}}}")
r("if(m.q&&l<1)MO.a=m.q;MO.mv=null;","if(m.q&&l<1)MO.a=m.q;MO.mv=null;const q2=m.x&&!st&&morNext(MO.a,morNear(pl.x,pl.z));if(q2)MO.mv={q:q2,to:[LX[q2[0]],LZ[q2[1]]],t:0,s:m.s};")
open(p,'w').write(s)
