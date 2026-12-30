p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the barber's cape: thin, black, loose
r("chestJ:mk(","""cape:mk(g=>{/* snug at the neck, over the shoulders, across the lap, then it just hangs */
const N=40,R=[/* side, front, back, y at the side, front, back */[.07,.074,.07,.612,.6,.622],[.115,.105,.1,.598,.575,.6],[.205,.15,.135,.578,.525,.56],[.275,.178,.152,.52,.42,.45],[.325,.205,.158,.36,.25,.26],[.34,.285,.17,.24,.165,.12],[.352,.4,.18,.13,.128,-.02],[.362,.5,.188,.02,.085,-.14],[.368,.548,.194,-.09,-.03,-.22],[.376,.562,.198,-.2,-.16,-.29]],
P=(i,j)=>{const a=i/N*2*PI,[x,f,b,ys,yf,yb]=R[j],c=cos(a),u=j/(R.length-1),q=c*c*(c>0?1:1),w=1+u*u*(.05*sin(a*11)+.035*sin(a*7+1.3)),e=c>0?.72:1,X=Math.sign(sin(a))*abs(sin(a))**e*x*w,Z=(c>0?f:b)*c*w;return[X,lerp(ys,c>0?yf:yb,q)+u*u*.012*sin(a*5+.6),Z]},
nr=(i,j)=>norm(cross(sub(P(i+1,j),P(i-1,j)),sub(P(i,max(0,j-1)),P(i,min(R.length-1,j+1)))));
for(let j=0;j<R.length-1;j++)for(let i=0;i<N;i++)for(const[a,b]of[[i,j],[i+1,j],[i+1,j+1],[i,j],[i+1,j+1],[i,j+1]]){const n=nr(a,b);g.v.push(...P(a,b),...n,a/N*5,b*.3,1,1,1)}}),
chestJ:mk(""")
r("if(p.drape)dr(MS.skirt,'cloth',mul(t,T(0,.52,.06),Sc(1.35,1.05,1.7)),[.86,.86,.82]);","if(p.drape)draw(MS.cape,'linen',t,[.085,.08,.09]);")
r("const[u0,e0,o,tw,wf,wt,fc,pt]=s>0?J.L:J.R","if(p.drape)continue;/* under the cape */\nconst[u0,e0,o,tw,wf,wt,fc,pt]=s>0?J.L:J.R")
# --- his towel: one piece of cloth over the shoulder
r("cape:mk(g=>{","""towel:mk(g=>{const B=[[-.12,0],[-.1,.18],[-.02,.248],[.09,.274],[.19,.268],[.3,.24],[.41,.212],[.505,.168],[.57,.1],[.6,.001]],rad=y=>{for(let i=1;i<B.length;i++)if(y<=B[i][0]){const[a,b]=[B[i-1],B[i]];return lerp(a[1],b[1],(y-a[0])/(b[0]-a[0]))}return 0},
W=8,N=44,top=x=>{let y=.6;while(y>.3&&rad(y)<x/1.06)y-=.002;return y},
/* u runs from the front hem, over the shoulder, to the back hem */
P=(i,j)=>{const v=j/W-.5,u=i/N,f=u<.52,d=f?1-u/.52:(u-.52)/.48,x0=.132+v*(.112+.012*d)+(f?.014:-.01)*d,Y=top(x0),y=Y+.012-d**1.35*(f?.4+.018*v:.33-.03*v),z0=.9*sqrt(max(0,rad(min(y,Y))**2-(x0/1.06)**2)),k=min(1,d*2.2),o=.019+k*(.0045*sin(v*13+1)+.004*sin(v*21+d*6))+.004*d;return[x0+k*.003*sin(d*14),y,(f?1:-1)*(z0+o*min(1,d*7))]},
nr=(i,j)=>norm(cross(sub(P(i,min(W,j+1)),P(i,max(0,j-1))),sub(P(min(N,i+1),j),P(max(0,i-1),j)))),
C=i=>{const e=min(i,N-1-i);return e===2||e===3||e===5?[.58,.13,.11]:[.84,.76,.6]};
for(let i=0;i<N;i++)for(let j=0;j<W;j++)for(const[a,b]of[[i,j],[i,j+1],[i+1,j+1],[i,j],[i+1,j+1],[i+1,j]])g.v.push(...P(a,b),...nr(a,b),b/W*.8,a/N*3,...C(i));
/* the fringe */for(const i of[0,N])for(let q=0;q<13;q++){const j=(q+.5)/13*W,p=P(i,j),n=nr(i,j),l=.017+.005*((q*5)%3)/2,w=.0028,k=[.8,.72,.56],A=[p[0]-w,p[1]+.002,p[2]],D=[p[0]+w,p[1]+.002,p[2]],E=[p[0]+w*.7+.002*((q%3)-1),p[1]-l,p[2]+n[2]*.002],F=[E[0]-w*1.5,E[1],E[2]];for(const c of[A,D,E,A,E,F])g.v.push(...c,...n,.1,.1,...k)}}),
cape:mk(g=>{""")
i=s.index("towel:(p,t,hd,k)=>{");j=s.index("},",i)+2
s=s[:i]+"towel:(p,t)=>draw(MS.towel,'linen',t),"+s[j:]
open(p,'w').write(s)
