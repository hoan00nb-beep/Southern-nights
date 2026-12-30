import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx=await b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True);g=await cx.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(800)
    await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};window.pic=async()=>{render();render();const u=cv.toDataURL();let im=document.getElementById('_i');if(!im){im=new Image();im.id='_i';im.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';cv.after(im)}im.src=u;await im.decode()};
     run2={money:100,cv:1,met:1,hc:1,clue:{},q:{}};resume();await ad(2);void go('town',0,8,PI);await ad(3)}""")
    c=await cx.new_cdp_session(g)
    bx=await g.evaluate("(()=>{const r=$('#run').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,$('#run').hidden,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id]})()");print(bx)
    st=lambda:g.evaluate("[RUN.on,+RUN.v.toFixed(2),RUN.tg,+RUN.s.toFixed(2),+pl.z.toFixed(2)]")
    A={'x':90,'y':600,'id':0};
    await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[A]});A['y']=545
    await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[A]});await g.evaluate("ad(.5)");print('walk',await st())
    R={'x':bx[0],'y':bx[1],'id':1}
    await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[A,R]})
    await g.evaluate("ad(.8)");print('run',await st());await g.evaluate("pic()");await g.screenshot(path='c108_run.png')
    await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await g.evaluate("ad(.3)")
    await g.touchscreen.tap(bx[0],bx[1]);await g.wait_for_timeout(400);print('armed standing',await st());await g.evaluate("ad(3)");print('later',await st());await g.touchscreen.tap(bx[0],bx[1]);await g.evaluate('ad(.4)');await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[A]});A['y']=600;await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[A]});await g.evaluate('ad(.5)');print('tap then walk',await st());await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    # use button with walking thumb
    await g.evaluate("(async()=>{void go('lob',0,1.0,PI);await ad(3);Object.assign(pl,{x:5,z:1.2,yaw:PI,pitch:.25});cap('');await ad(.1);await pic()})()");await g.screenshot(path='c108_s1.png')
    await g.evaluate("(async()=>{Object.assign(pl,{x:5,z:-3.2,yaw:PI,pitch:.0});await ad(.1);await pic()})()");await g.screenshot(path='c108_s2.png')
    await g.evaluate("(async()=>{Object.assign(pl,{x:5,z:-4.1,yaw:PI,pitch:-.1});await ad(.1);await pic()})()");await g.screenshot(path='c108_s3.png')
    await g.evaluate("(async()=>{Object.assign(pl,{x:.5,z:3.5,yaw:PI-.75,pitch:.3});await ad(.1);await pic()})()");await g.screenshot(path='c108_s4.png')
    await g.evaluate("(async()=>{Object.assign(pl,{x:-5.0,z:0,yaw:0,pitch:0});Object.assign(pl,{x:-.05,z:4.2});await ad(.1)})()")
    print('act',await g.evaluate("(()=>{const r=$('#act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,$('#act').hidden,$('#act').textContent,scn]})()"))
    a=await g.evaluate("(()=>{const r=$('#act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()")
    A={'x':90,'y':600,'id':0};await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[A]});R={'x':a[0],'y':a[1],'id':1}
    await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[A,R]});await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[A]});await g.evaluate("ad(2)");print('used',await g.evaluate("[scn,mode]"))
    await b.close()
asyncio.run(main())
