import asyncio,json,base64,sys
from playwright.async_api import async_playwright
MODE=sys.argv[1] if len(sys.argv)>1 else 'yes'
JS="""async(MODE)=>{window.HOLD=1;TST=1;let hh=0;window.LL=[];window.WANT=[];
const GC=document.createElement('canvas');GC.width=6*478;GC.height=1500;const GX=GC.getContext('2d');let GN=0;const shot=t=>{const d0=dark;dark*=1.5;render();render();dark=d0;GX.drawImage(cv,(GN%6)*478,(GN/6|0)*300,476,298);GX.fillStyle='#fff';GX.font='12px sans-serif';GX.fillText(t.slice(0,70),(GN%6)*478+4,(GN/6|0)*300+12);GN++};
let auto=1,last='';const ad=window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.5){hh=0;const t=(dl.who||'me')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' / ')+']':'');LL.push(t);if(GN<4)shot(dl.text);let c=0;if(dl.opts){const w=WANT.find(x=>dl.opts.includes(x));c=w?dl.opts.indexOf(w):dl.opts.length-1}dlgFull();dlgEnd(c)}}};
const fin=async(p,m=60)=>{let d=0;Promise.resolve(p).then(()=>d=1);for(let i=0;i<m*4&&!d;i++)await ad(.25);await ad(.4)};
const B={money:200,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1};
const toHer=async()=>{go('out',path(26),26,-PI/2);await ad(3);pl.x=-13;pl.z=swT(-13);for(let i=0;i<200&&!(S.si&&S.si.s);i++)await ad(.1);const q=S.si;for(let i=0;i<300&&mode==='play'&&!dl;i++){const dx=q.x-pl.x,dz=q.z-pl.z,d=Math.hypot(dx,dz);pl.yaw=Math.atan2(dx,dz);if(d>4.2){pl.x+=dx/d*.25;pl.z+=dz/d*.25}await ad(.1);if(S.cut||dl)break}};
if(MODE==='gate'){run2={...B,tl:2,hq:1,lmp:1};resume();await ad(1);scn='out';Object.assign(MP[4],{hide:0,f:FC.raw,rawh:1,hglv:null,cw:1,h:1.1,seam:0,pose:'stand',mo:1,smile:1.35});S.chase=1;let d=0;hunted().then(()=>d=1);for(let i=0;i<700&&!d;i++){await ad(.1);if(i>110&&i%9===0&&GN<12)shot('t='+(i/10).toFixed(1))}LL.push('conf '+S.conf+' snp '+S.snp+' scn '+scn);openJour();LL.push([...document.querySelectorAll('#jin h3,#jin p')].map(e=>e.textContent).join(' | '));shutMenu();return JSON.stringify({LL,img:GC.toDataURL('image/jpeg',.88)})}
run2={...B};resume();await ad(1);WANT=[MODE==='yes'?'I\\'ll get it':'No'];await toHer();const settle=async(m=900)=>{for(let i=0;i<m&&mode!=='play'&&mode!=='over';i++){await ad(.1);if(i%(+window.EV||6)===3&&GN<30)shot('t='+(i/10).toFixed(1)+' m'+(S.si?S.si.m:'')+' '+scn)}await ad(.5)};await settle();
LL.push('hq '+S.hq+' mode '+mode+' scn '+scn+' cap: '+document.querySelector('#cap').textContent+(mode==='over'?' OVER: '+document.querySelector('#over,#ov,.over')?.textContent?.slice(0,80):''));shot('after');
if(MODE==='yes'){for(let i=0;i<120;i++)await ad(.1);LL.push('stood by her 12 s: mode '+mode+' up '+S.si.up+' k '+S.si.k.toFixed(2)+' cap: '+document.querySelector('#cap').textContent);shot('waiting');
 go('room',-2,2.2,PI-.5);await settle();await ad(2);WANT=['You got anything for sale?','Buy it for $50'];LL.push('--- upstairs: '+USE.room.filter(u=>!u.on||u.on()).map(u=>u.l()).join(' | '));const u=USE.room.find(u=>(!u.on||u.on())&&/Tell him|Talk/.test(u.l()));if(u){u.f();await settle()}LL.push('lmp '+S.lmp+' money '+S.money);
 WANT=['Give it to her'];await toHer();for(let i=0;i<900&&S.lmp!==3;i++){await ad(.1);if(i%50===30&&GN<12)shot('giving')}await settle();await ad(4);LL.push('lmp '+S.lmp+' cap: '+document.querySelector('#cap').textContent)}
return JSON.stringify({LL,img:GC.toDataURL('image/jpeg',.88)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+(sys.argv[2] if len(sys.argv)>2 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    r=json.loads(await g.evaluate(JS,MODE));print('\n'.join(r['LL']));print('ERR',E)
    open(f'/tmp/sir2_{MODE}'+('_old' if len(sys.argv)>2 else '')+'.jpg','wb').write(base64.b64decode(r['img'].split(',')[1]));await b.close()
asyncio.run(main())
