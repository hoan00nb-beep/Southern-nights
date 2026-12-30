pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/perfr.py','w').write(pre+'''
        print(await ev("Object.fromEntries(Object.entries(SC).map(([k,s])=>[k,s.g.reduce((a,[t,m])=>a+m.n,0)]))"))
        print(await ev("JSON.stringify(performance.getEntriesByType('navigation').map(e=>[e.domInteractive,e.loadEventEnd]))"))
        await ev("void demo('queen')"); await adv(2); print('qTick ms',await ev("(()=>{const t=performance.now();for(let i=0;i<200;i++)qTick(.016);return (performance.now()-t)/200})()"))
        await b.close()
asyncio.run(main())
''')
