import asyncio,base64,sys
from playwright.async_api import async_playwright
ST=float(sys.argv[1]);N=int(sys.argv[2]);DT=float(sys.argv[3]);ST8=sys.argv[4];MK=sys.argv[5]
JS="""async([ST,N,DT,ST8,MK])=>{window.HOLD=1;TST=1;const C=4,W=480,H=360;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:0,conf:1,rump:2,jn:2,el:3,cat:1,pk:1,ev:7,tl:2,tr:6,sct:3};resume();void go('town',9.3,14.6,PI/2);for(let i=0;i<60;i++){step(.05);for(let k=0;k<4;k++)await null}
Object.assign(S,JSON.parse(ST8));void go('room',-2,2.2,PI-.5);for(let i=0;i<60;i++){step(.05);for(let k=0;k<4;k++)await null}cut(1);void buried('end');let mk=MK?0:1;let n=0,t=0,nx=ST;while(n<N&&t<500&&mode!=='over'){step(.05);t+=.05;for(let k=0;k<6;k++)await null;if(dl&&scn!=='sal'){dlgFull();dlgEnd(0)}if(!mk&&eval(MK)){mk=1;t=0;nx=ST}if(mk&&t>3){const o=[];DIG.sg=0;for(const k of['ready','pry','over'])for(const w of[-1.5,-1,-.5,0,.5,1,1.5]){DIG.c=JSON.parse(JSON.stringify(DIG.P[k]));for(let i=0;i<60;i++){DIG.tl=DIG.tr=w;digUp();render()}o.push(k[0]+w+':'+DIG.etl.toFixed(2)+'/'+DIG.etr.toFixed(2))}console.log('END '+o.join(' '));return c.toDataURL('image/jpeg')}if(mk&&t>=nx){nx+=DT;dark*=2;render();render();dark/=2;x.drawImage(cv,cv.width*.24,cv.height*.02,cv.width*.52,cv.height*.98,(n%C)*W,(n/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(2)+' L '+(DIG.c?hypot(...sub(xf(rider.HL,[-.027,-.07,0]),digW(DIG.c.T))).toFixed(2):'')+' R '+(DIG.c&&DIG.L?hypot(...sub(rider.grip,DIG.L)).toFixed(2):'')+' '+(DIG.etl||0).toFixed(1)+' '+(DIG.etr||0).toFixed(1),(n%C)*W+4,(n/C|0)*H+12);n++}}
console.log('END '+mode+' '+scn+' t='+t.toFixed(0)+' '+$('#over h1').textContent);return c.toDataURL('image/jpeg',.92)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('console',lambda m:print(m.text[:1500]) if 'END' in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    open('F.jpg','wb').write(base64.b64decode((await g.evaluate(JS,[ST,N,DT,ST8,MK])).split(',')[1]));await b.close()
asyncio.run(main())
