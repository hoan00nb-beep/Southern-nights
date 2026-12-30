p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ================= real bottles, lying in the racks with their necks out
i=s.index("/* the cellar behind the corner man's door, and what's behind the cellar */")
s=s[:i]+"""/* one bottle, on its side, neck toward you */
const BTP=[[.121,0],[.121,.022],[.119,.04],[.112,.058],[.1,.075],[.083,.09],[.063,.101],[.047,.111],[.039,.124],[.036,.145],[.035,.18]],BTW=[[.037,.158],[.0425,.161],[.0425,.202],[.046,.205],[.046,.216],[.037,.222],[.02,.2235],[.001,.224]],hsh=(a,b)=>{const v=sin(a*91.7+b*47.3)*9631.7;return v-floor(v)},
/* the light's painted on, so they read as round: bright along the top of the shoulder, dark underneath, and dust where dust settles */
bpart=(g,P,k,N,sh)=>{const V=(i,j)=>{const a=i/N*2*PI,q=P[max(0,j-1)],w=P[min(P.length-1,j+1)],n=norm([w[1]-q[1],q[0]-w[0],0]),[R,y]=P[j],s=sin(a),c=cos(a),up=-c*n[0],l=.36+.44*max(0,up)+.3*n[1]*(.55+.45*up)-.2*max(0,-up),t=max(0,up*.8+s*n[0]*.35+n[1]*.42),sp=t**14*(sh?2.6:.75),du=sh?0:.17*max(0,up)**1.5,W=xf(bm,[s*R,y,c*R]),o=xf(bm,[0,0,0]);g.v.push(...W,...norm(sub(xf(bm,[s*n[0],n[1],c*n[0]]),o)),i/N,j/P.length,...k.map((v,m)=>v*l*1.9+sp*[.5,.52,.46][m]+du*[.6,.54,.44][m]))};for(let j=0;j<P.length-1;j++)for(let i=0;i<N;i++){V(i,j);V(i+1,j);V(i+1,j+1);V(i,j);V(i+1,j+1);V(i,j+1)}},
bottle=(g,x,y,k,c,q=1,sh=0)=>at(mul(T(x,y,0),RX(PI/2),Sc(q,1,q)),()=>{bpart(g,BTP,k,14,sh);bpart(g,BTW,c,10,sh)}),
/* a rack W wide and H high, facing +z: a dark back, slats, and whatever hasn't been drunk */
rackG=(w,g,W,H,n,m,sd,skip)=>{const a=W/n,b=H/m;g.quad([-W/2,0,.004],[W/2,0,.004],[W/2,H,.004],[-W/2,H,.004],[.045,.03,.025]);for(let i=0;i<=n;i++)w.box(-W/2+i*a,0,.055,.032,H,.11,[.42,.28,.18],1);for(let j=0;j<=m;j++)w.box(0,j*b-.016,.06,W+.03,.032,.13,[.46,.31,.2],1);
for(let i=0;i<n;i++)for(let j=0;j<m;j++){const h=hsh(i+sd*17,j+sd*5);if(skip&&skip(i,j)||h<.09)continue;const u=hsh(j*3+sd,i*7+1),d=.75+.5*hsh(i+3,j+sd),k=u<.45?[.13,.21,.12]:u<.8?[.24,.14,.08]:[.13,.15,.15],c=h<.4?[.36,.07,.05]:h<.7?[.42,.32,.18]:[.2,.17,.14];bottle(g,-W/2+(i+.5)*a+(h-.5)*.02,(j+.5)*b-.018,k.map(v=>v*d),c.map(v=>v*d),.98-.12*u)}};
"""+s[i:]
r("G('rack').box(3.32,.1,-3,.5,2,3,[1,.92,.85],0);G('rack').quad([3.06,.1,-1.5],[3.06,.1,-4.5],[3.06,2.1,-4.5],[3.06,2.1,-1.5],[.95,.88,.8],1.5,1);","at(mul(T(3.065,.1,-3),RY(-PI/2)),()=>rackG(w,W,3,2,9,6,1));")
r("G('rack').quad([-2.2,.1,-4.72],[-1.05,.1,-4.72],[-1.05,2.1,-4.72],[-2.2,2.1,-4.72],[.95,.88,.8],.57,1);","at(T(-1.625,.1,-4.735),()=>rackG(w,W,1.16,2,4,6,2));")
r("G('rack').quad([1.75,.1,-4.72],[2.9,.1,-4.72],[2.9,2.1,-4.72],[1.75,2.1,-4.72],[.95,.88,.8],.57,1);","at(T(2.325,.1,-4.735),()=>rackG(w,W,1.16,2,4,6,3));")
r("col(3.05,3.6,-4.6,-1.4);","col(2.84,3.6,-4.6,-1.4);")
r("const rackM=mk(g=>g.quad([-.8,.1,.16],[.8,.1,.16],[.8,2.12,.16],[-.8,2.12,.16],[1,.92,.85],.8,1)),","let rwM;const rbM=mk(g=>{rwM=mk(w=>at(T(0,.1,.155),()=>rackG(w,g,1.62,2.02,5,6,4,(i,j)=>i===3&&j===3)))}),cleanB=mk(g=>{bottle(g,0,0,[.13,.4,.2],[.5,.08,.05],1,1)}),")
i=s.index("draw(rackM,'rack',M);");j=s.index("[.8,.2,.14],.3)",i)+len("[.8,.2,.14],.3)")
s=s[:i]+"draw(rwM,'wood',M);draw(rbM,'white',M);draw(cleanB,'white',mul(M,T(.324,1.262,.158)),ONE,.06)"+s[j:]
# ================= you see the button as soon as you come out
r("l:()=>'Go out',f:()=>go('hall',-.2,-2,PI/2)}","l:()=>'Go out',f:()=>go('hall',-.2,-2,PI/2).then(()=>{if(S.slept&&!S.btn&&scn==='hall')button()})}")
r("NIGHT,()=>go('hall',-.2,-1.2,PI)]","NIGHT,()=>go('my',1.5,2.1,0,'Something was at my door last night.')]")
i=s.index("async function button(){");j=s.index("\n",i)
s=s[:i]+"async function button(){cut(1);const e={x:-.62,y:1.42,z:-1.96};await wait(.25);await camTo(.8,{...e,...aim(e,BTN),fov:36});await wait(.3);await say('','There\\'s a button caught in the wood. The thread\\'s still on it.');A.n(.05,.35,2600,900);S.btn=1;save();await wait(.4);const c={x:-.12,y:1.4,z:-2};await camTo(.8,{...c,yaw:-PI/2,pitch:-1.0,fov:56,sy:-.16});await say('','Thirteen pennies. All thirteen, still in a row.');for(let i=0;i<9;i++)A.t(2900+R(-200,200),.08,.1,'triangle',2500,i*.09);await say('','You take them with you.');await back(.5);cut(0)}"+s[j:]
r("scn==='hall'&&S.hc&&!S.btn)PN.forEach","scn==='hall'&&S.hc&&(!S.btn||S.pnh))PN.forEach")
r("A.n(.05,.35,2600,900);S.btn=1;save();","A.n(.05,.35,2600,900);S.btn=S.pnh=1;save();");r("await say('','You take them with you.');","S.pnh=0;await say('','You take them with you.');")
r("sg:0,gfl:null,","pnh:0,sg:0,gfl:null,")
# ================= where to wait, and what the pennies are for
r("'What was that on Oscar\\'s counter?':!S.ros?'I should check the graveyard.'","'What was that on Oscar\\'s counter?':!S.ros?PENT")
r("!S.ros?['Go wait in the graveyard. I\\'ve got the pennies and the razor.']","!S.ros?['Oscar said he\\'d be sitting with Beau. That\\'s the dog\\'s grave, in the graveyard. Those pennies held him at my door all night. Lay them out by the grave, wait for him, and take the razor.']")
r("const JR=[","const JR=[")
r("open_placeholder","")if 0 else None
s=s.replace("const goal=()=>{","const PENT='Those pennies held him at my door all night. They\\'d hold him at a grave, too.';\nconst goal=()=>{",1)
open(p,'w').write(s)
