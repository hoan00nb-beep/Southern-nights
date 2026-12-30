import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
# ---- no smoke balls
i=s.index("if(!calm)for(let i=0;i<4;i++){const u=(tm*.32+i/4)%1,e=xf(m,[0,.08,0]);");j=s.index("}},",i);s=s[:i]+s[j+1:]
# ---- flicker 1: textures get smaller copies of themselves for when they're far off
r("for(const f of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,f,gl.NEAREST);","const p2=!(w&w-1)&&!(h&h-1)&&w>2;if(p2)gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,p2?gl.NEAREST_MIPMAP_LINEAR:gl.NEAREST);/* without the small copies, far-off boards and bottles sparkle when you walk */\n")
# ---- flicker 2: anything lying on something else gets a nudge toward you
r("const VS=`attribute vec3 p,n,k;attribute vec2 t;uniform mat4 M,V;uniform vec2 sn;","const VS=`attribute vec3 p,n,k;attribute vec2 t;uniform mat4 M,V;uniform vec2 sn;uniform highp vec3 eye;")
r("if(sn.x>0.&&c.w>.3)c.xy=floor(c.xy/c.w*sn+.5)/sn*c.w;gl_Position=c;}`","if(sn.x>0.&&c.w>.3)c.xy=floor(c.xy/c.w*sn+.5)/sn*c.w;float L=floor(length(n)+.02)-1.;if(L>0.&&c.w>.1){vec3 e=eye-q.xyz;float d=length(e);vec4 b=V*vec4(q.xyz+e/d*min(d*.4,L*(.016+.0075*d)),1.);c.z=b.z/b.w*c.w;}gl_Position=c;}`")
r("function scene(build){","""/* find every flat piece that lies right on top of another one (a rug, a poster, a plank against a plank) and rank it.
   The rank rides on the length of the normal, and the shader pulls ranked pieces forward so the two never fight */
function layers(g){const by=new Map;for(const t in g){const v=g[t].v;for(let i=0;i+66<=v.length;i+=66){const P=[0,1,2,5].map(k=>[v[i+k*11],v[i+k*11+1],v[i+k*11+2]]),n=[v[i+3],v[i+4],v[i+5]];if(!(hypot(...n)>.9)||v[i+66-11+3]!==n[0]||v[i+66-11+5]!==n[2])continue;
let m=n;const s=abs(m[0])>.01?m[0]:abs(m[1])>.01?m[1]:m[2];if(s<0)m=m.map(q=>-q);const key=m.map(q=>round(q*50)).join(),ax=abs(m[1])>.7?[0,2]:abs(m[0])>.7?[2,1]:[0,1],a=P.map(q=>q[ax[0]]),b=P.map(q=>q[ax[1]]);
const q={v,i,d:P[0][0]*m[0]+P[0][1]*m[1]+P[0][2]*m[2],s:s<0?-1:1,x0:min(...a),x1:max(...a),y0:min(...b),y1:max(...b),L:0};if((q.x1-q.x0)*(q.y1-q.y0)<.0006)continue;(by.get(key)||by.set(key,[]).get(key)).push(q)}}
for(const A of by.values()){if(A.length<2)continue;for(const dir of[1,-1]){const B=A.map((q,o)=>({q,o})).filter(({q})=>q.s===dir).sort((a,b)=>(a.q.d-b.q.d)*dir||a.o-b.o);for(let i=0;i<B.length;i++){const a=B[i].q;for(let j=i-1;j>=0;j--){const b=B[j].q;if((a.d-b.d)*dir>.034)break;const ox=min(a.x1,b.x1)-max(a.x0,b.x0),oy=min(a.y1,b.y1)-max(a.y0,b.y0);if(ox>.004&&oy>.004)a.L=max(a.L,min(4,b.L+1))}
if(a.L)for(let k=0;k<6;k++)for(let c=3;c<6;c++)a.v[a.i+k*11+c]*=1+a.L}}}}
function scene(build){""")
r("o.g=Object.entries(g).map(([t,q])=>[t,q.mesh()]);return o}","layers(g);o.g=Object.entries(g).map(([t,q])=>[t,q.mesh()]);return o}")
# ---- hotel stairs
r("roomWalls(G,[[6,-5,6,5],[4,-5,6,-5]],6.4,[.72,.56,.3]);W.quad([4.35,3.25,-4.95],[5.65,3.25,-4.95],[5.65,5.4,-4.95],[4.35,5.4,-4.95],[.015,.01,.01]);",
"""roomWalls(G,[[6,-5,6,5]],6.4,[.72,.56,.3]);
/* the way through at the top, and a bit of the hall you can see from down here */
{const P=G('paper'),k=[.72,.56,.3],hk=[.66,.42,.3],q=(x0,x1,y0,y1)=>P.quad([x0,y0,-5],[x1,y0,-5],[x1,y1,-5],[x0,y1,-5],k,(x1-x0)*.7,(y1-y0)*.7);q(4,6,0,3.2);q(4,4.42,3.2,6.4);q(5.58,6,3.2,6.4);q(4.42,5.58,5.42,6.4);
w.quad([4.4,3.2,-5],[5.6,3.2,-5],[5.6,3.2,-9.4],[4.4,3.2,-9.4],[.38,.25,.17],1.5,5);G('rug').quad([4.62,3.215,-4.7],[5.38,3.215,-4.7],[5.38,3.215,-9.2],[4.62,3.215,-9.2],[.7,.62,.62],1,4);w.quad([4.4,5.5,-9.4],[5.6,5.5,-9.4],[5.6,5.5,-5],[4.4,5.5,-5],[.2,.14,.11],1.5,5);
for(const x of[4.4,5.6]){P.quad([x,4.2,-5],[x,4.2,-9.4],[x,5.5,-9.4],[x,5.5,-5],hk,3.1,.9);w.quad([x,3.2,-5],[x,3.2,-9.4],[x,4.2,-9.4],[x,4.2,-5],[.32,.2,.14],4.4,1)}P.quad([4.4,3.2,-9.4],[5.6,3.2,-9.4],[5.6,5.5,-9.4],[4.4,5.5,-9.4],hk,.8,1.6);
w.box(5,3.2,-9.37,1.02,2.12,.05,d);w.box(5,3.22,-9.33,.84,2.02,.05,[.34,.1,.09],1.4);W.box(5.3,4.2,-9.28,.06,.06,.05,[.85,.66,.3]);
for(const x of[4.42,5.58])w.box(x,3.2,-4.97,.14,2.26,.14,d,1);w.box(5,5.4,-4.97,1.46,.16,.16,d,1);w.box(5,5.56,-4.97,1.6,.05,.22,[.36,.22,.14]);
at(mul(T(4.47,3.2,-5.06),RY(.16)),()=>{w.box(0,.02,-.52,.05,2.14,1.02,[.42,.23,.14],1.4);W.box(.05,1.05,-.92,.05,.06,.06,[.85,.66,.3])});
W.box(5.55,4.62,-6.3,.05,.22,.1,[.3,.24,.14]);at(T(5.47,4.7,-6.3),()=>W.lathe([[.03,0],[.055,.07],[.035,.17],[.001,.2]],7,[2.7,2.05,1.15]))}""")
i=s.index("for(let i=0;i<16;i++)w.box(5,0,1.8-i*.4,1.95,.2+i*.2,.4,");j=s.index("col(3.95,4.12,-5,2);",i)
s=s[:i]+"""const cl=G('cloth'),sa=Math.atan(.5);for(let i=0;i<16;i++){const h=.2+i*.2,z=1.8-i*.4;w.box(5.05,0,z,1.9,h-.045,.4,[.3,.19,.125],1);w.box(5.04,h-.045,z+.02,1.92,.045,.45,i%2?[.5,.32,.21]:[.47,.3,.195],1);
cl.box(5,h-.2,z+.215,1,.2,.035,[.4,.085,.07],2);cl.box(5,h,z+.02,1,.02,.46,[.46,.1,.08],2);for(const q of[-.46,.46]){W.box(5+q,h,z+.02,.035,.026,.462,[.66,.47,.2]);W.box(5+q,h-.2,z+.217,.035,.2,.04,[.6,.42,.18])}W.box(5,h+.018,z-.178,1.12,.022,.022,[.85,.64,.28]);
w.box(4.07,h,z+.1,.045,.86,.045,[.34,.21,.135]);w.box(4.07,h+.1,z-.1,.045,.86,.045,[.34,.21,.135])}
/* landing, side of the staircase, rails */
w.box(5.05,0,-4.7,1.9,3.155,.6,[.3,.19,.125],1);w.box(5.04,3.155,-4.7,1.92,.045,.6,[.5,.32,.21],1);
for(let i=0;i<8;i++){const z0=2-i*.8,z1=z0-.8;w.quad([4.06,0,z0],[4.06,0,z1],[4.06,(2-z1)*.5,z1],[4.06,(2-z0)*.5+.001,z0],[.27,.165,.11],.8,1.4);if(i)w.box(4.04,0,z0,.05,(2-z0)*.5,.09,d)}w.quad([4.06,0,-4.4],[4.06,0,-5],[4.06,3.2,-5],[4.06,3.2,-4.4],[.27,.165,.11],.6,3);
at(mul(T(4.03,1.6,-1.2),RX(sa)),()=>{w.box(0,-.19,0,.08,.4,7.2,[.4,.25,.155],1);w.box(0,.2,0,.12,.035,7.2,[.5,.32,.21])});w.box(4.03,2.85,-4.7,.08,.4,.62,[.4,.25,.155],1);w.box(4.04,0,-1.2,.06,.14,6.4,d);
at(mul(T(4.07,2.66,-1.2),RX(sa)),()=>{w.box(0,0,0,.1,.07,7.1,[.46,.28,.17],1);w.box(0,-.05,0,.055,.05,7.1,b)});w.box(4.07,4.2,-4.72,.1,.07,.5,[.46,.28,.17],1);for(const z of[-4.55,-4.8])w.box(4.07,3.2,z,.045,1,.045,[.34,.21,.135]);
for(const[y,z,h]of[[0,2.04,1.16],[3.2,-4.42,1.12]]){w.box(4.07,y,z,.17,h,.17,[.4,.25,.155],1);w.box(4.07,y+h,z,.22,.05,.22,[.5,.32,.21]);at(T(4.07,y+h+.05,z),()=>w.lathe([[.05,0],[.085,.06],[.08,.13],[.001,.17]],8,[.5,.32,.21]))}
/* the wall going up: a skirting board, and people nobody remembers */
at(mul(T(5.985,1.62,-1.2),RX(sa)),()=>w.box(0,.12,0,.05,.24,7.2,d));w.box(5.985,3.2,-4.7,.05,.24,.6,d);
for(const[z,k]of[[.7,[.2,.15,.1]],[-1.1,[.16,.13,.12]],[-2.9,[.2,.13,.09]]]){const y=(2-z)*.5+1.25;w.box(5.96,y,z,.05,.78,.6,[.46,.31,.14],1);W.box(5.935,y+.07,z,.03,.64,.46,k);at(T(5.922,y+.42,z),()=>{W.box(0,0,0,.02,.17,.13,[.5,.42,.33]);W.box(0,-.27,0,.02,.26,.28,[.09,.07,.07])})}
"""+s[j:]
r("[5,5.6,-3,4.2,.9*fl,.25*fl,.2*fl]","[5,4.75,-6.2,4.6,1.5*fl,1.05*fl,.55*fl],[5.2,4.6,-2.2,4.2,.75,.52,.3]")
r("pl.x>4.1&&pl.z<-3.5)go('hall'","pl.x>4.1&&pl.z<-4.25)go('hall'")
# ---- hall: the stairs you came up
r("roomWalls(G,[[-1.3,-7,1.3,-7],[1.3,-7,1.3,3],[1.3,3,-1.3,3],[-1.3,3,-1.3,-7]],2.7,pc)","roomWalls(G,[[-1.3,-7,1.3,-7],[1.3,-7,1.3,3],[1.3,3,.62,3],[-.62,3,-1.3,3],[.62,3,-.62,3,2.2],[-1.3,3,-1.3,-7]],2.7,pc)")
r("W.quad([-.6,0,2.98],[.6,0,2.98],[.6,2.2,2.98],[-.6,2.2,2.98],[.02,.012,.01]);","""for(let i=0;i<9;i++){const y=-.2*(i+1),z=3.2+i*.4;w.box(0,y-.4,z,1.3,.4,.42,i%2?[.47,.3,.195]:[.44,.28,.18],1);G('cloth').box(0,y,z,.8,.02,.42,[.46,.1,.08],2)}
{const P=G('paper'),lk=[.72,.56,.3];for(const x of[-.65,.65]){P.quad([x,-2.4,3],[x,-2.4,6.6],[x,2.2,6.6],[x,2.2,3],lk,2.5,3.2);at(mul(T(x*.985,-.86,4.8),RX(Math.atan(.5))),()=>w.box(0,.12,0,.04,.24,4.1,d))}P.quad([.65,-2.4,6.6],[-.65,-2.4,6.6],[-.65,2.2,6.6],[.65,2.2,6.6],lk,.9,3.2);w.quad([-.65,2.2,3],[.65,2.2,3],[.65,2.2,6.6],[-.65,2.2,6.6],[.2,.14,.11],1.3,3.6);W.box(0,1.02,6.57,.5,.6,.04,[.42,.28,.12]);W.box(0,1.08,6.54,.38,.48,.04,[.14,.11,.1])}""")
# ---- cellar: a door at the top of the steps
r("W.quad([.8,0,4.9],[-.8,0,4.9],[-.8,3,4.9],[.8,3,4.9],[.02,.012,.01]);","for(const x of[-.8,.8])b.quad([x,0,3],[x,0,5],[x,4.6,5],[x,4.6,3],[.6,.55,.5],2,4.6);b.quad([.8,0,5],[-.8,0,5],[-.8,4.6,5],[.8,4.6,5],[.6,.55,.5],1.6,4.6);w.quad([-.8,2.4,3],[.8,2.4,3],[.8,4.6,4.6],[-.8,4.6,4.6],[.24,.16,.12],1.6,2.7);w.box(0,2.3,4.95,1.25,2.1,.08,d,1);w.box(0,2.34,4.9,1.05,2,.05,[.4,.22,.14],1.4);W.box(0,2.3,4.86,1.02,.035,.03,[3,1.7,.75]);W.box(-.38,3.3,4.85,.06,.06,.06,[.85,.66,.3]);")
r("w.box(0,0,2.15+i*.3,1.5,.16+i*.24,.32,","w.box(0,0,2.15+i*.3,1.58,.16+i*.24,.3,")
# ---- the arrows go. Words do the work
i=s.index("if(S.arrow&&mode==='play'){const a=S.arrow;draw(MS.arrow");j=s.index("}}",i);s=s[:i]+s[j+1:]
i=s.index("const ARR={");j=s.index("\n",i)
s=s[:i]+"""/* what to do next, in words. It shows at the bottom when it changes, and again if you've been wandering a while */
const goal=()=>{if(S.demo||S.chase||S.quiet)return'';if(!S.ch2){if(scn==='cel')return S.c1?'Go back up when you\\'re ready.':'';if(scn==='town')return S.seen?'Get inside the saloon.':'';if(scn!=='sal')return'';return S.money>=100?'Go talk to the man at the bar.':S.door===2?'Go through the door behind his table.':S.sat?'Get to $100. Dolores and Tully can teach you a few things.':'Sit down at the empty chair. You need $100.'}
const out=S.debt&&!S.conf?S.cab?'Go back to the saloon. Look at Nobody\\'s neck.':'Go out the south gate. The cabin is through the trees.':!S.met?'He\\'s upstairs at the hotel.':!S.hc?'Get a haircut. Ask Oscar some questions.':!S.slept?'It\\'s late. You\\'ve got a room at the hotel.':!S.doc?'Go see the doctor, across from the undertaker\\'s.':!S.cutr?'The doctor wants a case of the clear stuff. Ask the man in the corner of the saloon.':'Go tell the judge what Oscar is. Upstairs at the hotel.',up=!S.met||(S.hc&&!S.slept)||(S.slept&&S.doc&&S.cutr);
return{town:()=>out,lob:()=>up&&!S.debt?'Take the stairs up.':out,hall:()=>S.debt&&!S.conf?out:!S.met||(S.slept&&S.doc&&S.cutr)?'He\\'s behind the door at the end of the hall.':S.hc&&!S.slept?S.pen?'Your room is the first door on the left.':'':out,my:()=>S.slept?out:todo(),bsh:()=>S.hc?out:'Sit in the chair when you\\'re ready.',room:()=>'',doc:()=>S.doc?out:'Talk to the doctor.',cab:()=>S.cab?'Get back to town.':S.board?'Talk to the man on the cot.':'Look at the board.',out:()=>S.cab?'Get back to town.':'Follow the path to the lit window.',
sal:()=>S.cab&&!S.conf?'Get close to Nobody. Look at his neck.':S.debt&&!S.conf?out:S.doc&&!S.cutr?S.door>=2?'Go through the door in the corner.':'Talk to the man in the corner.':out,cel:()=>S.cutr?out:S.wall>.9?'There\\'s a light on back there.':'Somebody is humming behind the back wall. Look at the bottles.'}[scn]()};
let gW='',gN=0;function goalTick(dt){const g=goal();if(g!==gW){gW=g;gN=1.4}if(!g||capT>0||dl)return;if((gN-=dt)<0){cap(g,0,4.6);gN=scn==='sal'&&!S.ch2?55:32}}
"""+s[j+1:]
r("if(S.ch2||scn==='cel')S.arrow=ARR[scn]();","goalTick(dt);")
r("function cap(t,big,d=3.2){const c=$('#cap');","function cap(t,big,d=3.2){if(t&&t===gW)gN=32;const c=$('#cap');")
s=re.sub(r"S\.arrow=S\.rich\?\[[^\]]*\]:null","0",s)
s=re.sub(r"S\.arrow=(\[[^\]]*\]|null);","",s);s=re.sub(r";S\.arrow=(\[[^\]]*\]|null)(?=\})","",s)
s=s.replace("quiet:0,arrow:null,corner","quiet:0,corner").replace("{ch2:1,arrow:null,quiet:0","{ch2:1,quiet:0").replace("if(!S.ch2)0}","}")
print([s[m.start()-60:m.end()+50] for m in re.finditer(r"arrow",s) if 'Arrow' not in s[m.start()-3:m.end()]])
# the menu tells you too
r("<div class=\"in\"><h1>Menu</h1>","<div class=\"in\"><h1>Menu</h1><p id=\"mgoal\" style=\"margin:0 0 14px;color:var(--tallow);font-size:22px;line-height:1.25\"></p>")
r("$('#mnote').textContent='Skipping","$('#mgoal').textContent=t?'':goal();$('#mnote').textContent='Skipping")
open(p,'w').write(s)
