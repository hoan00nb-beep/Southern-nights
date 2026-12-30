pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/fsr.py','w').write(pre+'''
        w="[fsOn(),$('#mfs').innerText,$('#fs').hidden,innerWidth,innerHeight]"
        print(await ev(w)); await shot('f0'); await g.click('#fs'); await g.wait_for_timeout(600); print('title on',await ev(w))
        await ev("start();S.seen=1"); await adv(1); await shot('f1'); await g.click('#menu'); await adv(.1); await shot('f2'); await g.click('#mfs'); await g.wait_for_timeout(600); print('menu off',await ev(w))
        await g.click('#mback'); await g.keyboard.press('f'); await g.wait_for_timeout(500); print('F on',await ev(w),await ev('mode')); await g.keyboard.press('f'); await g.wait_for_timeout(500); print('F off',await ev('fsOn()'))
        await ev("Object.defineProperty(document,'fullscreenEnabled',{value:false,configurable:true});fsShow()"); print('blocked',await ev(w))
        await ev("Object.defineProperty(document,'fullscreenEnabled',{value:true,configurable:true});fsShow()")
        await g.set_viewport_size({'width':1200,'height':700}); await adv(.2); await shot('f3'); await ev("void demo('sleeve')"); await adv(1.5); k=await ev("MG.k"); await g.set_viewport_size({'width':1200,'height':1000}); await g.wait_for_timeout(200); print('refit',k,await ev("MG.k"))
        await b.close()
asyncio.run(main())
''')
