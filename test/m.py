s=open('/home/claude/test/t32r.py').read();i=s.index("        await ev(\"run2={money")
s=s[:i]+'''        await ev("localStorage.dlsRun=JSON.stringify({money:7,met:1,cv:1,clue:{},q:{}});localStorage.dlsFates2='{}';run2=JSON.parse(localStorage.dlsRun);toTitle()"); await adv(.3); await shot('n0')
        print('fits', await ev("[document.querySelector('#title').scrollHeight,innerHeight]"))
        await p.click('#skip'); await adv(.2); await shot('n1')
        n=await ev("JUMPS.length")
        await p.click('[data-j=sal]'); await adv(.3); 
        for _ in range(60):
            if await ev(play): break
            await adv(.5)
            if await ev("!!dl"): await dlg(0)
        print('sal',await ev("[scn,mode,S.money,S.arrow]")); await adv(.3); await shot('n2')
        z=await ev("pl.z"); await p.click('#menu'); await adv(.5); await shot('n3'); await p.click('[data-j=cash]'); await adv(.4); print('cash',await ev("[S.money,S.rich,S.arrow,mode]")); await shot('n4')
        await ev("pl.x=0;pl.z=-1.6;pl.yaw=PI;pl.pitch=0"); await adv(.2); print(await ev("near&&near.l()"))
        for i in range(n):
            await until(play); await p.click('#menu'); await p.click(f'[data-j="{i}"]'); await adv(2.5); await until(play); await adv(.3); print(i,await ev(f"JUMPS[{i}][0]"),await ev("[scn,mode,S.money,S.arrow,pl.x,pl.z]"),await ev("near&&near.l()")); await shot(f'j{i}')
        await p.click('#menu'); await adv(.1); await p.click('#mback'); print(await ev(play)); await p.keyboard.press('Escape'); print('esc',await ev("mode")); await p.click('#mhome'); print('title',await ev("[mode,run2.money,TST,localStorage.dlsRun]"))
        await p.click('#cont'); await adv(1); print('cont',await ev("[S.money,TST]")); await ev("openMenu()"); await p.click('[data-j=cash]'); print(await ev("[S.money,JSON.parse(localStorage.dlsRun).money]"))
        await ev("toTitle()"); await p.click('#go'); await adv(.5); await until(play); await p.click('#menu'); await p.click('[data-j=cash]'); await adv(.2); print('town1',await ev("[S.money,S.rich,scn,mode]"))
        await b.close()
asyncio.run(main())
'''
open('/home/claude/test/mr.py','w').write(s)
