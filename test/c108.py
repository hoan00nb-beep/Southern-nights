import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':844,'height':390},has_touch=True)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
    r=await g.evaluate("""async()=>{window.HOLD=1;TST=1;const out=[];const ad=async(s)=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null;if(dl){out.push('  '+$('#dlg h2').textContent+': '+dl.text);dlgFull();dlgEnd(0)}const c=$('#cap').textContent;if(c&&c!==window._c){window._c=c;out.push('  cap: '+c)}}};
    window.pic=async()=>{render();render();const u=cv.toDataURL();let im=document.getElementById('_i');if(!im){im=new Image();im.id='_i';im.style.cssText='position:absolute;inset:0;width:100%;height:100%';cv.after(im)}im.src=u;await im.decode()};window.ad=ad;window.out=out;
    beginAt&&0;return 1}""".replace("beginAt&&0;",""))
    print(await g.evaluate("""async()=>{run2={money:100,cv:1,met:0,clue:{},q:{},said:{name:1}};resume();await ad(2);S.ch2=0;S.met=0;S.door=0;S.corner=0;PE.cor.hide=0;rider.hide=0;void go('sal',-5,-4,-1.8);await ad(3);PE.cor.hide=0;S.dr=0;S.door=0;
      const near=()=>SC.sal&&hs().filter?0:0;const can=()=>{return !S.door&&(S.ch2||S.corner<3)};
      for(let i=0;i<4;i++){out.push('try '+i+' can='+can()+' corner='+S.corner+' door='+S.door);if(can()){void corner();await ad(6)}}
      out.push('JOB');S.ch2=1;S.met=1;rider.hide=1;MP[3].hide=1;out.push('can='+can()+' hidden='+PE.cor.hide);void corner();await ad(9);out.push('door='+S.door+' hidden='+PE.cor.hide+' mode='+mode);return out.join('\\n')}""".replace("const near=()=>SC.sal&&hs().filter?0:0;","")))
    await g.evaluate("(async()=>{MP[3].hide=1;Object.assign(pl,{x:0,z:1,yaw:PI,pitch:0});await ad(1);await pic()})()");await g.screenshot(path='c108_bar.png')
    await g.evaluate("(async()=>{document.getElementById('_i').remove();openJour();await ad(.3);const J=$('#jin');[...J.querySelectorAll('h2')].find(h=>/Nobody/.test(h.textContent)).scrollIntoView();})()");await g.screenshot(path='c108_j.png')
    print(await g.evaluate("$('#jin').innerText"))
    await b.close()
asyncio.run(main())
