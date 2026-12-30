# h.py spec.py  -> spec is a python dict: {'pre':js,'shots':[[ms_to_wait,'js or empty','label'],...],'out':'/tmp/x.jpg','vw':760,'vh':460,'auto':1 (tap dialogue),'cols':3,'html':path}
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image
S=eval(open(sys.argv[1]).read())
HELP="""window.jump=j=>{openMenu();for(let g=0;g<JG.length;g++){JO=g;$('#mjump').innerHTML=jList(mT);const b=$('#mjump').querySelector('[data-j="'+j+'"]');if(b){b.click();return 1}}shutMenu();return 0};window.LOG=[];{const c0=cap;cap=(t,...r)=>{if(t)LOG.push('T:'+t);return c0(t,...r)}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    vw,vh=S.get('vw',760),S.get('vh',460)
    g=await (await b.new_context(viewport={'width':vw,'height':vh})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+S.get('html','/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    PRE="const Zz=ms=>new Promise(r=>setTimeout(r,ms));"
    await g.evaluate("async()=>{"+PRE+"TST=1;"+HELP+"run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ch2:1,clue:{},q:{}};resume();await Zz(1500)}")
    if S.get('pre'):print('pre:',await g.evaluate("async()=>{"+PRE+S['pre']+"}"))
    fs=[];auto=S.get('auto',0)
    for i,(ms,js,lab) in enumerate(S['shots']):
        t=0
        while t<ms:
            d=min(300,ms-t);await g.wait_for_timeout(d);t+=d
            if auto:
                tx=await g.evaluate("(()=>{if(typeof dl!=='undefined'&&dl){const t=(dl.who||'')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' | ')+']':'');LOG.push(t);dlgFull();dlgEnd(%s);return t}return ''})()"%("0" if auto==1 else str(auto-1)))
        if js:
            r=await g.evaluate("async()=>{"+PRE+js+"}")
            if r is not None:print(lab,'->',str(r)[:600])
        f='/tmp/h_%d.png'%i;await g.screenshot(path=f);fs.append(f)
    print('LOG',json.dumps(await g.evaluate("LOG"))[:S.get('log',1500)]);print('errors',E)
    cols=S.get('cols',3);k=S.get('scale',.5);W_=Image.new('RGB',(int(vw*k)*cols,int(vh*k)*((len(fs)+cols-1)//cols)))
    for i,f in enumerate(fs):W_.paste(Image.open(f).resize((int(vw*k),int(vh*k))),((i%cols)*int(vw*k),(i//cols)*int(vh*k)))
    W_.save(S['out'],quality=88);await b.close()
asyncio.run(main())
