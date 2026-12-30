pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t23r.py','w').write(pre+'''
        T='document.querySelectorAll("#btns button").length>0'
        P='QG&&!QG.pk[0].disabled'
        async def tight(c,m=400):
            for _ in range(m):
                if await ev(c): return
                await adv(.03,.03)
            print('MISS',c)
        await ev("void demo('queen')"); await until(T); await adv(.25); await shot('q0deal'); await adv(1.6); await shot('q1laid')
        await ev("document.querySelector('#btns button').click()"); await adv(.75); await shot('q2show'); await tight("QG.c[0].f>.3&&QG.c[0].f<.8"); await shot('q3flip'); await tight("QG.hold[0]&&QG.hold[1]&&Math.max(...QG.c.map(c=>c.z))>.8"); await shot('q4a'); await adv(.2,.04); await tight("Math.max(...QG.c.map(c=>c.z))>.8"); await shot('q4b'); await adv(.2,.04); await tight("Math.max(...QG.c.map(c=>c.z))>.6"); await shot('q4c'); await until(P); await adv(.3); await shot('q5pick')
        q=await ev("QG.sl[0]"); await g.tap(f'#lab .pk >> nth={(q+1)%3}'); await adv(.55); await shot('q6peek'); await adv(.35); await shot('q7no'); await adv(.75); await shot('q8laugh'); await until(T); await adv(.3); await shot('q9after')
        # timings and fairness by level
        for l in range(1,7):
            res=[]
            for k in range(3):
                await ev("l=>{S.demo='queen';S.sleight=l;S.money=100;S.rich=1}",l); await until(T); await ev("document.querySelector('#btns button').click()"); await until("QG.hold[0]&&QG.hold[1]"); t=await ev("tm"); await until(P); res.append(round(await ev("tm")-t,2))
                q=await ev("QG.sl[0]"); assert await ev("Math.abs(QG.c[0].x-QX[QG.sl[0]])<.001&&new Set(QG.sl).size===3")
                m=await ev("S.sleight"); await g.tap(f'#lab .pk >> nth={q}'); 
                if l==2 and k==0: await adv(1.05); await shot('q10win')
                await until(T); assert await ev("S.sleight")==min(6,m+1),(l,k)
            print('sleight',l,'shuffle seconds',res)
        await ev("[...document.querySelectorAll('#btns button')].pop().click()"); await adv(1.5); print('back to menu',await ev("[!$('#demo').hidden,QG===null]"))
        await g.set_viewport_size({'width':844,'height':390}); await ev("dispatchEvent(new Event('resize'));void demo('queen')"); await until(T); await adv(1.5); await ev("document.querySelector('#btns button').click()"); await adv(1.9); await shot('q11land')
        await b.close()
asyncio.run(main())
''')
