import asyncio,json,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;let hh=0;window.LL=[];window.WANT=[];const ad=window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;LL.push((dl.who||'me')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' / ')+']':''));let c=0;if(dl.opts){const w=WANT.find(x=>dl.opts.includes(x));c=w?dl.opts.indexOf(w):dl.opts.length-1}dlgFull();dlgEnd(c)}}};
const fin=async(p,m=60)=>{let d=0;Promise.resolve(p).then(()=>d=1);for(let i=0;i<m*4&&!d;i++)await ad(.25);await ad(.4)};const use=(sc,l)=>USE[sc].find(u=>(!u.on||u.on())&&u.l()===l);
const B={money:200,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1};
// 1. the lamp
run2={...B};resume();await ad(1);go('town',0,-11,0);await ad(4);LL.push('--- after Oscar, in town: door says "'+use('town','Try the door')?.l()+'" / Go in offered: '+!!USE.town.find(u=>u.l()==='Go in'&&Math.abs(u.x+13.2)<.1));
run2={...B,cab:1,tl:2,key:1,tr:4};resume();await ad(1);const g=go('town',0,16,PI);await ad(12);LL.push('--- back from the cabin: dlk '+S.dlk+', Go in offered: '+!!USE.town.find(u=>u.l()==='Go in'&&Math.abs(u.x+13.2)<.1));
// 2. Sly without the badge
run2={...B,cab:1,doc:1,cutr:1,cel:1,door:4,el:3,pk:1,jn:2,dlk:1};resume();await ad(1);go('cel',0,-9,PI);await ad(3);LL.push('--- Sly, no badge');await fin(cutTalk());LL.push('ev after: '+(S.ev||0));
// the saloon hint
go('sal',0,4,PI);await ad(3);LL.push('--- saloon');await fin(chat(MP[0]));LL.push('thought: '+document.querySelector('#cap').textContent);await ad(5);await fin(chat(MP[0]));
// with the badge
run2={...B,cab:1,doc:1,cutr:1,cel:1,door:4,el:3,pk:1,dlk:1,badge:1,key:1,tr:6};resume();await ad(1);go('cel',0,-9,PI);await ad(3);LL.push('--- Sly, with the badge');WANT=['Show him the badge','What about the doctor?','That\\'s all','Not yet'];await fin(cutTalk());LL.push('ev after: '+(S.ev||0));WANT=[];
// 3. journal
const J=()=>{openJour();const t=[...document.querySelectorAll('#jin h3,#jin p')].map(e=>e.tagName==='H3'?'['+e.textContent+']':e.textContent).join(' ');shutMenu();return t};
for(const[n,st]of[['after Oscar',{...B}],['key bought',{...B,key:1}],['graveyard',{...B,key:1,tr:4,sct:1}],['Nobody asked for help',{...B,key:1,tr:4,cab:1,tl:2,hp:1,dlk:1}],['doctor said fewer scruples',{...B,key:1,tr:4,cab:1,tl:2,hp:1,hd:1,doc:1,dlk:1}],['met Sly, no badge',{...B,key:1,tr:4,cab:1,tl:2,hp:1,hd:1,doc:1,dlk:1,cutr:1,door:4}],['Nobody saved, Sly dead',{...B,key:1,tr:6,cab:1,tl:2,badge:1,bs:1,pot:2,sv:2,ev:7,doc:1,cutr:1,door:4}]]){run2=st;resume();await ad(1);go('town',0,-11,0);await ad(st.cab&&!st.dlk?12:3);LL.push('JOURNAL '+n+': '+J())}
// 4. beer
run2={...B};resume();await ad(1);go('sal',-2.2,-3.2,PI);await ad(3);LL.push('--- beer: '+use('sal','Buy a beer ($10)')?.l());for(let i=0;i<3;i++){await fin(beer());LL.push('money '+S.money+' drunk '+DRK.on)}await fin(beer());LL.push('note: '+(document.querySelector('#note')||{}).textContent);const x0=pl.x;await ad(3);LL.push('drift while standing: '+Math.hypot(pl.x-x0).toFixed(2)+' roll '+cam.roll.toFixed(3));go('town',0,-11,0);await ad(3);LL.push('outside: drunk '+DRK.on);
return JSON.stringify(LL)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    print('\n'.join(json.loads(await g.evaluate(JS))));print('ERR',E);await b.close()
asyncio.run(main())
