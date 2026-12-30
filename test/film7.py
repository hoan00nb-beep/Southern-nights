import asyncio,base64,sys
from playwright.async_api import async_playwright
# kind ST N DT out WxH
KD,ST,N,DT,OUT=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5];VW,VH=map(int,(sys.argv[6] if len(sys.argv)>6 else '1000x564').split('x'))
JS="""async([KD,ST,N,DT])=>{window.HOLD=1;TST=1;const tall=innerHeight>innerWidth,C=tall?6:4,W=tall?300:500,H=tall?600:284;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');
const log=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,board:1,cab:1,debt:KD==='pot'?1:0,pot:KD==='pot'?1:0,hp:KD==='pot'?1:0,hd:1,clue:{},q:{},said:{name:1}};resume();await ad(1);void go('sal',0,1,PI);await ad(3);const n=MP[4];n.hide=0;Object.assign(n,{x:.2,z:-1.2,yaw:0,pose:'stand',y:0});Object.assign(pl,{x:.2,z:.6,yaw:PI,pitch:0});await ad(.3);mode='cut';
S.quiet=1;if(KD==='rip'){void confront();let i=0;while(!(n.snp>0)&&i++<2500){if(dl){const a=(dl.opts||[]).indexOf('No');dlgFull();dlgEnd(a<0?0:a)}await ad(.05)}}if(KD==='pot')void potion();if(KD==='turn'){void go('out',0,20,0);await ad(3);n.hide=0;S.tail={lit:0};Object.assign(n,{x:.2,z:26,yaw:0,y:0});Object.assign(pl,{x:0,z:21,yaw:0});Object.assign(cam,{x:0,z:21,y:1.62,yaw:0});void turned()}if(KD!=='rip'){let i=0;while(!(S.peel>0)&&i++<1500){if(dl){dlgFull();dlgEnd(0)}await ad(.05)}}
let m=0,t=0,nx=ST;while(m<N&&t<80&&mode!=='over'){if(dl){log.push(dl.text);dlgFull();dlgEnd(0)}await ad(.05);t+=.05;if(t>=nx-1e-6){nx+=DT;render();render();x.drawImage(cv,(m%C)*W,(m/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(2)+' k'+(+S.peel).toFixed(2),(m%C)*W+4,(m/C|0)*H+12);m++}}
return[c.toDataURL('image/jpeg',.9),log.join('|')+' mode '+mode]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':VW,'height':VH})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    r=await g.evaluate(JS,[KD,ST,N,DT]);open(OUT,'wb').write(base64.b64decode(r[0].split(',')[1]));print(r[1]);await b.close()
asyncio.run(main())
