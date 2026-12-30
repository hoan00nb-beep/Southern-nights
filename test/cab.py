import asyncio,json,sys
from playwright.async_api import async_playwright
CH=sys.argv[1] if len(sys.argv)>1 else 'Yes'
INIT="""async()=>{window.HOLD=1;TST=1;window.adv1=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
run2={money:200,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1,tr:4,sct:1,tl:1};resume();await adv1(1);window.GC=document.createElement('canvas');GC.width=4*478;GC.height=1200;window.GX=GC.getContext('2d');window.GN=0;window.shot=t=>{const d0=dark;dark*=1.5;render();render();dark=d0;GX.drawImage(cv,(GN%4)*478,(GN/4|0)*300,476,298);GX.fillStyle='#fff';GX.font='12px sans-serif';GX.fillText(t.slice(0,70),(GN%4)*478+4,(GN/4|0)*300+12);GN++};window.DONE_=0;window.PP=nobCab().then(()=>DONE_=1);return 1}"""
NEXT="""async(c)=>{if(dl){const o=dl.opts;let k=0;if(o){k=o.indexOf(c);if(k<0)k=0}dlgFull();dlgEnd(k)}for(let i=0;i<400;i++){await adv1(.1);if(DONE_){shot('after');}if(DONE_)return 'DONE scn='+scn+' cap='+document.querySelector('#cap').textContent+' flags '+JSON.stringify({cab:S.cab,hp:S.hp,tl:S.tl,sct:S.sct,chase:S.chase,nc:S.nc,drp:MP[4].drp});if(dl){await adv1(.6);shot(dl.text);return (dl.who||'me')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' / ')+']':'')}if(S.chase&&i>60)shot('chase');if(S.chase&&i>60)return 'CHASE scn='+scn}return 'TIMEOUT'}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    await g.evaluate(INIT)
    for i in range(20):
      r=await g.evaluate(NEXT,CH);print(i,r)
      if r.startswith(('DONE','CHASE','TIMEOUT')):break
    import base64;d=await g.evaluate("()=>GC.toDataURL('image/jpeg',.88)");open(f'/tmp/cab_{CH}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('ERR',E);await b.close()
asyncio.run(main())
