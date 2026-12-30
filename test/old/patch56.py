p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("rip:0,jk:0,","rip:0,jk:0,ps:0,")
r("jk:S.jk};","jk:S.jk,ps:S.ps};")
r("SC.lob=scene((G,sign,col)=>{","""/* an old wanted poster. They had everything but the face */
tex('wantJ',256,340,(x,w,h)=>{fill(x,'#cdbb90',w,h);for(let i=0;i<70;i++){x.fillStyle=`rgba(${random()<.7?'96,66,30':'240,226,180'},${R(.03,.11)})`;x.beginPath();x.ellipse(R(0,w),R(0,h),R(10,60),R(6,34),R(0,3),0,7);x.fill()}
const e=x.createRadialGradient(w/2,h/2,90,w/2,h/2,215);e.addColorStop(0,'rgba(70,40,14,0)');e.addColorStop(1,'rgba(70,40,14,.55)');x.fillStyle=e;x.fillRect(0,0,w,h);
x.textAlign='center';x.textBaseline='middle';const T=(t,y,z,c,m)=>{x.font=`bold ${z}px Georgia,serif`;x.fillStyle=c;x.fillText(t,w/2,y,m)};T('WANTED',40,56,'#2c1a10',224);x.fillStyle='#2c1a10';x.fillRect(20,72,w-40,3);x.fillRect(20,78,w-40,1.5);
/* the picture: a hat, a collar, and nothing in between */x.fillStyle='#b9a57a';x.fillRect(56,92,144,146);x.strokeStyle='#2c1a10';x.lineWidth=3;x.strokeRect(56,92,144,146);x.save();x.beginPath();x.rect(58,94,140,142);x.clip();const K='#33231a',el=(a,b,c,d)=>{x.beginPath();x.ellipse(a,b,c,d,0,0,7);x.fill()};x.fillStyle=K;x.beginPath();x.moveTo(60,240);x.quadraticCurveTo(70,206,106,198);x.lineTo(150,198);x.quadraticCurveTo(186,206,196,240);x.fill();x.fillRect(99,102,58,34);el(128,137,47,7);x.fillStyle='#d9caa2';x.beginPath();x.ellipse(128,167,25,33,0,0,7);x.fill();x.fillRect(118,190,20,12);x.strokeStyle='rgba(51,35,26,.75)';x.lineWidth=2;x.beginPath();x.ellipse(128,167,25,33,0,.05,PI-.05);x.stroke();x.fillStyle=K;el(128,137,47,7);x.restore();
T(RIPN.toUpperCase(),264,34,'#8a1a14',228);T('LIKENESS UNKNOWN',291,17,'#2c1a10',216);T('REWARD  $1,000',316,24,'#2c1a10',220);
/* folds, tears, a corner gone */x.fillStyle='rgba(60,36,14,.28)';x.fillRect(0,168,w,2);x.fillRect(127,0,2,h);spk(x,w,h,1500,.2,2);x.globalCompositeOperation='destination-out';x.beginPath();x.moveTo(w,h);x.lineTo(w-46,h);x.lineTo(w-34,h-13);x.lineTo(w-18,h-17);x.lineTo(w-12,h-34);x.lineTo(w,h-40);x.fill();x.beginPath();x.moveTo(0,118);x.lineTo(9,124);x.lineTo(0,133);x.fill();x.globalCompositeOperation='source-over'},false);
SC.lob=scene((G,sign,col)=>{""")
r("/* desk, keys, ledger, bell */","""/* small, off to the side of the keys. You have to be standing there to notice it */
{const P=G('wantJ'),c=[.86,.82,.74];at(mul(T(.62,1.72,-4.965),RZ(-.045),Sc(.42)),()=>{P.quad([-.5,-.66,.02],[.5,-.66,.045],[.5,.66,.0],[-.5,.66,.0],c,1,1);for(const[a,b]of[[-.45,.61],[.45,.61],[-.45,-.6]])W.box(a,b,.018,.03,.03,.02,[.32,.29,.26])})}
/* desk, keys, ledger, bell */""")
r("lob:[{x:-1.6,z:-3,r:2.4,","lob:[{x:.9,z:-4.6,r:2,l:()=>'Look at the poster',f:async()=>{cut(1);const c={x:.64,y:1.73,z:-4.2};await camTo(.9,{...c,yaw:PI,pitch:-.01,fov:50,sy:-.12});await wait(.4);if(S.rip)await say('','I could fill that face in for them now.');else await say('',RIPN+'. They left the face blank.');if(!S.ps){S.ps=1;save()}await back(.5);cut(0)}},{x:-1.6,z:-3,r:2.4,")
r("cap('Who\\'s '+RIPN+'?',0,4);return}","cap(S.rip?'I know who that is now.':S.ps?'That\\'s the name on the poster at the hotel.':'Who\\'s '+RIPN+'?',0,4);return}")
open(p,'w').write(s)
