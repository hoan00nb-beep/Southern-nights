import asyncio,sys,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};
const c=document.createElement('canvas');c.width=1000;c.height=4*282;const x=c.getContext('2d');let n=0;
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1};resume();
for(const[s,X,Z,y,p]of[['town',2,-2,PI+.5,0],['town',0,6,PI,-.05],['sal',3,5.5,PI+.35,-.1],['hall',0,2,PI,-.1],['bsh',.8,3,PI+.1,-.1],['cel',0,1.6,PI,-.08],['out',0,3,0,0],['cab',0,2.2,PI-.3,-.08]]){void go(s,X,Z,y);await adv(2.2);Object.assign(cam,{yaw:y,pitch:p});$('#cap').textContent='';render();x.drawImage(cv,(n%2)*500,(n/2|0)*282,500,282);n++}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in ('_old','index'):
        g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto(f'file:///home/claude/game/{f}.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
        open(f'look{f}.jpg','wb').write(base64.b64decode((await g.evaluate(JS)).split(',')[1]))
    await b.close()
asyncio.run(main())
from PIL import Image
a,b=Image.open('look_old.jpg'),Image.open('lookindex.jpg');c=Image.new('RGB',(2010,a.height));c.paste(a,(0,0));c.paste(b,(1010,0));c.save('N.png')
