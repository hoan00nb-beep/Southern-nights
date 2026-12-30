const st=async n=>{for(let i=0;i<n;i++){step(.05);for(let z=0;z<5;z++)await null}};
const walk=async(tx,tz,maxT=20)=>{let n=0;while(hypot(tx-pl.x,tz-pl.z)>.08&&n<maxT/.05&&mode==='play'){pl.yaw=atan2(tx-pl.x,tz-pl.z);K.KeyW=1;await st(1);n++}K.KeyW=0;return +(n*.05).toFixed(2)};
const waitDown=async()=>{let n=0;while(mode==='play'&&!(S.yl===0&&S.yn===0&&S.yt>.3)&&n<400){await st(1);n++}return +(n*.05).toFixed(2)};
const R=[];void watch();await loop(90,0);R.push(['start',mode,S.yg,+pl.x.toFixed(2),+pl.z.toFixed(2),yHid()]);
/* S1: sit still through two look-ups */await st(400);R.push(['S1 still 20s',mode,S.yg]);
/* S3: creep to the stone, wait, go round it */
let a=await walk(20.45,17.5);R.push(['to M',a,mode,yHid()]);let w=await waitDown();R.push(['waited',w,S.yl,S.yn,+S.yt.toFixed(2)]);
let b=await walk(20.3,16.8)+await walk(19.5,16.75)+await walk(19.0,17.25);render();step(.05);const P=yPts();R.push(['round M to reach',+b.toFixed(2),mode,+pl.x.toFixed(2),+pl.z.toFixed(2),'yn',S.yn,'yl',S.yl,'dist',+hypot(P.hand[0]-pl.x,P.hand[2]-pl.z).toFixed(2),yHid()]);
Object.assign(pl,aim({x:pl.x,y:1.14,z:pl.z},P.hand));step(.05);findUse();R.push(['lock',YD.k,near&&near.l(),$('#cap').textContent]);
/* S4: now stand there and let him look up */
let n=0;while(mode==='play'&&n<300){await st(1);n++}R.push(['S4 stayed in the open',+(n*.05).toFixed(2),mode,S.yg]);await st(80);R.push(['after',mode,mode==='over'?$('#over p').textContent:'',$('#again').textContent]);
if(mode==='over'){$('#again').onclick();await st(40);R.push(['again',mode,S.yg,+pl.x.toFixed(2),+pl.z.toFixed(2),yHid(),YST.textContent,$('#cap').textContent])}
/* S5: rush it from the start */
await waitDown();let c=await walk(20.45,17.5)+await walk(20.3,16.8)+await walk(19.5,16.75)+await walk(19.0,17.25);R.push(['S5 rush',+c.toFixed(2),mode,S.yg,+pl.x.toFixed(2),+pl.z.toFixed(2)]);await st(60);R.push(['S5 after',mode,mode==='over'?$('#over p').textContent:'']);
ERR.push(JSON.stringify(R));window.FCOND=()=>0;
