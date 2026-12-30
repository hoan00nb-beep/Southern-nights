p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r("class Geo{constructor(){this.v=[]}","class Geo{constructor(){this.v=[]}\nquadUV(a,b,c,d,k,u0,v0,u1,v1){const P=[a,b,c,d].map(p=>xf(bm,p)),n=norm(cross(sub(P[1],P[0]),sub(P[3],P[0]))),t=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]];for(const i of[0,1,2,0,2,3])this.v.push(...P[i],...n,...t[i],...k)}")
r("tex('want',64,80,","""/* what's written on his jars */
tex('jlab',512,1024,(x,w,h)=>{const L=[['Property of','Dr. Abrams'],['Formaldehyde'],['Arsenic'],['Teeth,','assorted'],['Zinc','chloride'],['Fingers'],['R. T. Mabry'],['Delia Farr']];L.forEach((l,n)=>{const X=n%2*256,Y=(n>>1)*256;x.save();x.translate(X,Y);x.beginPath();x.rect(0,0,256,256);x.clip();x.fillStyle=n?'#c3b48c':'#d6c9a3';x.fillRect(0,0,256,256);let q=n*97+13;const R_=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<46;i++){x.fillStyle=`rgba(${n?70:90},${n?44:60},20,${.05+.1*R_()})`;x.beginPath();x.ellipse(R_()*256,R_()*256,6+R_()*30,4+R_()*18,R_()*3,0,7);x.fill()}x.strokeStyle='#3a2416';x.lineWidth=5;x.strokeRect(14,14,228,228);x.lineWidth=2;x.strokeRect(24,24,208,208);x.fillStyle='#241409';x.textAlign='center';const T=(t,y,z,f='Fell')=>{x.font=z+'px '+f+',Georgia,serif';while(x.measureText(t).width>196){z-=2;x.font=z+'px '+f+',Georgia,serif'}x.fillText(t,128,y)};
if(!n){T(l[0],72,34);T(l[1],118,54);x.fillRect(60,134,136,3);T('One spoonful.',172,30);T('No more than that.',206,30)}else{const y=l.length>1?116:140;T(l[0],y,54);if(l[1])T(l[1],y+54,50);if(n===2){x.font='30px serif';x.fillRect(98,170,60,3);T('Poison',208,34)}else if(n>5){x.fillRect(98,170,60,3);T('Whole',206,30)}else x.fillRect(98,l[1]?192:168,60,3)}x.restore()})},false);
tex('want',64,80,""")
# ---- he never thought you'd come back
i=s.index("p.ges=0;shake();if(await q('Did you get it?',['Here you go','Not yet'])!==0)");j=s.index("/* you say it, and he stops doing the voice */",i)
s=s[:i]+"""p.ges=0;p.smile=.05;S.quiet=1;A.drone(.05,.5);const y0=p.yaw;await wait(1.1);await tween(.35,t=>p.lens=t);await q('You came back.');await wait(.6);
await q('I mean, of course you did. I\\'d hoped you would.',['I got it','You look surprised']).then(async k=>{if(k===1)await q('Do I? I don\\'t sleep much.')});
S.show='elx';A.s('glass',.6,1.1);await wait(1.5);S.show=0;await q('You found it. In the dark.');await wait(.5);
/* he doesn't drink it. He doesn't even look at it */
const px=p.x,pz=p.z,ty=atan2(DJ[0]-px,DJ[2]-pz);p.walk=1;await tween(.9,t=>{p.yaw=y0+angd(y0,ty)*min(1,t*1.6);p.x=lerp(px,1.3,t);p.z=lerp(pz,-1.38,t);p.ph+=dtNow*7});p.walk=0;p.aR=[1.05,.7,-.05,0,0,0,.6];await wait(.55);S.dj=1;A.s('glass',.4,.9);await wait(.35);p.aR=null;{const y1=p.yaw,x1=p.x,z1=p.z;p.walk=1;await tween(.9,t=>{p.yaw=y1+angd(y1,y0)*t;p.x=lerp(x1,px,t);p.z=lerp(z1,pz,t);p.ph+=dtNow*7});p.walk=0}await tween(.4,t=>p.lens=1-t);
await q('He didn\\'t trouble you any?',['He tried','No']).then(k=>q(k?'Good. That\\'s good. He can be particular about company.':'Well. You look all in one piece to me.'));
await tween(.8,t=>p.smile=lerp(.05,.75,t));p.ges=1;S.quiet=0;A.drone(0,.6);await q('For your trouble.');S.money+=KEYP;S.el=3;A.cash();hud();save();await say('','He counts out $'+KEYP+'.');return bye('I never told him it was dark down there.')}
"""+s[j:]
r("await q('He\\'s right across the street. I\\'d go, but I\\'d rather not be out there tonight.');","await q('He\\'s right across the street. I\\'d go, but I\\'d rather not be out there tonight.');await q('Read the label. He keeps a good many jars, and mine\\'s got my name on it.');")
r("const asDoc=()=>","const DJ=[1.86,.945,-1.52],asDoc=()=>")
r("if(scn==='doc')person(kell);","if(scn==='doc'){person(kell);if(S.dj||S.el===3&&!S.pk)elxD(mul(T(...DJ),RY(.5)),S.ec,0,.05)}")
open(p,'w').write(s)
