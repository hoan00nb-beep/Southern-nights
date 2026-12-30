# look at the details copy: python3 det.py out.jpg
import asyncio,base64,sys,json
from playwright.async_api import async_playwright
OUT=sys.argv[1];HTML='/home/claude/gamedet/index.html'
JS="""async()=>{window.HOLD=1;TST=1;const W=636,H=418;
let hh=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.6){hh=0;dlgFull();dlgEnd(0)}}};
const c=document.createElement('canvas');c.width=3*W;c.height=4*H;const x=c.getContext('2d');let n=0;const info=[];
const shot=(lab,br=1.4)=>{dark*=br;render();render();dark/=br;x.drawImage(cv,(n%3)*W,(n/3|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='13px sans-serif';x.fillText(lab+' ['+scn+'] p'+dTL.p.length,(n%3)*W+4,(n/3|0)*H+14);n++};
const look=(p,t,f=50)=>Object.assign(cam,{x:p[0],y:p[1],z:p[2],...aim({x:p[0],y:p[1],z:p[2]},t),fov:f,sy:0});
const to=async(s,X,Z,Y)=>{try{const p=go(s,X,Z,Y);await ad(3);await Promise.race([p,ad(1)])}catch(e){info.push('go '+s+' '+e)}cut(0);mode='play';Object.assign(pl,{x:X,z:Z,yaw:Y});dTL.px=X;dTL.pz=Z};
document.querySelector('#new,#start,[data-new]')?.click?.();
// start a fresh game quickly through the menu's first skip, then walk the scenes by hand
{const L=[];for(let g=0;g<JG.length;g++)for(const[k,nm]of JG[g][1])if(k!=='cash')L.push([g,k,nm]);const[g,k]=L[5];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(2.5);cut(0);mode='play'}
info.push('start '+scn);
// town
Object.assign(pl,{x:10,z:12,yaw:-1.2});dTL.px=10;dTL.pz=12;for(const k of['swirl','tumble'])dTL.t[k]=0;await ad(.2);for(let i=0;i<30;i++){pl.x-=.12;await ad(.05)}await ad(1.5);
info.push('town sw '+!!dTL.sw+' tw '+!!dTL.tw+' fp '+dTL.fp.length);
if(dTL.sw)look([dTL.sw.x+2,1.2,dTL.sw.z+2],[dTL.sw.x,.5,dTL.sw.z]);shot('dust swirl');
if(dTL.tw)look([dTL.tw.x+2.5,1.1,dTL.tw.z+2.5],[dTL.tw.x,.3,dTL.tw.z]);shot('tumbleweed');
look([pl.x+2.5,1.7,pl.z+.5],[pl.x+1.2,0,pl.z],50);shot('footprints');
look([-6.9,2.7,11.6],[-8.8,2.62,13.4],16);shot('crow');
await to('sal',0,0,PI);look([.5,1.6,-3.2],[.5,1.9,-6.5],50);shot('saloon shelf glints',1);look([4,1.5,-2.5],[1.9,1.2,-4.5],30);shot('bar glasses',1);
for(let i=0;i<14;i++){pl.x+=.1;await ad(.05)}look([pl.x+1.2,.5,pl.z+1.2],[pl.x,.05,pl.z],50);shot('sawdust');
await to('doc',0,-1,PI);look([0,1.7,-1.6],[.1,1.75,-3.27],50);shot('doc shelf glints',1);
await to('bsh',0,2,PI);await ad(4);info.push('bre '+JSON.stringify(osc.bre&&osc.bre.map(v=>+v.toFixed(2)))+' brm '+osc.brm);if(osc.bre)look([osc.bre[0]+1.1,.6,osc.bre[2]+1.1],[osc.bre[0],.1,osc.bre[2]],50);shot('broom dust',1.2);
await to('out',-20,29.5,-PI/2);for(let i=0;i<40;i++){dTL.t.bub=0;await ad(.1)}info.push('gn '+JSON.stringify(dTL.gn));look([pl.x,1.3,pl.z],[pl.x-4,0,pl.z+1],55);shot('swamp bubbles, gnats',1.8);
Object.assign(pl,{x:20,z:24});for(let i=0;i<30;i++){dTL.t.leaf=0;await ad(.2)}tm=Math.ceil(tm/4.19)*4.19+1.05;look([pl.x,1.5,pl.z],[pl.x+5,1.6,pl.z+3],60);shot('leaves, fireflies',1.8);
await to('lob',0,2,PI);const L0=[];await ad(.2);shot('lobby (soot, moths)',1);
return JSON.stringify({info,err:[dTL.err,dTL.err2],img:c.toDataURL('image/jpeg',.9)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:print('LOG',m.text[:300]) if 'amb' in m.text else None)
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    o=json.loads(await g.evaluate(JS));print(o['info'],o['err'])
    open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())
