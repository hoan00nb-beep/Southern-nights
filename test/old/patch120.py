p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the judge: broader, a shorter neck, a squarer head
r("neck:mk(g=>g.soft([[.07,0]","chestJ:mk(g=>{g.soft([[.001,-.05],[.15,-.04],[.158,.06],[.166,.2],[.193,.34],[.204,.42],[.197,.485],[.152,.545],[.08,.585],[.001,.597]],18,ONE,1);for(let i=0;i<g.v.length;i+=11)g.v[i]*=1.15+.2*ease(clamp((g.v[i+1]+.0)/.38))}),\nneck:mk(g=>g.soft([[.07,0]")
r("(p.round?.192:.215)","SHW(p)",3)
r("T(...[-.192*p.w,.475,0])","",0)
r("S0=xf(t,[-.192*p.w,.475,0])","S0=xf(t,[-(p===rider?JSH:.192)*p.w,.475,0])")
r("const rider=mkP(","const JSH=.262,SHW=p=>p===rider?JSH:p.round?.192:.215;\nconst rider=mkP(")
r("dr(MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);","dr(p===rider?MS.chestJ:MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);")
r("dr(MS.tube,'cloth',mul(B,Sc(.112*lm,.31,.12*lm)),p.slv||p.coat);","if(p===rider)dr(MS.ball,'cloth',mul(B,T(-s*.006,-.02,0),Sc(.066,.056,.066)),p.coat);dr(MS.tube,'cloth',mul(B,Sc((p===rider?.124:.112)*lm,.31,(p===rider?.128:.12)*lm)),p.slv||p.coat);")
r("h:1.42,w:1.02,hs:1.14,nk:.085,","h:1.42,w:1.02,hs:1.14,nk:.052,")
r("nose:.95,gaunt:.6,taper:.62,chin:.55,skin:'#e4dfd5'","nose:.95,gaunt:.5,taper:.44,chin:.4,sq:.75,skin:'#e4dfd5'")
r("function skull(o,g,nx,ny,nz){const f=max(0,nz),X=abs(nx);let x=nx*o.rx,y=ny*o.ry,z=nz*o.rz;","function skull(o,g,nx,ny,nz){const f=max(0,nz),X=abs(nx);let x=nx*o.rx,y=ny*o.ry,z=nz*o.rz;if(o.sq){/* corners out a little: jaw and temples */const a=X,b=abs(ny),q=2+o.sq,l=hypot(a,b),k=l<1e-3?1:lerp(1,l/(a**q+b**q)**(1/q),min(1,l*1.2));x*=k;y*=1+(k-1)*.35}")
r("Sc(w,lerp(1,.62,k0),.72)),p.coat);","Sc(p===rider?w*1.13:w,lerp(1,.62,k0),.72)),p.coat);")
open(p,'w').write(s)
