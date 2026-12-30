import asyncio,sys
from playwright.async_api import async_playwright
SZ=[tuple(map(int,a.split('x'))) for a in sys.argv[1].split(',')];MODE=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,H in SZ:
      g=await (await b.new_context(viewport={'width':W,'height':H},has_touch=True)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
      await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.ad=async(s,c)=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null;if(c&&c())return 1}return 0};window.sh=async()=>{render();const u=cv.toDataURL();let im=document.getElementById('_i');if(!im){im=new Image();im.id='_i';im.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(im)}im.src=u;await im.decode()};
      run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bs:1,vq:1,el:3,cat:1,pk:1,ev:1,clue:{},q:{}};resume();void go('cel',0,-8.6,PI);await ad(2.5);void cutTalk();await ad(3);
      const ps=LD.sly;LD.sly=(d,y,o,t)=>{window.SD=d;window.SY=y;const v=ps(d,y,o,t);window.SV=v;window.LIE=v&&LD.has([...d,...y],v.f)<v.n;return v}}""")
      n=[0]
      async def snap(l):
        await g.evaluate("sh()");await g.screenshot(path=f'dc_{W}_{n[0]:02d}{l}.png');n[0]+=1
      for i in range(40):
        st=await g.evaluate("""async()=>{if(dl){dlgFull();const o=dl.opts||[];let k=o.findIndex(t=>/play for|This badge/.test(t));dlgEnd(k<0?0:k)}await ad(.5);return !!$('#rul')}""")
        if st: break
      await snap('rules');await g.evaluate("$('#rul button').click()")
      shots=set()
      async def once(l):
        if l not in shots: shots.add(l);await snap(l)
      for t in range(400):
        await g.evaluate("ad(.05)")
        s=await g.evaluate("({m:mode,b:[...document.querySelectorAll('#btns button')].map(x=>x.textContent),cig:kell.cig||0,y:$('#talk').className,lit:document.querySelectorAll('.ld .die.lit').length,ld:S.ld,dl:dl&&dl.text})")
        if not s['ld'] and t>5: break
        if s['cig']>.95 and MODE!='q': await once('glow')
        if MODE=='slam' and s['b']==[] and await g.evaluate("$('#talk').textContent===''&&kell.aR&&kell.aR[6]===1"):
          for z in range(12): await snap('s');await g.evaluate('ad(.05)')
          break
        if s['y']=='yell':
          await g.evaluate("ad(.15)");await once('yell')
        if s['b']:
          if s['b'][0] in('Next round','Get up'): await once('res'+s['b'][0][:3]);await g.evaluate("(async()=>{$('#btns button').click();await ad(.2)})()");continue
          await once('ask' if len(s['b'])==1 else 'ask2')
          # win: call when he lies, otherwise say something that's true
          await g.evaluate("""async(M)=>{const b=[...document.querySelectorAll('#btns button')];if(M!=='win'){const f=[...document.querySelectorAll('.fc button')][5];f.click();const pl=document.querySelectorAll('.st button')[1];pl.click();document.querySelectorAll('.st button')[1].click();document.querySelectorAll('.st button')[1].click();document.querySelectorAll('.st button')[1].click();document.querySelector('#btns button').click()}else{if(b.length>1&&window.LIE)b[1].click();else b[0].click()}window.LIE=0;await ad(.1)}""",MODE)
      print(W,'done',t,await g.evaluate("[mode,S.jud||0]"))
      for i in range(12):
        t=await g.evaluate("(async()=>{await ad(2.4);return dl?[$('#dlg h2').textContent,dl.text]:[mode,$('#cap').textContent]})()");print(t)
        if 'Judge' in t[1]: await snap('judge')
        if t[0] in('play','over') or MODE=='slam': break
        await g.evaluate("(async()=>{if(dl){dlgFull();dlgEnd(0)}await ad(2.6)})()")
      print(await g.evaluate("[S.jud||0,S.pot,mode]"))
      if MODE=='win':
        await g.evaluate("(async()=>{if(mode==='play'){openJour();await ad(.2)}})()");await snap('jour')
    await b.close()
asyncio.run(main())
