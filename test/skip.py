import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{const O=[];const w=ms=>new Promise(r=>setTimeout(r,ms));TST=1;
const base={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},cat:1};
const waitfor=async(f,ms)=>{const t=performance.now();while(!f()&&performance.now()-t<ms)await w(30);return Math.round(performance.now()-t)};
run2={...base,ros:0,sct:0};resume();void go('town',14,14.8,PI/2);await waitfor(()=>mode==='play',6000);await w(500);
void watch();await w(500);SK.k=1;await w(450);O.push('ring '+SK.h.toFixed(2)+' '+$('#skp').style.opacity+' '+$('#skr').style.strokeDashoffset);await waitfor(()=>SK.ff,3000);const t=await waitfor(()=>!SK.ff,60000);SK.k=0;O.push('watch skipped in '+t+' ms '+mode+' yg '+S.yg+' '+scn+' snd '+!!A.c);await w(600);O.push('black '+$('#skf').style.opacity+' '+mode);
/* stops at a choice */run2={...base,el:0};resume();void go('doc',0,2.6,PI);await waitfor(()=>mode==='play',6000);await w(400);void docTalk();await w(300);SK.k=1;await waitfor(()=>SK.ff,3000);await waitfor(()=>!SK.ff,20000);SK.k=0;O.push('choice '+$('#dlg p').textContent+' '+$('#dlg div').textContent+' '+mode+' '+$('#skp').hidden);
/* an ending */run2={...base,sv:2,jn:2,rump:2,conf:0,pk:1,ev:7,el:3};resume();void go('room',-2,2.2,PI-.5);await waitfor(()=>mode==='play',6000);await w(300);cut(1);void quitting();await w(300);SK.k=1;await waitfor(()=>SK.ff,3000);const t3=await waitfor(()=>!SK.ff,60000);SK.k=0;O.push('ending '+t3+' '+mode+' '+$('#dlg p').textContent);
if(dl&&dl.opts)dlgEnd(0);await w(200);SK.k=1;const t4=await waitfor(()=>mode==='over',60000);SK.k=0;O.push('over '+t4+' '+mode+' '+$('#over p').textContent);return O.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':900,'height':520})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);print(await g.evaluate(JS))
    await g.evaluate("(async()=>{run2={money:100,cv:1,met:1,hc:1,ros:0,rz:1,osq:1,btn:1,slept:1,clue:{},q:{}};resume();void go('town',14,14.8,PI/2)})()");await g.wait_for_timeout(2500);await g.evaluate("(async()=>{void watch()})()");await g.wait_for_timeout(500);await g.evaluate("SK.k=1");await g.wait_for_timeout(520);await g.screenshot(path='sk.png');await b.close()
asyncio.run(main())
