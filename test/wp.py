import asyncio,base64,sys,json
from playwright.async_api import async_playwright
PTS=json.loads(sys.argv[1]);OUT=sys.argv[2];VW=int(sys.argv[3]) if len(sys.argv)>3 else 956
JS="""async(P)=>{window.HOLD=1;TST=1;const W=478,H=Math.round(478*innerHeight/innerWidth),L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
const c=document.createElement('canvas');c.width=4*W;c.height=Math.ceil(P.length/4)*H;const x=c.getContext('2d');const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
const[g,k,n]=L[5];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(2);cut(1);S.pny=13;S.yo=1;Object.assign(cam,{x:22,y:1.14,z:17.5,...aim({x:22,y:1.14,z:17.5},[15.2,1.1,17.5]),fov:46,sy:0});
for(let i=0;i<P.length;i++){Object.assign(osc,OSC0,{hide:0,ill:1,x:P[i][0],z:P[i][1],yaw:0,lean:.12,hp:.25});await ad(.1);dark*=1.5;render();render();dark/=1.5;x.drawImage(cv,(i%4)*W,(i/4|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(P[i].join(','),(i%4)*W+4,(i/4|0)*H+12)}
return c.toDataURL('image/jpeg',.88)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':VW,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,PTS)).split(',')[1]));await b.close()
asyncio.run(main())
