import asyncio,sys,base64
from playwright.async_api import async_playwright
V=eval(sys.argv[1])
JS="""async(V)=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};
const c=document.createElement('canvas');c.width=1500;c.height=Math.ceil(V.length/3)*282;const x=c.getContext('2d');let n=0;
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1};resume();let L='';
for(const[s,X,Y,Z,y,p,f]of V){if(s!==L){void go(s,X,Z,y);await adv(2.2);L=s}const c0={...cam};Object.assign(cam,{x:X,y:Y,z:Z,yaw:y,pitch:p,roll:0,fov:f||62});$('#cap').textContent='';mode='cut';render();mode='play';x.drawImage(cv,(n%3)*500,(n/3|0)*282,500,282);Object.assign(cam,c0);n++}
return c.toDataURL('image/jpeg',.92)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    print('tex',await g.evaluate('[TX.ok,TX.fn]+""'))
    open('N.jpg','wb').write(base64.b64decode((await g.evaluate(JS,V)).split(',')[1]));await b.close()
asyncio.run(main())
