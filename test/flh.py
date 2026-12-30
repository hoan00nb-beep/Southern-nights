import asyncio, sys
from math import pi as PI
from playwright.async_api import async_playwright
OUT='/home/claude/test/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
        g=await c.new_page()
        g.on('console',lambda m:print('LOG',m.text[:300])); g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded')
        await g.wait_for_timeout(600)
        await g.evaluate("window.HOLD=1")
        async def adv(s,dt=.05):
            await g.evaluate("async([s,dt])=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}}",[s,dt])
        async def shot(n):
            await g.evaluate("render()"); await g.evaluate("new Promise(r=>setTimeout(r,30))")
            u=await g.evaluate("(render(),cv.toDataURL('image/png'))")
            await g.evaluate("u=>{let i=document.getElementById('_i')||Object.assign(new Image,{id:'_i'});i.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(i);i.src=u;return i.decode()}",u)
            await g.screenshot(path=OUT+n+'.png')
        ev=g.evaluate
        async def dlg(i=0,n=None):
            for _ in range(200):
                if await ev("!!dl"): break
                await adv(.1)
            else: print('NO DLG',n)
            await adv(.6)
            if n: await adv(1.5); await shot(n)
            await ev("i=>{if(dl&&!dl.done)dlgTap();dlgEnd(i)}",i)
        async def until(c,m=30):
            for _ in range(m*5):
                if await ev(c): return
                await adv(.2)
            print('TIMEOUT',c, await ev("JSON.stringify([mode,scn,tw.length])"))
        async def saloon():
            await ev("void start()"); await adv(.1); await ev("S.seen=1;void enter()"); await dlg(0); await until("mode==='play'")

        play="mode==='play'"
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,rump:0,door:4,cv:1,clue:{},q:{}};resume()"); await adv(1); await until(play)
        js="""([x,z,y,p,n])=>{Object.assign(cam,{x,z,y:1.62+FL(x,z),yaw:y,pitch:p,roll:0,fov:62,sx:0,sy:0});const L=[];let A=null;const w=()=>{const b=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,b);return b};let bad=0,tot=0;for(let k=0;k<n;k++){cam.x=x+.0021*k*Math.cos(y);cam.z=z-.0021*k*Math.sin(y);render();const B=w();if(A){for(let i=0;i<B.length;i+=4){const d=Math.abs(B[i]-A[i])+Math.abs(B[i+1]-A[i+1])+Math.abs(B[i+2]-A[i+2]);if(d>70)bad++;tot++}}A=B}return bad/tot*100}"""
        js2="""([x,z,y,p,n])=>{Object.assign(cam,{x,z,y:1.62+FL(x,z),yaw:y,pitch:p,roll:0,fov:62,sx:0,sy:0});let A=null,H2=null,C=null;const w=()=>{const b=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,b);return b};for(let k=0;k<n;k++){cam.x=x+.0021*k*Math.cos(y);cam.z=z-.0021*k*Math.sin(y);render();const B=w();C=C||B;H2=H2||new Uint8Array(W*H);if(A)for(let i=0;i<B.length;i+=4){const d=Math.abs(B[i]-A[i])+Math.abs(B[i+1]-A[i+1])+Math.abs(B[i+2]-A[i+2]);if(d>70)H2[i/4]++}A=B}const c=document.createElement('canvas');c.width=W*2;c.height=H;const g=c.getContext('2d'),D=g.createImageData(W*2,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const s=((H-1-y)*W+x),o=(y*W*2+x)*4,q=(y*W*2+x+W)*4;for(let k=0;k<3;k++)D.data[o+k]=Math.min(255,C[s*4+k]*2);D.data[o+3]=255;D.data[q]=Math.min(255,H2[s]*60);D.data[q+1]=C[s*4+1]*1.2;D.data[q+2]=0;D.data[q+3]=255}g.putImageData(D,0,0);return c.toDataURL()}"""
        import base64
        for n,(s,q) in enumerate([('doc',(-2,-1,1.2,-.1)),('doc',(0,2.4,PI,-.05)),('cel',(1.4,-.5,2.2,-.1)),('cel',(1.5,-2.5,1.4,-.1)),('lob',(3,-2,.6,-.1)),('town',(17,15,1,-.2)),('bsh',(.2,3,PI,-.05)),('lob',(5,4.2,PI,.1))]):
            await ev(f"scn='{s}';mode='x';if(scn==='doc')asDoc();if(scn==='cel')inCel();rider.hide=1;void 0"); u=await ev(js2,[*q,12]); open(f'/home/claude/test/h_{n}.png','wb').write(base64.b64decode(u.split(',')[1]))
        await b.close()
asyncio.run(main())
