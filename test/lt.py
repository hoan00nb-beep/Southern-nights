import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];let lc='';const B={money:200,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bg:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,tl:2,el:1,cat:1,clue:{},q:{}};
const ad=async(s,ch)=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null;if(dl){out.push('  '+$('#dlg h2').textContent+': '+dl.text);const o=dl.opts||[];let k=o.findIndex(t=>ch&&ch.test(t));dlgFull();dlgEnd(k<0?0:k)}const c=$('#cap').textContent;if(c&&c!==lc){lc=c;out.push('  cap: '+c)}}};
const play=async(t=60,ch)=>{let i=0;await ad(.3,ch);while(mode!=='play'&&mode!=='over'&&i++<t*2)await ad(.5,ch)};
run2={...B,lmp:1};resume();await ad(1);void go('mor',0,5.35,PI);await ad(2);await ad(1);await play();out.push('after fire lmp'+S.lmp+' mode '+mode);
await ad(30);out.push('waited 30s, mode '+mode);
let ok=0;for(let k=0;k<8&&!MO.got;k++){const q=JSP[k];pl.x=clamp(q[0],-3.6,3.6);pl.z=max(-6.6,q[2]+.0);const f=q[0]>4?1:0;if(abs(q[0])>4){pl.x=q[0]>0?3.4:-3.4;pl.z=q[2]}else{pl.x=q[0];pl.z=-6.5}pl.yaw=atan2(q[0]-pl.x,q[2]-pl.z);morUse();if(near){near.f();await play(10);ok++}else out.push('no prompt jar '+k)}
out.push('read '+ok+' got '+MO.got);pl.x=0;pl.z=5.6;pl.yaw=0;morUse();out.push('ladder: '+(near&&near.l()));near.f();await ad(3);await play();out.push('up '+scn+' el'+S.el+' fire '+S.fire);
// come back mid way: he should still be lying there
S.el=1;void go('mor',0,5.35,PI);await ad(3);out.push('back down lmp'+S.lmp+' tip '+UT.tip+' mode '+mode);await ad(3);out.push('still '+mode);
// save and load
const sn=snap();run2=JSON.parse(JSON.stringify(sn));resume();await ad(2);out.push('loaded lmp'+S.lmp+' '+scn);
// normal undertaker again after a new game
run2={...B,sv:0};resume();await ad(1);void go('mor',0,5.35,PI);await ad(3);morUse();out.push('no lantern: '+(near&&near.l())+' tn '+UT.tn+' tip '+UT.tip+' coat '+UT.coat.map(v=>v.toFixed(2)));
// siren, hold on to it
const meet=async()=>{void go('out',path(26),26,-PI/2);await ad(3);pl.x=-13;pl.z=swT(-13);for(let i=0;i<300&&!(S.si&&S.si.s);i++)await ad(.1);let i=0;while(mode==='play'&&i++<900){const q=S.si;pl.yaw=atan2(q.x-pl.x,q.z-pl.z);const d=hypot(q.x-pl.x,q.z-pl.z);if(d>4.1){pl.x+=(q.x-pl.x)/d*.12;pl.z+=(q.z-pl.z)/d*.12}await ad(.05,window.CH)}};
run2={...B,lmp:1};resume();await ad(1);window.CH=/Hold/;await meet();await play(60,/Hold/);out.push('held: '+mode+' '+$('#over p').textContent+' | '+$('#again').textContent);$('#again').click();await ad(3);out.push('again '+scn+' '+mode+' lmp'+S.lmp+' lh'+S.lh+' hg'+S.hg);
window.CH=/Give/;await meet();await play(80,/Give/);await ad(3);out.push('gave: '+mode+' lmp'+S.lmp+' hg'+S.hg+' z');
const x0=pl.x;await ad(60);out.push('60s in the water: '+mode+' singing '+!!SING.on+' k '+S.si.k);
void go('room',-2,2.2,PI-.5);await ad(3);out.push('judge holds '+rider.hold+', for sale '+lanSale());
void go('mor',0,5.35,PI);await ad(3);morUse();out.push('undertaker after giving it away: '+(near&&near.l()));
return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(700);print(await g.evaluate(JS));await b.close()
asyncio.run(main())
