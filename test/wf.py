# film the graveyard penny scene: python3 wf.py <start> <n> <dt> out.jpg [html]
import asyncio,base64,sys
from playwright.async_api import async_playwright
ST,N,DT,OUT=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4];HTML=sys.argv[5] if len(sys.argv)>5 else '/home/claude/game/index.html'
JS="""async([ST,N,DT])=>{window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const W=478,H=314,L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
const c=document.createElement('canvas');c.width=4*W;c.height=Math.ceil(N/4)*H;const x=c.getContext('2d');const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>1){ad.h=0;dlgFull();dlgEnd(0)}}};
const[g,k,n]=L[5];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(2);watch();let t=0;await ad(ST);t=ST;const log=[];
for(let i=0;i<N;i++){dark*=1.5;render();render();dark/=1.5;x.drawImage(cv,(i%4)*W,(i/4|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(1)+' '+mode+' osc '+osc.x.toFixed(1)+','+osc.z.toFixed(1)+' hide'+osc.hide,(i%4)*W+4,(i/4|0)*H+12);await ad(DT);t+=DT}
return c.toDataURL('image/jpeg',.88)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,[ST,N,DT])).split(',')[1]));await b.close()
asyncio.run(main())
