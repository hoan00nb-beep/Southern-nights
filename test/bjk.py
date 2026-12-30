import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const C=6,W=330,H=188,N=36;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');let n=0;
const snapx=l=>{render();render();x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(l,(n%C)*W+4,(n/C|0)*H+12);n++};const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<4;k++)await null}};
start();Object.assign(S,{seen:1,go:1,called:0,money:20});void go('sal',2.6,3.6,PI);await ad(2);void table();let info=[];
/* side camera */
const side=l=>{const k={...cam};Object.assign(cam,{x:4.6,y:1.35,z:2.0,yaw:-2.35,pitch:-.12,roll:0,fov:60,sx:0,sy:0});cam.yaw=atan2(2.6-4.6,.5-2.0);snapx(l);Object.assign(cam,k)};
for(let i=0;i<22;i++){await ad(.25);side('walk in '+i)}
const occ=()=>Object.values(PE).filter(m=>!m.hide&&hypot(m.x-2.6,m.z-.52)<1).map(m=>m.name);info.push(['seated',occ(),S.mark&&S.mark.name]);
/* leave the table with him sitting there, get hired, come back in chapter two */
S.money=120;const L=[...document.querySelectorAll('#btns button')].map(b=>b.textContent);info.push(L);const b=[...document.querySelectorAll('#btns button')].find(b=>/up|Leave/i.test(b.textContent));b&&b.click();await ad(2);info.push([mode,occ()]);
void talkRider();for(let i=0;i<600&&!S.ch2;i++){await ad(.1);if(dl){dlgFull();dlgEnd(0)}}await ad(4);info.push(['ch2',scn,mode,occ(),S.mark]);
while(mode!=='play'){await ad(.2);if(dl){dlgFull();dlgEnd(0)}}void go('sal',2.6,3.6,PI);await ad(2);side('back in ch2');void table();for(let i=0;i<8;i++){await ad(.6);side('2nd '+i)}info.push(['again',occ(),S.mark&&S.mark.name]);
return [c.toDataURL('image/jpeg',.92),JSON.stringify(info)]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    r=await g.evaluate(JS);open('F.jpg','wb').write(base64.b64decode(r[0].split(',')[1]));print(r[1]);await b.close()
asyncio.run(main())
