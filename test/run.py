import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(500)
        adv="async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}}"
        await g.evaluate("()=>{window.HOLD=1;TST=1;run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,el:3,cat:1,clue:{},q:{}};resume();void go('town',9.6,9,Math.PI/2)}")
        await g.evaluate(adv,2.5); await g.click('#run'); await g.evaluate("K.KeyW=0;K.KeyS=1"); await g.evaluate(adv,1.2)
        print(await g.evaluate("[RUN.on,RUN.s,pl.x,$('#stam').hidden,$('#run').hidden,near&&near.l()]"))
        u=await g.evaluate("(render(),cv.toDataURL())"); await g.evaluate("u=>{const i=new Image;i.id='_i';i.style.cssText='position:absolute;inset:0;width:100%;height:100%';cv.after(i);i.src=u;return i.decode()}",u)
        await g.screenshot(path='run.png')
        await g.evaluate("K.KeyS=0;RUN.tg=0"); await g.evaluate(adv,6)
        # an Xbox controller, X held
        r=await g.evaluate("""async()=>{const B=Array.from({length:17},()=>({pressed:false,value:0})),G={connected:true,mapping:'standard',buttons:B,axes:[0,-1,0,0],id:'xbox'};navigator.getGamepads=()=>[G];pl.x=0;pl.z=-8;pl.yaw=0;const f=async s=>{const z=pl.z;for(let i=0;i<s/.05;i++){padTick(.05);step(.05);await null}return (pl.z-z).toFixed(2)};const a=await f(1);B[2].pressed=true;const m=near;const b=await f(1);return[a,b,RUN.on,mode,PAD.on]}""")
        print('pad',r); await b.close()
asyncio.run(main())
