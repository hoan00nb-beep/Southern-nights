import json
p='/home/claude/game/index.html'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
BLUE=json.load(open('/home/claude/bp/blue.json'))
# ---------- the blueprints. Every length is in real inches, every color is a hex. The people are built from these numbers ----------
rep("const mkP=o=>","""/* ============ blueprints: inches off the floor plan, and hex colors. Nobody's body is written down anywhere else ============ */
const BLUE="""+json.dumps(BLUE,separators=(',',':'),ensure_ascii=False)+""";
const INCH=39.3701,hexC=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)/255),FRM={broad:.262,slim:.192,square:.215},
/* a blueprint turned into the numbers a body is posed with */
BPX=(id,f)=>{const b=BLUE[id],j=b.joints,h=j.hip/33.8583,o={bp:b,h,w:j.shoulders/(2*FRM[b.frame]*h*INCH),limb:j.sleeve/(.112*h*INCH),hat:b.hat};if(f)o.hs=j.head/(2*f.ry*h*INCH);for(const k in b.paint)o[k]=hexC(b.paint[k]);if(b.wear.length)o.acc=b.wear.map(([n,c])=>[n,hexC(c)]);return o};
/* a cloth sheet, laid out in rows and columns, with the light worked out from its own shape */
function loft(g,P,uv,col){const n=P.length,m=P[0].length,N=(j,i)=>norm(cross(sub(P[j][min(m-1,i+1)],P[j][max(0,i-1)]),sub(P[min(n-1,j+1)][i],P[max(0,j-1)][i])));for(let j=0;j<n-1;j++)for(let i=0;i<m-1;i++)for(const[a,b]of[[0,0],[0,1],[1,1],[0,0],[1,1],[1,0]])g.v.push(...P[j+a][i+b],...N(j+a,i+b),...uv(j+a,i+b),...(col?col(j+a,i+b):ONE))}
/* the coat's surface. rows: height, half width, front, back, how far it's open at the front in degrees */
const coatAt=C=>{const R=C.rows,L=v=>v/C.k,at_=y=>{let i=0;while(i<R.length-2&&y<R[i+1][0])i++;const a=R[i],b=R[i+1],u=clamp((a[0]-y)/(a[0]-b[0]));return a.map((v,j)=>lerp(v,b[j],u))};return{at:at_,pt:(y,a,o=0,k=1)=>{const q=at_(y),c=cos(a),x=q[1]*k*sin(a),z=(c>0?q[2]:q[3])*k*c-C.set,l=hypot(sin(a)/q[1],c/(c>0?q[2]:q[3]))||1;return[L(x+o*sin(a)/q[1]/l),L(y),L(z+o*c/(c>0?q[2]:q[3])/l)]},open:y=>at_(y)[4]*PI/180}};
function coatMesh(C){const S_=coatAt(C),R=C.rows,L=C.lapel;return mk(g=>{const n=C.cols,ys=R.map(r=>r[0]);
loft(g,ys.map(y=>{const o=S_.open(y);return Array.from({length:n+1},(_,i)=>S_.pt(y,lerp(o,2*PI-o,i/n)))}),(j,i)=>[i/n*3.2,ys[j]/C.k*2],(j,i)=>{const e=i===0||i===n?.72:1,h=j===ys.length-1?.6:1;return[e*h,e*h,e*h]});
/* lapels: folded back off the edge, widest at the notch */
for(const s of[-1,1])loft(g,L.map(([y,w])=>[0,.34,.7,1].map((u,i)=>{const o=S_.open(y),r=S_.at(y)[1];return S_.pt(y,s*(o+w*u/r),[.15,.75,.8,.45][i]*min(1,w/2.4))})),(j,i)=>[i*.2,L[j][0]/C.k*2],(j,i)=>{const e=(i===3?.8:1)*C.lapelTone;return[e,e,e]});
/* the collar goes round the back of his neck and comes down to meet them */
const m=24,a0=S_.open(C.collar[0])*1.12,cy=a=>{const u=clamp((min(a,2*PI-a)-a0)/.95);return lerp(C.collar[0],C.collar[1],ease(u))};loft(g,[[.9,.35,.15],[.94,C.collar[2],.3],[1,-C.collar[3]*.45,.95],[1,-C.collar[3],.55]].map(([k,dy,o])=>Array.from({length:m+1},(_,i)=>{const a=lerp(a0,2*PI-a0,i/m),y=cy(a);return S_.pt(y+dy,a,o,k)})),(j,i)=>[i/m*3,j*.12],(j)=>{const e=(j===3?.82:1)*C.lapelTone;return[e,e,e]})})}
const vestMesh=C=>{const S_=coatAt(C),V=C.vest,ys=C.rows.map(r=>r[0]).filter(y=>y<=V[0]&&y>=V[1]);ys.unshift(V[0]);return mk(g=>loft(g,ys.map(y=>{const o=S_.open(y)*1.25+.3;return Array.from({length:9},(_,i)=>S_.pt(y,lerp(-o,o,i/8),0,V[2]))}),(j,i)=>[i*.12,ys[j]/C.k*2],(j,i)=>i===4?[.8,.8,.8]:ONE))};
const CTM={};function coatOf(p){const b=p.bp;if(!b||!b.coat)return null;const k=b.id;return CTM[k]||(CTM[k]=(C=>{C.k=INCH*b.joints.hip/33.8583;return{C,S:coatAt(C),m:coatMesh(C),v:vestMesh(C)}})(b.coat))}
/* the skirt of the coat is one piece of cloth. The waist goes with his body and each side of the hem goes with a leg */
const SKQ=gl.createBuffer(),SKR={},SKT=new Float32Array(12*41*11);
/* the cloth goes round his legs, wherever they've swung to. Each ring is pushed out past any leg inside it */
function skirtOver(p,P,r){const h2=r[0]*r[0]+r[1]*r[1]+r[2]*r[2],lo=v=>{const d=[v[0]-r[12],v[1]-r[13],v[2]-r[14]];return[0,1,2].map(i=>(d[0]*r[i*4]+d[1]*r[i*4+1]+d[2]*r[i*4+2])/h2)},G=p._lg.map(g=>g.map(lo));for(let j=1;j<P.length;j++){const Q=P[j].map(lo),n=Q.length;let cx=0,cz=0,my=0;for(const q of Q){cx+=q[0]/n;cz+=q[2]/n;my+=q[1]/n}
const D=[];for(const[a,b,c]of G){const[A,B,ra,rb]=my>b[1]?[a,b,.097,.084]:[b,c,.084,.108],u=clamp((A[1]-my)/max(.01,A[1]-B[1]));D.push([lerp(A[0],B[0],u)-cx,lerp(A[2],B[2],u)-cz,lerp(ra,rb,u)+.014])}const ey=Q.map((q,i)=>{const x=q[0]-cx,z=q[2]-cz,l=hypot(x,z)||1,X=x/l,Z=z/l;let m=l;for(const[a,b,R]of D){const f=a*X+b*Z,s=a*Z-b*X,w=R*1.9;if(f>0&&abs(s)<w){const e=f+(abs(s)<R?Math.sqrt(R*R-s*s):0),k=abs(s)<R?1:1-(abs(s)-R)/(w-R);m=max(m,lerp(l,e,k*k*(3-2*k)))}}return m/l});
Q.forEach((q,i)=>{const k=ey[i];if(k>1.001)P[j][i]=xf(r,[cx+(q[0]-cx)*k,q[1],cz+(q[2]-cz)*k])})}}
function skirtDraw(p,t,ML,MR,dr,r_){const o=coatOf(p),C=o.C,R=C.skirt,n=C.cols+6,rows=R.length,L=1/C.k,P=[];for(let j=0;j<rows;j++){const[y,w,f,b]=R[j],kt=ease(clamp(-y/C.waistGive)),row=[];for(let i=0;i<=n;i++){const u=i/n,a=lerp(-.1,2*PI+.1,u),c=cos(a),lap=i<3?1.015:1,v=[w*L*sin(a)*lap,y*L,((c>0?f:b)*c*lap-C.set)*L],k=1-ease(clamp((u-.4)/.2)),A=xf(t,v),q=kt?xf(ML,v):A,z=kt?xf(MR,v):A;row.push([0,1,2].map(e=>lerp(A[e],lerp(q[e],z[e],k),kt)))}P.push(row)}
if(p._lg&&(p.J?p.J.k:0)<.35)skirtOver(p,P,r_);
let q=0;const F=SKT;for(let j=0;j<rows;j++)for(let i=0;i<=n;i++){const c=P[j][i],N=norm(cross(sub(P[j][min(n,i+1)],P[j][max(0,i-1)]),sub(P[min(rows-1,j+1)][i],P[max(0,j-1)][i]))),e=(i<2||i>n-2?.78:1)*(j===rows-1?.62:1)*(j===0?.72:1);F[q]=c[0];F[q+1]=c[1];F[q+2]=c[2];F[q+3]=N[0];F[q+4]=N[1];F[q+5]=N[2];F[q+6]=i/n*3.6;F[q+7]=R[j][0]*L*2;F[q+8]=F[q+9]=F[q+10]=e;q+=11}
const id=rows+'/'+n;if(!SKR[id]){const ix=[];for(let j=0;j<rows-1;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;ix.push(a,b,a+1,a+1,b,b+1)}const i=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);SKR[id]={i,b:SKQ,n:ix.length}}
gl.bindBuffer(gl.ARRAY_BUFFER,SKQ);gl.bufferData(gl.ARRAY_BUFFER,F.subarray(0,q),gl.DYNAMIC_DRAW);dr(SKR[id],'cloth',ID,p.coat)}
const mkP=o=>""")
import re
KEYS=set('h w hs limb coat slv pants shirt dress hatc shoes glove garter cuff bun mourn acc hat'.split())
def strip(lit,keep=()):
    """take the body numbers out of a person literal. They come off the blueprint now"""
    out=[];i=0;n=len(lit);items=[];d=0;st=0;q=None
    while i<n:
        c=lit[i]
        if q:
            if c=='\\':i+=1
            elif c==q:q=None
        elif c in "'`":q=c
        elif c in '([{':d+=1
        elif c in ')]}':d-=1
        elif c==',' and d==0:items.append(lit[st:i]);st=i+1
        i+=1
    items.append(lit[st:])
    return ','.join(x for x in items if not(re.match(r'\s*(\w+):',x) and re.match(r'\s*(\w+):',x).group(1) in KEYS and re.match(r'\s*(\w+):',x).group(1) not in keep))
