pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/pdr.py','w').write(pre+'''
        await ev("""(()=>{const mk=()=>Array.from({length:17},()=>({pressed:false,value:0}));window.GP={connected:true,mapping:'standard',buttons:mk(),axes:[0,0,0,0],vibrationActuator:{n:0,playEffect(){this.n++;return Promise.resolve()}}};
          Object.defineProperty(navigator,'getGamepads',{value:()=>[window.GPON?GP:null],configurable:true});window.btn=(i,v)=>{GP.buttons[i]={pressed:!!v,value:v?1:0}};localStorage.clear();toTitle()})()""")
        async def pa(s,dt=.05): await ev("async([s,dt])=>{for(let i=0;i<s/dt;i++){padTick(dt);step(dt);for(let k=0;k<5;k++)await null}}",[s,dt])
        async def press(i): await ev(f"btn({i},1)"); await pa(.1); await ev(f"btn({i},0)"); await pa(.1)
        async def ax(a,b,c,d,s): await ev(f"GP.axes=[{a},{b},{c},{d}]"); await pa(s); await ev("GP.axes=[0,0,0,0]"); await pa(.1)
        foc="PAD.f&&(PAD.f.id||PAD.f.textContent.slice(0,30)||PAD.f.getAttribute('aria-label'))"
        await pa(.1); print('none',await ev("[PAD.on,$('#padst').textContent]"))
        await ev("GPON=1"); await pa(.1); await press(13); print('title',await ev(foc),await ev("$('#how').textContent"),await ev("$('#padst').textContent")); await shot('p0')
        await ax(0,1,0,0,.1); print('down',await ev(foc)); await press(1); 
        await ax(0,-1,0,0,.1); print('up',await ev(foc)); await press(0); print('start',await ev("[scn,mode]")); await until("mode==='play'")
        z=await ev("pl.z"); await ax(0,-1,0,0,.6); print('walk',z,await ev("[pl.x,pl.z,pl.yaw]")); await ax(0,0,.8,0,.3); print('look',await ev("[pl.yaw,pl.pitch]"))
        await press(9); print('menu',await ev("mode"),await ev(foc)); await shot('p1')
        for d in range(2): await press(13); print('  dn',await ev(foc))
        await press(1); print('B closes',await ev("mode"),await ev("$('#mback').textContent"))
        y=await ev("pl.yaw"); await press(1); await pa(.5); print('turn',await ev("pl.yaw")-y)
        # barber: dialogue with picks
        await ev("openMenu(1)"); await ev("document.querySelector('[data-j=\\"1\\"]').click()"); await pa(3); print(await ev("[scn,mode]"))
        await ev("pl.x=osc.x-.9;pl.z=osc.z+1.1;pl.yaw=Math.atan2(osc.x-pl.x,osc.z-pl.z)"); await pa(.2); print('near',await ev("[$('#act').textContent,!!near]")); await shot('p2'); await press(0)
        for _ in range(60):
            await pa(.5)
            if await ev("dl&&dl.done&&dl.opts&&dl.opts.length>1"): break
            if await ev("!!dl"): await press(0)
        await pa(.1); print('opts',await ev("dl&&dl.opts"),await ev(foc)); await press(13); print('pick 2',await ev(foc)); await shot('p3'); await press(0); await pa(.3); print('went',await ev("dl&&dl.text"))
        # cards
        for k in ['blackjack','queen','read']:
            await ev(f"void demo('{k}')"); 
            seen=[]
            for _ in range(140):
                await pa(.4); f=await ev(foc)
                if f and f not in seen: seen.append(f); 
                if f and len(seen)==1: await shot('p_'+k)
                if f: 
                    if len(seen)%2: await press(15)
                    await press(0)
                elif await ev("!!dl||!!MG"): await press(0)
                if await ev("mode==='over'"): break
            print(k,await ev("mode"),seen[:14])
        # cheats: stick steers, A holds
        await ev("void demo('sleeve')"); await pa(1.5); x=await ev("MG&&[MG.x,MG.y]"); await ax(.5,-1,0,0,.4); print('sleeve',x,await ev("MG&&[MG.x,MG.y,MG.go]"))
        await ev("demoMenu();void demo('stare')"); await pa(1.5); await ev("btn(0,1)"); await pa(.4); print('eye',await ev("MG&&[MG.p,MG.go]")); await ev("btn(0,0)"); await pa(.1); print('let go',await ev("K.Space"))
        await ev("demoMenu();void demo('pulse')"); await pa(1.5); await press(0); print('beat',await ev("MG&&MG.go"))
        await ev("demoMenu()"); await pa(.2); print('demo list',await ev(foc)); await press(1); print('B',await ev("mode"),await ev("$('#title').hidden"))
        await ev("A.scream()"); print('rumble',await ev("GP.vibrationActuator.n"))
        await ev("Object.defineProperty(navigator,'getGamepads',{value:()=>{throw new DOMException('no','SecurityError')}})"); await pa(.1); print(await ev("$('#padst').textContent"))
        await b.close()
asyncio.run(main())
''')
