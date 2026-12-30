import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
W,H=int(sys.argv[1]),int(sys.argv[2])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':W,'height':H},has_touch=W<900,is_mobile=W<900)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(800)
    await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);for(let k=0;k<4;k++)await null}render();render()};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,el:3,cat:1,pk:1,ev:2,clue:{},q:{}};resume();void go('town',2,6,PI,'');await adv(3)}""")
    F=[]
    async def shot():
      F.append((Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=85))).convert('RGB'),await g.evaluate("SLP.p.toFixed(2)+' '+SLP.c.toFixed(2)+' t'+SLP.t.toFixed(1)")))
    await shot();await g.evaluate("SLP.n=1;SLP.t=.01")
    for i in range(11): await g.evaluate("adv(.35)");await shot()
    w=480;h=int(H*w/W);S=Image.new('RGB',(w*4,h*3))
    for i,(f,t) in enumerate(F): S.paste(f.resize((w,h)),((i%4)*w,i//4*h));print(i,t)
    S.save('slp.jpg');await b.close()
asyncio.run(main())
