import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=await (await b.new_context(viewport={'width':390,'height':760})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    bad=[];g.on('response',lambda r:bad.append(r.url) if r.status>=400 else 0)
    await g.goto('http://127.0.0.1:8123/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800);await g.screenshot(path='c0.png')
    await g.click('#cred');await g.wait_for_timeout(1500);await g.screenshot(path='c1.png')
    print(await g.evaluate("JSON.stringify([mode,Object.keys(MUS.on),MUS.cur,A.sb&&A.sb.duration,A.so])"));await g.click('#crb')
    print(await g.evaluate("""async()=>{const o=[];for(const k in TR2){const b=await MUS.get(k);o.push(k+' '+(b?b.duration.toFixed(2)+' ok '+(b.duration>.5+trk(k)[0]):'MISSING'))}const d=A.sb.getChannelData(0),R0=A.sb.sampleRate;for(const k in SFX){const[a,l]=SFX[k];let m=0,e=0;for(let i=(A.so+a)*R0|0;i<(A.so+a+l)*R0&&i<d.length;i++)m=Math.max(m,Math.abs(d[i]));for(let i=(A.so+a-.04)*R0|0;i<(A.so+a-.005)*R0;i++)e=Math.max(e,Math.abs(d[i]));if(m<.15||e>.06)o.push([k,m.toFixed(2),e.toFixed(2)].join())}return o.join(' | ')}"""))
    J="""async(w)=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await new Promise(r=>setTimeout(r,1))}};if(w===0){run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1,rump:2,jn:1};resume();void go('room',-2,2.2,PI-.5);await adv(2);cam.x=pl.x=.6;cam.z=pl.z=.4;void report();await adv(3)}if(w===1){dlgEnd(0);await adv(1.5);openJour()}if(w===2){shutMenu();openMenu()}render();const i=document.createElement('img');i.id='_i';document.getElementById('_i')?.remove();i.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(i);i.src=cv.toDataURL();await i.decode();return [mode,Object.keys(MUS.on)].join()}"""
    for w in(0,1,2):
        print(w,await g.evaluate(J,w));await g.screenshot(path=f'c{w+2}.png')
    await g.evaluate("document.querySelector('#mmus').scrollIntoView()");print(await g.evaluate("[NEWM,$('#mmus').textContent]+''"));await g.click('#mmus');await g.wait_for_timeout(300)
    print(await g.evaluate("(async()=>{shutMenu();await adv(1);await new Promise(r=>setTimeout(r,900));await adv(.5);const k=MUS.cur;return [NEWM,k,MUS.on[k]&&MUS.on[k].n&&MUS.on[k].n.loopEnd,$('#mmus').textContent]+''})()"))
    print('404',[x for x in bad if 'favicon' not in x]);await b.close()
asyncio.run(main())
from PIL import Image
c=Image.new('RGB',(5*394,760))
for i in range(5):c.paste(Image.open(f'c{i}.png').convert('RGB'),(i*394,0))
c.save('M.png')
