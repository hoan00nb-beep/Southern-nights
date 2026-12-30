import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const C=6,W=330,H=188,N=36;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');let n=0;const o=[];const snap=l=>{if(n>=N)return;render();render();x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='13px sans-serif';x.fillText(l,(n%C)*W+4,(n/C|0)*H+14);n++};
const ad=async(s,c,g)=>{let t=0;for(let i=0;i<s/.05;i++){step(.05);t+=.05;for(let k=0;k<6;k++)await null;if(dl){dlgFull();o.push($('#dlg h2').textContent+': '+dl.text);if(g)snap(dl.text);dlgEnd(0)}if(g&&t>=g){t=0;snap('')}if(c&&c())return}};
start();S.seen=1;S.go=1;await ad(1);void enter();await ad(40,()=>mode==='play');
/* stand where somebody would */
pl.x=.55;pl.z=-2.2;pl.yaw=PI;Object.assign(cam,{x:pl.x,z:pl.z,yaw:PI});await ad(.3);for(let k=0;k<3;k++){findUse();o.push(near?near.l():'no prompt');void talkRider();await ad(k<2?3:.1)}await ad(40,()=>mode==='over',.62);o.push(mode,$('#over h1').textContent,$('#over p').textContent,S.grunt);$('#again').onclick();await ad(2);o.push(mode,scn,S.grunt,S.money,rider.pose,rider.gape,rider.hy);void talkRider();await ad(2);return [c.toDataURL('image/jpeg',.92),o.join('\\n')]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    r=await g.evaluate(JS);open('F.jpg','wb').write(base64.b64decode(r[0].split(',')[1]));print(r[1]);await b.close()
asyncio.run(main())
