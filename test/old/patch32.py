p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---- stones with writing on them. All cut the same way, all worn
i=s.index("tex('grave',128,128");j=s.index("\n",i)
s=s[:i]+"""const gTex=(name,L,chip)=>tex(name,128,128,(x,w,h)=>{fill(x,'#9a938a',w,h);for(let i=0;i<16;i++){x.fillStyle=`rgba(${pick(['50,60,40','40,34,30','190,180,160'])},${R(.06,.2)})`;x.beginPath();x.ellipse(R(0,w),R(0,h),R(6,30),R(4,18),R(0,3),0,7);x.fill()}x.textAlign='center';for(const[t,y,f,X]of L){x.font=f+'px Georgia,serif';if(X!=null)x.textAlign='left';x.fillStyle='rgba(225,215,195,.35)';x.fillText(t,(X??64)+1,y+1.4,116);x.fillStyle='rgba(38,32,28,.86)';x.fillText(t,X??64,y,116)}spk(x,w,h,1500,.34,3);if(chip){for(let i=0;i<64;i++){const X=66+i,Y=X<87?20:X<110?35:49;x.clearRect(X,0,1,Y+R(-1.5,1.5))}}},false);
gTex('gFin',[['THOMAS',40,'bold 17'],['FINCH',60,'bold 17'],['Aged 19',84,'13']]);gTex('gShf',[['SHERIFF',42,'bold 18'],['W. DUNN',63,'bold 16'],['Rode south',88,'italic 12']]);gTex('gTut',[['AMOS TUTTLE',44,'bold 15'],['1833 - 1870',64,'12'],['He looked.',92,'italic 14']]);gTex('gMar',[['IDA MARSH',46,'bold 16'],['1802 - 1870',68,'13'],['At rest',92,'italic 12']]);gTex('gRr',[['SEVEN MEN',46,'bold 16'],['OF THE',64,'11'],['RAILROAD',84,'bold 16']]);gTex('gOld',[['. . A',46,'bold 15'],['1 8',72,'12']]);gTex('gPru',[['PRUDENCE',44,'bold 15'],['HOBBS',63,'bold 15'],['1851 - 1869',86,'12']]);gTex('gAbr',[['DR. ABRAMS',34,'bold 17',9],['Died 1871',70,'13'],['He never turned',94,'italic 10'],['anybody away',107,'italic 10']],1);"""+s[j:]
# ---- take the loose stones off the undertaker's front
i=s.index("for(const[z,a,h]of[[13.15,");j=s.index("col(12.55,13.5,12.8,16.2);",i)+len("col(12.55,13.5,12.8,16.2);")
s=s[:i]+"yard(G,sign,col,fence);"+s[j:]
r("fence(13.5,12.5,13.5,17);yard(","fence(13.5,12.5,13.5,13.9);fence(13.5,15.7,13.5,19.4);fence(13.5,19.4,23,19.4);fence(23,12.6,23,19.4);fence(21,12.6,23,12.6);yard(")
r("const track0=(w,z,E,L=46)=>","""/* the graveyard. [x, z, height, lean, texture, what you read, kind] */
const GR=[[15.7,13.35,.9,.05,'gFin','"Thomas Finch. Aged 19." The dirt\\'s still soft.'],[18,13.3,1.05,-.03,'gShf','"Sheriff W. Dunn. Rode south." Nobody ever dug under this one.'],[20.6,13.4,.85,.08,'gMar','"Ida Marsh. 1802 to 1870. At rest."'],
[15.8,16.7,.8,-.07,'gPru','"Prudence Hobbs. 1851 to 1869."'],[18.2,16.6,.95,.04,'gTut','"Amos Tuttle. 1833 to 1870. He looked."'],[20.7,16.6,1,.02,'gRr','"Seven men of the railroad." It doesn\\'t give their names.'],
[16.1,18.35,.55,.1,'','It\\'s a board, not a stone. "Beau. Good dog."','dog'],[18.5,18.4,.8,-.1,'gOld','This one\\'s too worn down to read.'],[20.9,18.35,.8,.06,'gAbr','"Dr. Abr..." The rest is broken off. "Died 1871."','chip']];
const yard=(G,sign,col,fence)=>{const W=G('white'),w=G('wood'),d=G('dirt');for(const[x,z,h,a,t,,k]of GR){d.quad([x-1.75,.03,z+.42],[x-.15,.03,z+.42],[x-.15,.03,z-.42],[x-1.75,.03,z-.42],[.5,.36,.31],1,.5);weeds(w,x-.1,z+.4,4,x*3|0);weeds(w,x+.1,z-.35,3,z*5|0);
at(mul(T(x,0,z),RY(-PI/2+a),RX(-.05-abs(a)*.5),RZ(a*.6)),()=>{if(k==='dog'){w.box(0,0,0,.07,.62,.05,[.42,.3,.22]);w.box(0,.34,.03,.46,.17,.03,[.5,.37,.27],1.4);return}
if(k==='chip'){W.box(0,0,0,.62,.5,.13,[.42,.39,.36]);W.box(-.145,.5,0,.33,.27,.13,[.42,.39,.36]);W.box(.06,.5,0,.085,.16,.13,[.36,.33,.31]);W.box(.15,.5,0,.1,.075,.13,[.34,.31,.29]);at(mul(T(.5,.02,.32),RY(.7),RX(.5)),()=>W.box(0,0,0,.24,.2,.12,[.4,.37,.34]))}else stone(W,h,[.46,.43,.4]);sign(t,0,.06,.071,.54,k==='chip'?.7:h*.72)});col(x-.12,x+.12,z-.32,z+.32)}
/* one that's already been dug */
W.quad([21.35,.035,15.35],[22.6,.035,15.35],[22.6,.035,14.55],[21.35,.035,14.55],[.012,.008,.008]);at(T(22.05,0,14.05),()=>w.lathe([[.62,0],[.4,.26],[.001,.38]],8,[.36,.24,.19]));w.box(21.6,.0,14.2,.04,1.1,.04,[.4,.29,.2]);col(21.35,22.6,13.6,15.35);
for(const z of[13.9,15.7])w.box(13.5,0,z,.2,2.5,.2,[.28,.19,.16]);w.box(13.5,2.45,14.8,.14,.12,2.1,[.28,.19,.16]);at(T(19.3,0,14.85),()=>{w.box(0,0,0,.09,2.1,.09,[.26,.18,.15]);w.box(-.17,2,0,.4,.06,.06,[.26,.18,.15]);W.lathe([[.001,1.62],[.07,1.64],[.075,1.8],[.03,1.94]],7,[1.7,1.35,.75])});col(19.22,19.38,14.77,14.93);tree(w,22.3,18.7,5.4,7);col(22,22.6,18.4,19)};
const track0=(w,z,E,L=46)=>""")
# yard needs tree/weeds/stone, which are defined just above. Iron gate: chained in chapter one, open after
i=s.index("{const q=S.stn||0,M=mul(T(12.6,");j=s.index("if(!S.hotel&&S.winL>.5)",i)
s=s[:i]+"if(cam.z>3){const M=mul(T(13.5,0,13.98),RY(yardOpen()?1.35:0));for(let i=0;i<8;i++)draw(MS.cube,'white',mul(M,T(0,.08,.1+i*.215),Sc(.028,1.75+(i%2)*.1,.028)),[.09,.075,.075]);for(const y of[.3,1.45])draw(MS.cube,'white',mul(M,T(0,y,.86),Sc(.032,.045,1.62)),[.09,.075,.075])}"+s[j:]
r(",stoneM=mk(g=>stone(g,.92)),stoneT=mk(g=>g.quad([-.27,.06,.068],[.27,.06,.068],[.27,.72,.068],[-.27,.72,.068]))","")
i=s.index("/* the stone that's facing the wrong way */");j=s.index("/* down in the cellar */",i)
s=s[:i]+"""/* reading the stones. Nobody points at any of them */
const yardOpen=()=>S.ch2&&!S.chase;
async function readGrave(g){cut(1);const[x,z,h,,,t,k]=g,c={x:x-1.15,y:k==='dog'?.85:1.02,z};await camTo(.6,{...c,...aim(c,[x,k==='dog'?.42:.44,z]),fov:46,sy:-.16});await say('',t);if(k==='chip'){S.stone=1;save()}await back(.5);cut(0)}
"""+s[j:]
i=s.index("{x:12.5,z:14.2,y:.5,r:2.1,l:()=>'Look at the stones',f:stones}");j=i+len("{x:12.5,z:14.2,y:.5,r:2.1,l:()=>'Look at the stones',f:stones}")
s=s[:i]+"{x:13.4,z:14.8,y:1,r:2.2,l:()=>'Try the gate',on:()=>!yardOpen(),f:()=>{A.door();note('The graveyard. It\\'s chained shut.')}},{x:21.9,z:14.9,y:0,r:1.9,l:()=>'Look in the hole',on:yardOpen,f:()=>note('An empty one. It\\'s already dug, and there\\'s no stone for it yet.')},...GR.map(g=>({x:g[0],z:g[1],y:.5,r:1.75,l:()=>g[6]==='dog'?'Read the board':'Read the stone',on:()=>pl.x<g[0]-.1,f:()=>readGrave(g)}))"+s[j:]
r("S.stn=S.stone;","");r("REVEAL&&!S.stone?[12.3,1.7,14.2]","REVEAL&&!S.stone?[13.5,2.9,14.8]")
r(",stn:0,",",")
# walking in and out of it
r("if(pl.z>14.6&&S.debt&&!S.conf){go('out'","if(pl.x>12.9)return;if(pl.z>14.6&&S.debt&&!S.conf){go('out'")
r("pl.x=clamp(pl.x,-13,13);pl.z=clamp(pl.z,-13.3,16.5)","const yd=yardOpen()&&pl.x>12.6;pl.x=clamp(pl.x,-13,yardOpen()&&pl.z>13.2?22.7:13);pl.z=clamp(pl.z,-13.3,yd&&pl.x>13.2?19:16.5)")
r("(S.ch2?.65:.32)*wl])}","(S.ch2?.65:.32)*wl]);if(S.ch2&&cam.x>7&&cam.z>8)li.push([19.1,1.8,14.85,7.5,1.35*fl,1.05*fl,.6*fl])}")
open(p,'w').write(s)
