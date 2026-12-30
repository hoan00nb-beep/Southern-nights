import asyncio,base64,sys
from playwright.async_api import async_playwright
PRE,ST,N,DT,OUT=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
JS="""async([PRE,ST,N,DT])=>{window.HOLD=1;TST=1;const C=6,W=320,H=210;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.8){ad.h=0;dlgFull();const o=dl&&dl.opts||[],i=o.findIndex(t=>/bandaged man/.test(t));dlgEnd(i>=0&&window.PICK?i:0)}}};
if(PRE.includes('/*ch1*/')){run2=null;$('#start')&&0;}else{run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:2,rump:2,jn:2,el:3,cat:1,pk:1,ev:7,tl:2,tr:6,sct:3};resume();await ad(1)}
await(0,eval)('(async(ad)=>{'+PRE+'})')(ad);let n=0,t=0,nx=ST;while(n<N&&t<260){await ad(.05);t+=.05;if(t>=nx){nx+=DT;dark*=1.5;render();render();dark/=1.5;x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(1)+' '+mode,(n%C)*W+4,(n/C|0)*H+12);n++}}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':912,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,[PRE,ST,N,DT])).split(',')[1]));await b.close()
asyncio.run(main())
