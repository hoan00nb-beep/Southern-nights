import asyncio,sys,json
from playwright.async_api import async_playwright
W,H=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3]
SETUP="""async()=>{window.HOLD=1;TST=1;const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const[g,k]=L.find(x=>x[2]==='The graveyard');openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();
window.st=async n=>{for(let i=0;i<n;i++){step(.05);if(dl){dlgFull();dlgEnd(0)}for(let z=0;z<5;z++)await null}};await st(300);void watch();let n=0;while(!S.yg&&n++<3000)await st(1);await st(10);render();return[mode,scn,S.yg]}"""
STATES=[
 "async()=>{await st(2);render();return YST.textContent}",
 "async()=>{pl.x=20.45;pl.z=17.5;await st(2);render();return YST.textContent}",
 "async()=>{Object.assign(S,{yl:0,yn:2,yt:.3});pl.x=18.8;pl.z=17.1;await st(1);render();Object.assign(pl,aim({x:pl.x,y:1.14,z:pl.z},WB.hand));await st(2);render();return[YST.textContent,$('#act').textContent,$('#cap').textContent]}",
 "async()=>{Object.assign(S,{yl:1,ya:.9,yt:2.5,yw:0});crouch(.38);pl.x=18.6;pl.z=17.5;await st(1);render();Object.assign(pl,aim({x:pl.x,y:1.14,z:pl.z},yPts().throat));await st(2);render();return[YST.textContent,$('#act').textContent,S.yw]}"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':W,'height':H},has_touch=W<500,is_mobile=W<500)).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    print(await g.evaluate(SETUP))
    from PIL import Image;import io;ims=[]
    for s in STATES:
      print(await g.evaluate(s));ims.append(Image.open(io.BytesIO(await g.screenshot())).convert('RGB'))
    w,h=ims[0].size;n=len(ims);Wd=Image.new('RGB',(w*2,h*2))
    for i,im in enumerate(ims):Wd.paste(im,((i%2)*w,(i//2)*h))
    if Wd.width>1800:Wd=Wd.resize((1800,int(Wd.height*1800/Wd.width)))
    Wd.save(OUT,quality=88);print('ERR',E[:3]);await b.close()
asyncio.run(main())