def body(start,id,f,keep=(),extra=''):
    """start: text just before the literal's first key"""
    global s
    assert s.count(start)==1,(s.count(start),start);i=s.index(start)+len(start);d=1;j=i;q=None
    while d:
        c=s[j]
        if q:
            if c=='\\':j+=1
            elif c==q:q=None
        elif c in "'`":q=c
        elif c in '([{':d+=1
        elif c in ')]}':d-=1
        j+=1
    s=s[:i]+f"...BPX('{id}',{f}),"+extra+strip(s[i:j-1],keep)+s[j-1:]
body("const rider=mkP({",'judge','rfHead')
for a,b in[('dol','dolores'),('tul','tully'),('cor','corner'),('drk','hezekiah')]:body(a+":L({",b,'FC.'+a)
for nm,id,f in[('Abel Finch','abel','abel'),('Mrs. Pell','pell','pell'),('Cobb','cobb','cobb'),('Deputy Hale','hale','hale'),('Nobody','nobody','nob')]:
    a="{name:'"+nm+"',f:FC."+f
    assert s.count(a)==1,a
    s=s.replace(a,"{/*"+id+"*/name:'"+nm+"',f:FC."+f);body("{/*"+id+"*/",id,'FC.'+f)
body("const real=mkP({",'cabin','FC.blank');body("const rec=mkP({",'desk','undefined');body("const osc=mkP({",'oscar','FC.osc');body("const UT=mkP({",'undertaker','FC.und')
body("if(k)Object.assign(n,{",'emmett','FC.own')
rep("const DOCS={h:.95,w:.9,limb:.94,hs:1.13},DOCB={h:1.01,w:1.03,limb:1.04,hs:1.1},SLYS={h:1.19,w:1.26,limb:1.2,hs:1.06};","const DOCS=BPX('doctor',KF[0]),DOCB=BPX('doctor2',KF[0]),SLYS=BPX('sly',KF[1]);")
rep("pose:'stand',coat:[.55,.55,.5],acc:[['steth',[.12,.11,.12]]],shirt:[.42,.34,.26],ribbon:1,hat:null,","pose:'stand',ribbon:1,")
rep("pose:'sit',coat:PLUM,acc:[['kerch',[.86,.8,.66]],['chain',GOLD],['cigar',[.3,.17,.09]]],shirt:[.72,.5,.16],ribbon:0,hat:'hat',hatc:[.86,.76,.55],htilt","pose:'sit',ribbon:0,htilt")
body("Object.assign(m,{J:null,hide:0,x:1.25,z:.75,",'jack','FC.rip',extra='')
rep("REAL0={f:FC.blank,","REAL0={bp:BLUE.cabin,limb:1,f:FC.blank,")
# skirt
rep("if(p.skirt)dr(s>0?MS.tailP:MS.tailN,'cloth',mul(r,T(0,hip,0),RX(-lerp(wa*.62+.02*J.w,1.22,k0)),RZ(s*(.02+.02*J.w)),Sc(p===rider?w*1.13:w,lerp(1,.62,k0),.72)),p.coat)}","if(p.skirt){const M=mul(r,T(0,hip,0),RX(-lerp(wa*.62+.02*J.w,1.22,k0)),RZ(s*(.02+.02*J.w)),Sc(1,lerp(1,.62,k0),1));(p._lg=p._lg||[])[s<0?0:1]=[xf(A,[0,0,0]),xf(K,[0,0,0]),xf(K,[0,-.4,0])];if(s<0)p._sk=M;else skirtDraw(p,t,p._sk,M,dr,r)}}")
# chest
a=s.index("if(p.round){dr(p===rider?MS.chestJ:MS.chest,'cloth',mul(t,Sc(w,1,.64)),p.coat);");b=s.index("else if(p.fat){dr(MS.stout")
s=s[:a]+"""if(p.bp&&p.bp.coat){const o=coatOf(p),C=o.C,L=1/C.k;dr(o.m,'cloth',t,p.coat);dr(o.v,'cloth',t,p.shirt);for(const[y,x]of C.buttons){const q=o.S.pt(y,atan2(x,o.S.at(y)[2]),C.button*.16);dr(MS.ball,'white',mul(t,T(...q),Sc(C.button*L*.5,C.button*L*.5,C.button*L*.22)),C.btone||[.24,.2,.19],.03)}}
"""+s[b:]
a=s.index("if(p.ribbon){dr(MS.band");b=s.index("if(!(p.gape>.3)){if(p.round)")
s=s[:a]+"""if(p.ribbon){const o=coatOf(p),C=o.C,L=1/C.k,q=C.tie;dr(MS.band,'white',mul(t,T(0,.548,-.004)));const K=o.S.pt(q.y,0,q.out,C.vest[2]);dr(MS.cube,'cloth',mul(t,T(K[0],K[1],K[2]),Sc(q.knot*L)),q.c_);for(const e of[-1,1]){const E=o.S.pt(q.y-q.len*(e<0?1:.86),e*.2,q.out*.8,C.vest[2]),d=sub(E,K),l=hypot(...d),m=mul(t,T(K[0]+e*.006,K[1]+.004,K[2]),RZ(atan2(d[0],-d[1])+(calm?0:sin(tm*1.4+e)*.015)),RX(-atan2(d[2],hypot(d[0],d[1]))),Sc(q.w*L,l,q.w*L*.28));dr(MS.tube,'cloth',m,q.c_);const m2=mul(t,T(K[0],K[1],K[2]),RZ(e*1.15),RX(-.35),Sc(q.w*L*1.25,q.loop*L,q.w*L*.4));dr(MS.tube,'cloth',m2,q.c_)}}
"""+s[b:]
# the judge's own sleeve: turned back at the cuff
rep("P(E,-.19,.042,.0455,null,g);P(E,-.245,.0395,.0425,null,g);P(E,-.284,.04,.0425,null,g);","if(p.skirt){const cu=p===rider?[1.3,1.3,1.3]:[1.15,1.15,1.15];P(E,-.192,.0425,.0458,null,g);P(E,-.2,.0495,.053,null,cu);P(E,-.245,.0505,.054,null,cu);P(E,-.284,.0525,.056,null,cu)}else{P(E,-.19,.042,.0455,null,g);P(E,-.245,.0395,.0425,null,g);P(E,-.284,.04,.0425,null,g)}")
rep("parson:mk(g=>{const B=[[.001,.012],[.15,.012],[.25,.018],[.31,.03],[.318,.022],[.25,.004],[.001,0]];g.soft(B,18,ONE,2);g.soft([[.136,.005],[.134,.07],[.139,.14],[.134,.152],[.001,.146]],14,ONE,2);g.soft([[.139,.012],[.138,.044]],14,[2.1,1.95,1.7])}),","parson:0,")
rep("const rider=mkP({","""/* his hat, off the blueprint: the brim dips front and back */
{const H=BLUE.judge.hatCut,k=INCH*1.42*1.14*1.02,F=a=>a.map(([r,y])=>[r/k,y/k*1.02/.9]);MS.parson=mk(g=>{const n0=g.v.length;g.soft(F(H.brim),H.sides,ONE,2);for(let i=n0;i<g.v.length;i+=11){const x=g.v[i],z=g.v[i+2],r=hypot(x,z);if(r>.14)g.v[i+1]+=H.dip/k*(x*x-z*z)/(r*r)*((r-.14)/.178)**1.6}g.soft(F(H.crown),H.sides,ONE,2);g.soft(F(H.band),H.sides,H.bandTone)})}
const rider=mkP({""")
rep("const G0L","const G0L") if False else None
# ---------- light falls right on stretched shapes, and hands have wrists ----------
rep("N=mat3(M)*n;","N=mat3(M)*(n/vec3(dot(M[0].xyz,M[0].xyz),dot(M[1].xyz,M[1].xyz),dot(M[2].xyz,M[2].xyz)));")
rep("P=xf(bm,[sin(A)*r,y,cos(A)*r]),o=xf(bm,[0,0,0]);this.v.push(...P,...norm(sub(xf(bm,[sin(A)*u,v,cos(A)*u]),o)),","P=xf(bm,[sin(A)*r,y,cos(A)*r]),C0=[bm[0],bm[1],bm[2]],C1=[bm[4],bm[5],bm[6]],C2=[bm[8],bm[9],bm[10]],q0=cross(C1,C2),q1=cross(C2,C0),q2=cross(C0,C1),e0=sin(A)*u,e2=cos(A)*u;this.v.push(...P,...norm([0,1,2].map(w=>q0[w]*e0+q1[w]*v+q2[w]*e2)),")
rep("at(Sc(.0165,1,big?.034:.0365),()=>g.soft([[.001,.006],[.62,.002],[.95,-.022],[1.08,-.062],[.9,-.088],[.001,-.094]],8));","""/* palm: a wrist, a heel, wide across the knuckles, a little hollow inside */
{const Z=big?.034:.0365,R_=[[.026,.68,.56],[.004,.7,.58],[-.012,.82,.72],[-.03,1.0,.96],[-.055,1.02,1.05],[-.076,.92,1.03],[-.09,.6,.86],[-.0965,.2,.4]],n=10,P=R_.map(([y,a,b])=>Array.from({length:n+1},(_,i)=>{const u=i/n*2*PI,X=sin(u),hol=.0032*max(0,-sd*X)*max(0,cos(u*2-PI)*-1+.0)*(y<-.02&&y>-.08?1:0);return[X*.0162*a-sd*-hol,y,Math.sign(cos(u))*Math.pow(abs(cos(u)),.85)*Z*b]}));for(const r of P)for(let i=0;i<=n;i++)r[i]=xf(bm,r[i]);loft(g,P,(j,i)=>[i/n,j*.1])}""")
rep("limb:n.limb,name:n.name","limb:n.limb,bp:n.bp,name:n.name")
rep("VO.Receptionist=265;","rec.hs=BPX('desk',rec.f).hs;VO.Receptionist=265;")
# ---------- the rest of the cast, off their blueprints: what was loose, sharp or poking through ----------
rep("[.001,.6]],14,ONE,1)),\nbail","[.001,.6]],24,ONE,1)),\nbail")
rep("[.345,-.83]],14,ONE,1.5))","[.352,-.8],[.345,-.83]],24,ONE,1.5))")
rep("nape:mk(g=>g.soft([[.085,-.012],","nape:mk(g=>g.soft([[.079,-.012],")
rep("mul(t,T(0,.585,-.014)),sk)","mul(t,T(0,.585,-.008)),sk)")
rep("g.soft([[.172,.11],[.186,0],[.168,-.11]],14,[1.12,1.1,1.05],2,.72,1.12);g.soft([[.172,.11],[.186,0],[.168,-.11]],14,[1.12,1.1,1.05],2,2*PI-1.12,2*PI-.72);","{/* the brim: one piece from the hood's front edge out round her face */const E=[[.19,.001],[.178,.08],[.11,.142],[0,.156],[-.09,.146],[-.15,.108]],R=y=>{for(let i=1;i<E.length;i++)if(y>=E[i][0]){const u=(y-E[i][0])/(E[i-1][0]-E[i][0]);return lerp(E[i][1],E[i-1][1],u)}return .108},n=20,P=[0,.35,.7,1,1.03].map((f,j)=>Array.from({length:n+1},(_,i)=>{const s=i/n*2-1,u=abs(s),q=s<0?-1:1,y=.02+.17*cos(u*PI*.98)**1-.0*u,r=R(y),a=[q*r*sin(.98),y,r*cos(.98)],t=s*2.25,b=[sin(t)*.178,.012+cos(t)*.205,.168-.05*u*u],m=a.map((v,k)=>v+(b[k]-v)*min(1,f));m[1]+=.014*sin(PI*min(1,f))*(1-u);if(j===4){m[0]*=.975;m[1]*=.975;m[2]-=.004}return m}));loft(g,P,(j,i)=>[i/n*4,j*.3],(j,i)=>j===3?[1.35,1.32,1.28]:[1.12,1.1,1.05])}")
rep("draw(MS.stand,'white',mul(t,T(0,.0,-.012),Sc(1.12,1,1.12)),k)}","draw(MS.loop,'white',mul(t,T(0,.578,-.012),RX(.16)),k)}")
rep("nape:mk(","loop:mk(g=>g.soft([[.086,-.009],[.094,0],[.086,.009],[.078,0],[.086,-.009]],16)),plume:mk(g=>{const n=12,P=[];for(let j=0;j<=n;j++){const u=j/n,x=.02+.02*u+.09*u*u,y=.42*u-.06*u*u*u,z=-.05*u-.12*u*u,w=.034*sin(PI*min(1,.12+u*.93))**.6*(1-.25*u);P.push([-1,-.45,0,.45,1].map((e,i)=>[x+w*e*.92,y+w*e*-.25-(abs(e)===1?.012*(j%2):0),z+(1-e*e)*.006]))}loft(g,P,(j,i)=>[i/4,j/n*2],(j,i)=>{const v=i===2?1.7:1;return[v,v,v]})}),nape:mk(")
rep("feath:(p,t,hd,k)=>{for(let i=0;i<5;i++)draw(MS.limb,'cloth',mul(hd,T(.07+i*.012,.17+i*.055,-.07-i*.022),RZ(-.35-i*.12),RX(-.2),T(0,.09,0),Sc(.05-i*.005,.11,.008)),k)},","feath:(p,t,hd,k)=>draw(MS.plume,'cloth',mul(hd,T(.06,.15,-.06),RY(.5),RZ(-.1)),k),")
rep("g.soft([[.001,.215],[.09,.2],[.165,.115]],12,[1.12,1.1,1.05],2,-.8,.8)","0")
# braces and overall straps lie on the body and go over the shoulder in one piece
rep("const CC=(m,k,x,y,z,","""const TRP=[[-.035,.142,.09,0,.66],[-.012,.153,.1015,0,.66],[.1,.157,.1015,0,.66],[.22,.17,.1035,0,.66],[.34,.187,.104,-.002,.66],[.43,.2,.1015,-.005,.66],[.49,.2,.094,-.008,.66],[.53,.178,.084,-.01,.728],[.56,.137,.074,-.011,.796],[.585,.095,.065,-.012,.864]],SRM={};
function bodyZ(fat,x,y,s){if(fat){const P=[[-.1,.18],[-.02,.248],[.09,.274],[.19,.268],[.3,.24],[.41,.212],[.505,.168],[.57,.1]];let r=.1;for(let i=1;i<P.length;i++)if(y<=P[i][0]||i===P.length-1){r=lerp(P[i-1][1],P[i][1],clamp((y-P[i-1][0])/(P[i][0]-P[i-1][0])));break}return s*Math.sqrt(max(0,r*r-x*x))}
let i=1;while(i<TRP.length-1&&y>TRP[i][0])i++;const A=TRP[i-1],B=TRP[i],u=clamp((y-A[0])/(B[0]-A[0])),[,a,b,z,e]=A.map((v,k)=>lerp(v,B[k],u));return s*b*Math.pow(max(0,1-Math.pow(min(1,abs(x)/a),2/e)),e/2)+z}
/* a strap: front end height, back end height, how far apart front, shoulder and back, how wide */
function straps(p,yf,yb,xf_,xs,xb,wd){const key=[p.fat?1:0,yf,yb,xf_,xs,xb,wd].join();return SRM[key]||(SRM[key]=mk(g=>{const fat=p.fat,top=fat?.545:.548,lift=fat?.013:.006;for(const q of[-1,1]){const C=[];for(let i=0;i<=9;i++){const u=i/9,y=lerp(yf,top,u);C.push([lerp(xf_,xs,u),y,1])}for(let i=0;i<=9;i++){const u=i/9,y=lerp(top,yb,u);C.push([lerp(xs,xb,u),y,-1])}
const pt=(x,y,s)=>[x,y,bodyZ(fat,x,y,s)],L=[];C.forEach(([x,y,s],i)=>{L.push([-1,-1,-.3,.3,1,1].map((e,k)=>{const o=k===0||k===5?-.012:lift,xx=q*(x+e*wd/2),P=pt(xx,y,s),n=y>.5?norm([0,.8,s*.6]):norm([0,.12,s]);return[P[0],P[1]+n[1]*o,P[2]+n[2]*o]}));if(i===9){for(const f of[.5]){const a=pt(q*x,top,1)[2],b=pt(q*x,top,-1)[2];L.push([-1,-1,-.3,.3,1,1].map((e,k)=>[q*(x+e*wd/2),top+(fat?.03:.03)+(k===0||k===5?-.02:lift),lerp(a,b,f)]))}}});if(q<0)for(const r of L)r.reverse();loft(g,L,(j,i)=>[i*.12,j*.16],(j,i)=>i===0||i===5?[.6,.6,.6]:ONE)}}))}
const CC=(m,k,x,y,z,""")
rep("susp:(p,t,hd,k)=>{for(const q of[-1,1]){CC(t,k,q*.088,0,.119,.032,.53,.012,q*-.05);CC(t,k,q*.088,0,-.125,.032,.53,.012,q*-.05)}}","susp:(p,t,hd,k)=>draw(straps(p,-.025,-.025,.095,.112,.075,.034),'cloth',mul(t,Sc(p.w,1,p.fat?.9:1.1)),k)")
rep("CC(t,k,q*.1,.32,.116+FZ(p,.32),.036,.24,.018,q*-.05,p.fat?-.3:0);CC(t,k,q*.08,0,-.128-FZ(p,.2),.036,.55,.014,q*-.06,p.fat?.16:0);","")
rep("bib:(p,t,hd,k)=>{","bib:(p,t,hd,k)=>{draw(straps(p,.2,-.06,.1,.112,.07,.038),'cloth',mul(t,Sc(p.w,1,p.fat?.9:1.1)),k);")
rep("R.push([mv(xf(t,[s*.075*w,.012,0]),xf(A,[0,-.02,0]),.5),xa,.079*w*h,.089*h])","R.push([mv(xf(t,[s*.071*w,.012,0]),xf(A,[0,-.02,0]),.5),xa,.072*w*h,.086*h])")
rep("shawl:mk(g=>{g.soft([[.085,.6],[.165,.565],[.262,.49],[.305,.37],[.312,.2]],14,ONE,1.5)})","shawl:mk(g=>{const Q=[[.085,.6,.085],[.175,.57,.165],[.272,.515,.235],[.325,.43,.28],[.352,.33,.3],[.366,.2,.308],[.36,.198,.3]],N=28;loft(g,Q.map(([a,y,b],j)=>Array.from({length:N+1},(_,i)=>{const t=i/N*2*PI,f=j>4?.008*sin(t*7):0;return[sin(t)*(a+f),y,cos(t)*(b+f)]})),(j,i)=>[i/N*6,Q[j][1]*2.2],(j,i)=>j>5?[.6,.6,.6]:ONE)})")
# ---------- nobody through the furniture ----------
rep("function person(p){const dr=","""/* tops a hand can rest on: [x0,x1,z0,z1,height] or [x,z,radius,height] */
const TOPS={sal:[[-3.65,4.65,-4.86,-4.04,1.14],[-3.56,-3.44,-7,-4.5,1.14],[2.6,1.7,.79,.786],[-4.6,1.8,.79,.786],[5.9,-.7,.79,.786],[-5.2,4.85,.79,.786],[-6.05,-5.1,.6,.778]],lob:[[-3.9,.7,-3.05,-2.15,1.18]],cel:[[-.95,.95,-10.45,-9.65,.79]],dep:[[-2.45,-1.35,-2,-1.2,.75]],cab:[[-2.5,-1.3,.7,1.5,.77],[.3,2.2,-.25,.45,.91]],und:[[.5,3.46,-.87,-.23,1.01]],doc:[[1.7,3.4,-2.17,-1.32,.79]]},LFT=[[0,0,-.06,0,.056],[0,0,-.14,0,.052],[0,0,-.24,0,.052],[1,0,-.02,0,.036],[1,.056,-.12,0,.022],[1,-.056,-.12,0,.022],[1,0,-.165,0,.018],[1,0,-.09,.03,.02],[1,0,-.09,-.03,.02]];
/* if a hand or a forearm would sink into one, how much further the arm has to come up */
function lift(p,s,t,u,e,o,tw,wf,wt){let d=0;for(let i=0;i<4;i++){const E=mul(t,T(s*SHW(p)*p.w,(p.round?.475:.5)+p.J.sh*.035,0),RZ(s*o),RX(-u-d),T(0,-.3,0),RY(s*tw),RX(-e)),H=mul(E,T(0,-.28,0),RY(s*wt),RX(-.08),RZ(-s*(.05+wf)));let m=0;for(const[h,x,y,z,r]of LFT){const q=xf(h?H:E,[x,y,z]);for(const b of TOPS[scn]){const n=b.length>4,Y=n?b[4]:b[3];if(q[1]>Y+r*p.h||q[1]<Y-.12||(n?q[0]<b[0]||q[0]>b[1]||q[2]<b[2]||q[2]>b[3]:hypot(q[0]-b[0],q[2]-b[1])>b[2]))continue;m=max(m,Y+r*p.h-q[1])}}if(m<.001)break;d+=m/(.46*p.h)}return min(d,.6)}
function person(p){const dr=""")
rep("u=u0-sin(q)*.42*sw,e=max(.02,e0+(.2-.2*sin(q-.55))*sw),","e=max(.02,e0+(.2-.2*sin(q-.55))*sw),u1=u0-sin(q)*.42*sw,u=u1+(TOPS[scn]&&!p.wolf&&!p.fl&&!p.mc&&J.w<.2?lift(p,s,t,u1,e,o,tw,wf,wt):0),")
# his feet stay out of the front of the bar
rep("K=mcL(p,s,'K',mul(A,T(0,-.41,0),RX(-k)));","tk_=p===rider&&scn==='sal'&&k0>.5&&abs(p.z+3.42)<.03?.17*k0:0,K=mcL(p,s,'K',mul(A,T(0,-.41,0),RX(-k+tk_)));")
rep("RX(fl?fl.f[fi]:ik?a+k+F_[2]:(a+k)*.7*(1-k0))));dr(MS.shoe","RX(fl?fl.f[fi]:ik?a+k+F_[2]:(a+k)*.7*(1-k0)-tk_)));dr(MS.shoe")
rep("await tween(4.9,t=>{p.x=lerp(15.0,20.2,t);pull()},t=>t);","await tween(4.9,t=>{p.x=lerp(15.0,20.2,t);/* round the lamp post */p.z=14.98+.8*ease(clamp((p.x-15.4)/2.8));pull();ROU.z=p.z;cam.z=15.48+.3*ease(clamp((p.x-18)/1.6));cam.yaw=atan2(4.15,p.z-cam.z)+.01},t=>t);")
rep("[[16.5,15.2],[19.2,15.95],[20.55,15.35]]","[[16.5,15.2],[18.4,15.6],[19.4,15.72],[20.55,15.35]]")
rep("mul(t,T(0,.545,.122+FZ(p,.53)),Sc(1.25)),k)","mul(t,T(0,.545,p.bp&&p.bp.coat?.092:bodyZ(p.fat,0,.528,1)*(p.fat?.9:1.1)+(p.fat?-.012:.009)),Sc(1.25)),k)")
# the shirt front lies on the chest instead of standing off it
rep("function lift(p,s,t,","""function front(fat){const k='f'+(fat?1:0);return SRM[k]||(SRM[k]=mk(g=>loft(g,Array.from({length:13},(_,j)=>{const y=lerp(fat?-.03:-.012,fat?.53:.515,j/12);return[-1,-1,-.5,0,.5,1,1].map((e,i)=>[e*.05,y,bodyZ(fat,e*.05,y,1)+(i===0||i===6?-.01:fat?.011:.006)])}),(j,i)=>[i*.11,j*.12],(j,i)=>i===0||i===6?[.6,.6,.6]:i===3?[.9,.9,.9]:ONE)))}
function lift(p,s,t,""")
rep("for(let i=0;i<5;i++){const y=.02+i*.1;dr(MS.cube,'cloth',mul(t,T(0,y,.105+FZ(p,y+.05)),RX(i>2?-.3:i?-.05:.2),Sc(.1*w,.115,.02)),p.shirt)}","dr(front(1),'cloth',mul(t,Sc(w,1,.9)),p.shirt)")
rep("dr(MS.cube,'cloth',mul(t,T(0,.03,.111),RX(-.02),Sc(.1*w,.47,.02)),p.shirt)","dr(front(0),'cloth',mul(t,Sc(w,1,1.1)),p.shirt)")
# a save remembers that you've been in to see the deputy
rep("key:S.key,tr:S.tr,sct:S.sct,hfl:S.hfl,","key:S.key,sk:S.sk||0,tr:S.tr,sct:S.sct,hfl:S.hfl,")
# credit where the judge's look came from
rep("<p>Created by Noah Brooks</p>","<p>Created by Noah Brooks</p><p>The judge was inspired by a painting by John D. Salvatore</p>")
# ---------- the coroner, off his new blueprint: tall, thin, stooped. One long apron, his tags on his belt ----------
rep("f:FC.und,fat:1,rawh:1","f:FC.und,rawh:1,nk:.035,noeyes:1")
rep("FC.und=F('#a79a86','#3a332a',{gaunt:.35,taper:.35,sock:27,sd:1,brow:1.5,nose:.55,chin:.2,old:5,bald:1,rx:.128,ry:.158,rz:.145});","FC.und=F(BLUE.undertaker.face,'#3a332a',{gaunt:1.4,taper:.7,sock:36,sd:1,brow:1.9,nose:.5,chin:.55,old:6,bald:1,rx:.124,ry:.17,rz:.142});")
rep("u.w=1.16+.05*r;","u.w=(u.bw||(u.bw=u.w))*(1+.03*r);")
_a=s.index("ACC.rapron=(p,t,hd,k)=>{");_b=s.index("const SAWM=mk(")
s=s[:_a]+"""const APRON=mk(g=>{const hw=y=>y>.3?lerp(.13,.092,(y-.3)/.21):y>.05?lerp(.168,.13,(y-.05)/.25):y>-.1?lerp(.2,.168,(y+.1)/.15):lerp(.235,.2,(y+.1)/-.72),za=(x,y)=>{const Y=max(-.03,y),a=.9*lerp(.153,.2,clamp((Y+.012)/.45)),X=min(abs(x),a);return bodyZ(0,X,Y,1)+.013-(abs(x)-X)*.8+(y<-.03?(-.03-y)*.05:0)},n=(x,y)=>sin(x*37+sin(y*23)*2.2)*sin(y*29+sin(x*31)*2),ys=[.51,.49,.4,.3,.2,.1,.05,0,-.06,-.14,-.26,-.4,-.54,-.68,-.8,-.82];
loft(g,ys.map(y=>[-1,-.75,-.5,-.25,0,.25,.5,.75,1].map(u=>{const x=u*hw(y);return[x,y,za(x,y)-(y<-.81?.012:0)]})),(j,i)=>[i*.13,ys[j]*1.4],(j,i)=>{const y=ys[j],x=(i/4-1)*hw(y),b=n(x,y),st=clamp((b-.2)*3)*(y<.34?1:.4),ed=i===0||i===8||j===0||j>13?.7:1,v=(1-.5*st)*ed*(1-.12*clamp(-y));return[v*(1+.25*st),v*(1-.35*st),v*(1-.4*st)]})});
ACC.rapron=(p,t,hd,k)=>{const M=mul(t,Sc(p.w,1,1.1)),Z=(x,y)=>bodyZ(0,x,y,1)*1.1;draw(APRON,'leath',M,k);
/* the strap round his neck, and the ties round his middle */for(const q of[-1,1])CC(t,k.map(v=>v*.8),q*.075*p.w,.545,.06,.022,.1,.012,q*.5,-.75,'leath');draw(MS.tube,'leath',mul(t,T(0,.05,-.004),Sc(.345*p.w,.026,.25)),k.map(v=>v*.7));
/* what he works with, in the pocket on his chest */CC(t,k.map(v=>v*.72),.0,.265,Z(0,.265)+.02,.15,.085,.008,0,-.04,'leath');for(let i=0;i<3;i++){CC(t,[.62,.64,.66],-.035+i*.035,.315,Z(0,.3)+.026,.01,.1,.005,.05*(i-1),-.05,'white');CC(t,[.3,.2,.13],-.035+i*.035,.375,Z(0,.36)+.024,.013,.04,.008,.05*(i-1),-.05,'white')}
/* a tag for everybody he's got downstairs */for(let i=0;i<3;i++){const x=(.105+i*.03)*p.w,sw=calm?0:.06*sin(tm*1.3+i*2);CC(t,[.2,.17,.13],x,-.005,Z(x,0)+.022,.004,.06,.004,sw,0,'white');CC(t,[.8,.74,.58].map(v=>v*(1-.12*i)),x+sw*.06,-.065-.012*i,Z(x,0)+.024+i*.003,.034,.058,.004,sw+.1*(i-1),0,'linen')}};
"""+s[_b:]
#@@MORE
open(p,'w').write(s)
