# studio look at the rougarou and skinned Nobody in the graveyard: python3 sv.py out.jpg [html]
import asyncio,base64,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1];HTML=sys.argv[2] if len(sys.argv)>2 else '/home/claude/game3d/index.html'
JS="""async()=>{window.HOLD=1;TST=1;const W=478,H=314,L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
const[g,k,n]=L[5];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(2);cut(1);S.pny=13;S.yo=1;
ROU={x:19.3,z:16.9,y:0,yaw:PI/2,lean:.35,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};
Object.assign(osc,OSC0,{hide:0,ill:0,x:19.3,z:18.1,yaw:PI/2,lean:.05,hp:0,f:FC.raw,rawh:1,cw:1,hglv:null,mo:0,gape:0,smile:.3,aR:[.5,.9,.1],aL:[.2,.3,.1],noeyes:0});
const V=[[20.4,1.75,17.9,[19.3,1.78,16.9],30,0],[20.4,1.75,17.9,[19.3,1.78,16.9],30,1],[20.9,1.72,16.9,[19.3,1.76,16.9],26,0],[20.9,1.72,16.9,[19.3,1.76,16.9],26,.6],[20.7,1.05,18.1,[19.45,1.0,18.1],34,0],[19.9,1.1,19.3,[19.5,1.0,18.1],34,0],[19.9,1.1,16.9,[19.5,1.0,18.1],34,0],[20.5,1.25,16.2,[19.4,1.1,16.9],34,0]];
const c=document.createElement('canvas');c.width=4*W;c.height=2*H;const x=c.getContext('2d');
for(let i=0;i<V.length;i++){const v=V[i];ROU.jaw=v[5];Object.assign(cam,{x:v[0],y:v[1],z:v[2],...aim({x:v[0],y:v[1],z:v[2]},v[3]),fov:v[4],sy:0});await ad(.1);dark*=1.6;render();render();dark/=1.6;x.drawImage(cv,(i%4)*W,(i/4|0)*H,W-2,H-2)}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS)).split(',')[1]));await b.close()
asyncio.run(main())
