import asyncio,sys,base64
from playwright.async_api import async_playwright
# shots: [scene, js that sets people up, who, camera offset angle (from their facing), distance, eye height, look height, fov]
V=eval(open(sys.argv[1]).read());OUT=sys.argv[2];FILE=sys.argv[3] if len(sys.argv)>3 else 'index.html'
JS="""async(V)=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};
const C=3,c=document.createElement('canvas');c.width=C*560;c.height=Math.ceil(V.length/C)*420;const x=c.getContext('2d');x.imageSmoothingEnabled=false;let n=0,L='';
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1};resume();
for(const[sc,js,who,ang,d,ey,ly,fov,lit]of V){if(sc!==L){void go(sc,0,2,PI);await adv(2.2);L=sc}mode='cut';(0,eval)('(()=>{'+js+'})()');for(let i=0;i<40;i++){step(.05);await null}const p=eval(who);const a=p.yaw+ang,X=p.x+Math.sin(a)*d,Z=p.z+Math.cos(a)*d;Object.assign(cam,{x:X,y:ey,z:Z,roll:0,sx:0,sy:0,fov},aim({x:X,y:ey,z:Z},[p.x,ly,p.z]));$('#cap').textContent='';dark=lit||1.8;if(n>2&&p.J)p.J.m=(n===4?.45:n===5?0:1);render();if(n>2&&p.J)p.J.m=(n===4?.45:n===5?0:1);render();dark=1;const w=cv.width,h=cv.height,cw=h*4/3;x.drawImage(cv,(w-cw)/2,0,cw,h,(n%C)*560,(n/C|0)*420,556,417);n++}
return c.toDataURL('image/jpeg',.93)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1200,'height':900})).new_page();g.on('console',lambda m:print(m.text[:300]) if 'WebGL' not in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/'+FILE,wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,V)).split(',')[1]));await b.close()
asyncio.run(main())
