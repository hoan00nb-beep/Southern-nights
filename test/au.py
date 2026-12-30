import subprocess
pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
pre=pre.replace("file:///home/claude/game/index.html","http://127.0.0.1:8123/index.html").replace("'--use-gl=angle'","'--autoplay-policy=no-user-gesture-required','--use-gl=angle'")
open('/home/claude/test/aur.py','w').write(pre+'''
        await g.mouse.click(200,300); await g.wait_for_timeout(1500)
        print('ctx',await ev("[A.c&&A.c.state,!!A.sb,A.so,MUS.bad]"))
        await ev("(()=>{const a=window.an=A.c.createAnalyser();a.fftSize=32768;A.o.connect(a);window.lev=()=>{const b=new Float32Array(32768);an.getFloatTimeDomainData(b);return +Math.sqrt(b.reduce((s,x)=>s+x*x,0)/b.length).toFixed(4)}})()")
        async def st(n):
            await adv(.3); await g.wait_for_timeout(2600); await adv(.2); await g.wait_for_timeout(700); print(n,await ev("[scn,mode,MUS.cur,Object.keys(MUS.on).map(k=>k+':'+(MUS.on[k].g?MUS.on[k].g.gain.value.toFixed(2):'-')).join(' '),lev(),Object.keys(MUS.b).length,MUS.bad]"))
        await st('title')
        for j in ['sal','0','1','2','4','6']:
            await ev("openMenu(1)"); await ev(f"document.querySelector('[data-j=\\"{j}\\"]').click()")
            if j=='sal':
                for _ in range(60):
                    if await ev("mode==='play'"): break
                    await adv(.5)
                    if await ev("!!dl"): await dlg(0)
            else: await adv(2.5)
            await st(j)
        await ev("toTitle();run2={money:90,met:1,hc:1,slept:1,pen:1,br:1,cu:1,cab:1,rump:2,cv:1,clue:{},q:{}};resume();S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until("mode==='play'"); await st('chase wait'); await ev("S.ct=9"); await adv(.2); await st('chase')
        print('chase end',await ev("[scn,mode,S.go2]"))
        await ev("toTitle();start();S.seen=1;pl.x=rider.x+2;pl.z=rider.z-2"); await st('near him')
        # every effect actually makes sound
        await ev("toTitle();for(const k in MUS.on)MUS.stop(k);MUS.tick=()=>{};A.wg.gain.value=0"); await g.wait_for_timeout(3500)
        r=await ev("""(async()=>{const o={};for(const k in SFX){A.s(k,1);await new Promise(r=>setTimeout(r,Math.min(SFX[k][1]*1000,900)));o[k]=lev();await new Promise(r=>setTimeout(r,Math.max(0,SFX[k][1]*1000-800)+850))}return o})()"""); print(r)
        await b.close()
asyncio.run(main())
''')
