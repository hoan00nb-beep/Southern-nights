const st=async n=>{for(let i=0;i<n;i++){step(.05);for(let z=0;z<5;z++)await null}};
const R=[];let T0=0;
const walk=async(tx,tz,maxT=20)=>{let n=0;while(hypot(tx-pl.x,tz-pl.z)>.08&&n<maxT/.05&&mode==='play'){pl.yaw=atan2(tx-pl.x,tz-pl.z);K.KeyW=1;await st(1);n++;T0+=.05;if(Math.round(T0*20)%6===0)R.push([+T0.toFixed(2),S.yl,S.yn,+(S.ya||0).toFixed(2),+(S.yw||0).toFixed(2),yHid()?1:0,+pl.x.toFixed(2),+pl.z.toFixed(2)])}K.KeyW=0;return +(n*.05).toFixed(2)};
void watch();await loop(90,0);
let c=await walk(20.45,17.5)+await walk(20.3,16.8)+await walk(19.5,16.75)+await walk(19.0,17.25);R.push(['S5 rush',+c.toFixed(2),mode,S.yg]);
ERR.push(JSON.stringify(R));window.FCOND=()=>0;
