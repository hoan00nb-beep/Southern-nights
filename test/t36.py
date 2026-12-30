pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t36r.py','w').write(pre+'''
        play="mode==='play'"
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        cp="[$('#cap').textContent,+$('#cap').style.opacity]"
        import json
        async def jump(i): await ev("toTitle();openMenu(1)"); await ev(f"document.querySelector('[data-j=\\"{i}\\"]').click()"); await adv(2.6); await until(play)
        async def goals(n,m=8):
            seen=[]
            for _ in range(int(m/.4)):
                await adv(.4); c=await ev(cp)
                if c[1] and c[0] and c[0] not in seen: seen.append(c[0])
            print(n,seen)
        await saloon(); await goals('saloon ch1'); await ev("S.sat=1"); await goals('sat',12); await shot('s0'); await ev("S.money=120"); await goals('rich')
        for i in range(9): await jump(i); await goals(await ev(f"JUMPS[{i}][0]"),9)
        # walk up the stairs with the stick
        await jump(0); await ev("void go('lob',0,1,PI)"); await adv(1.6); await until(play); await pos(5,3.2,PI); await ev("K.KeyW=1"); await adv(5); await ev("K.KeyW=0"); await until(play); print('climbed to',await ev("scn")); await goals('hall')
        # people talking
        await jump(4); await pos(0,-7.8,PI); await ev("S.wall=1;pl.z=-8.5"); await adv(4); 
        for k in range(3): await adv(.8); await shot(f's{k+1}'); await dlg(0)
        await until(play)
        await jump(7); await ev("void chat(MP[0])"); await adv(1.5); await shot('s4'); await adv(.9); await shot('s5'); await dlg(0); await until(play); await ev("void chat(MP[1])"); await adv(1.6); await shot('s6'); await dlg(0); await until(play)
        await jump(3); await ev("void go('doc',0,1.4,PI)"); await adv(1.6); await until(play); await ev("void docTalk()"); await adv(2); await dlg(0); await adv(1.2); await shot('s7'); await adv(1.4); await shot('s8')
        await jump(8); await ev("void report()"); await adv(2); await shot('s9')
        await b.close()
asyncio.run(main())
''')
