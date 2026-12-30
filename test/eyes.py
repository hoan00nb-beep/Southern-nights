# before/after of the eye test on eight faces: python3 eyes.py out.jpg
import asyncio,base64,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1];HTML='/home/claude/gameeyes/index.html'
JS="""async()=>{window.HOLD=1;TST=1;const W=300,H=340,L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
const[g,k,n]=L[5];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(2);cut(1);S.pny=13;S.yo=1;ROU=null;
const KS=['own','dol','tul','cor','abel','pell','cobb','hale'];
const c=document.createElement('canvas');c.width=8*W;c.height=2*H;const x=c.getContext('2d');const info=[];
for(let r=0;r<2;r++){HOOD=r;for(let i=0;i<KS.length;i++){
Object.assign(osc,OSC0,{hide:0,ill:0,x:19.3,z:18.1,yaw:PI/2,lean:0,hp:0,f:FC[KS[i]],noeyes:0,stare:1,blink:0});
const v=[20.25,1.66,18.1,[19.3,1.66,18.1],21];Object.assign(cam,{x:v[0],y:v[1],z:v[2],...aim({x:v[0],y:v[1],z:v[2]},v[3]),fov:v[4],sy:0});await ad(.1);const hp=headPos(osc);Object.assign(cam,aim(cam,hp));dark*=1.7;render();render();dark/=1.7;
const sx=(cv.width-cv.height*W/H)/2;x.drawImage(cv,sx,0,cv.height*W/H,cv.height,i*W,r*H,W-2,H-2);if(!r)info.push(KS[i]+' '+typeof FC[KS[i]].skin)}}
return JSON.stringify({info,img:c.toDataURL('image/jpeg',.92)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    import json
    o=json.loads(await g.evaluate(JS));print(o['info'])
    open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())
