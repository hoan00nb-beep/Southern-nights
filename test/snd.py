import asyncio,base64
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=await (await b.new_context(viewport={'width':390,'height':760})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.on('console',lambda m:print('C',m.text[:200]) if 'ERR_' not in m.text else 0)
    await g.goto('http://127.0.0.1:8123/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    await g.screenshot(path='c0.png');await g.click('#cred');await g.wait_for_timeout(300);await g.screenshot(path='c1.png');await g.click('#crb');await g.wait_for_timeout(200)
    print(await g.evaluate("""async()=>{A.init();for(let i=0;i<60&&!A.sb;i++)await new Promise(r=>setTimeout(r,150));const o=[A.sb&&A.sb.duration,A.so];
      const d=A.sb.getChannelData(0),R0=A.sb.sampleRate;for(const k in SFX){const[a,l]=SFX[k];let m=0,e=0;for(let i=(A.so+a)*R0|0;i<(A.so+a+l)*R0&&i<d.length;i++){m=Math.max(m,Math.abs(d[i]))}for(let i=(A.so+a-.04)*R0|0;i<(A.so+a-.005)*R0;i++)e=Math.max(e,Math.abs(d[i]));if(m<.2||e>.06)o.push([k,m.toFixed(2),e.toFixed(2)])}
      o.push(['meow',A.s('meow1')]);for(const k of['night','bog']){const b=await MUS.get(k);o.push([k,b&&b.duration])}return JSON.stringify(o)}"""))
    print(await g.evaluate("""async()=>{window.HOLD=1;TST=1;const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await new Promise(r=>setTimeout(r,2))}};run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,clue:{},q:{},tl:2,cab:1};resume();void go('out',path(26.5),26.5,-.7);await adv(3);const o=[S.sw];pl.x=SWX+8;pl.z=SWZ;await adv(2);o.push(S.sw,Object.keys(MUS.on),MUS.on.bog&&MUS.on.bog.t);void go('town',0,0,0);await adv(3);o.push(Object.keys(MUS.on));
      void go('hall',0,2,PI);await adv(2);mode='cut';S.show='btn';tm=1.2;render();return JSON.stringify(o)+'|'+cv.toDataURL('image/jpeg',.9)}""").__await__().__next__() if False else '')
    r=await g.evaluate("""async()=>{window.HOLD=1;TST=1;const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await new Promise(r=>setTimeout(r,2))}};run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,clue:{},q:{},tl:2,cab:1};resume();void go('out',path(26.5),26.5,-.7);await adv(3);const o=[S.sw];pl.x=SWX+8;pl.z=SWZ;await adv(1.2);o.push(S.sw,Object.keys(MUS.on),MUS.on.bog&&MUS.on.bog.t);void go('town',0,0,0);await adv(3);o.push(Object.keys(MUS.on));
      void go('hall',0,2,PI);await adv(2);S.show='btn';render();return JSON.stringify(o)+'|'+cv.toDataURL('image/jpeg',.9)}""")
    a,i=r.split('|');print(a);open('c2.jpg','wb').write(base64.b64decode(i.split(',')[1]));await b.close()
asyncio.run(main())
