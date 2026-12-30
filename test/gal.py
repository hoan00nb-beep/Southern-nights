import asyncio,base64,sys
from playwright.async_api import async_playwright
A,B,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];HTML=sys.argv[4] if len(sys.argv)>4 else '/home/claude/game/index.html'
JS="""async([A,B])=>{window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const T=[1.5,5,9,14,20,28],W=318,H=210,L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const M=L.slice(A,B);
const c=document.createElement('canvas');c.width=6*W;c.height=M.length*H;const x=c.getContext('2d');const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>1){ad.h=0;dlgFull();dlgEnd(0)}}};
for(let j=0;j<M.length;j++){const[g,k,n]=M[j];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();const b=document.querySelector(`[data-j="${k}"]`);if(!b)continue;b.click();let t=0;for(let i=0;i<6;i++){await ad(T[i]-t);t=T[i];dark*=1.4;render();render();dark/=1.4;x.drawImage(cv,i*W,j*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText((A+j)+' '+n+' '+t+' '+scn+' '+mode,i*W+4,j*H+12)}}
return c.toDataURL('image/jpeg',.88)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':912,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,[A,B])).split(',')[1]));await b.close()
asyncio.run(main())
