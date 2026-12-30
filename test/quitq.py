import asyncio,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];let hh=0,L=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;L.push(dl.text);let c=0;if(dl.opts){c=dl.opts.indexOf('I quit');if(c<0)c=0}dlgFull();dlgEnd(c)}}};
const B={met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,badge:1,bs:1,board:1,cab:1,pk:1,el:3,ev:7,jn:1,fin:1,fc:1};
for(const[nm,st]of[['both saved, nothing sold',{ros:1,sv:2}],['Oscar saved, Nobody burned, two sold',{ros:1,conf:1,sq:{on:1,sec:{},sold:{abel:1,cobb:1}}}],['Nobody saved, Oscar killed, all six sold',{ros:2,sv:2,sq:{on:1,sec:{},sold:{abel:1,pell:1,cobb:1,dol:1,tul:1,rec:1}}}]]){run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,...B,...st};resume();L=[];const p=go('room',-2,2.2,PI-.5).then(()=>report());for(let i=0;i<70&&!L.some(l=>/Quit breathing/.test(l));i++)await ad(.5);await ad(14);const i=L.findIndex(l=>/^You quit/.test(l));out.push(nm+' ('+(i<0?'NO QUIT OPTION':'')+')',...L.slice(i,i+8).filter(l=>/quit|Quit/.test(l)).map(l=>'   '+l))}
return JSON.stringify(out)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    print('\n'.join(json.loads(await g.evaluate(JS))));print('ERR',E);await b.close()
asyncio.run(main())
