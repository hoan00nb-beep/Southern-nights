import asyncio,json,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;let hh=0;window.LL=[];window.WANT=[];let img='';const ad=window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;LL.push((dl.who||'me')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' / ')+']':''));if(S.show==='page'&&!img){render();render();img=cv.toDataURL('image/jpeg',.9)}let c=0;if(dl.opts){const w=WANT.find(x=>dl.opts.includes(x));c=w?dl.opts.indexOf(w):dl.opts.length-1}dlgFull();dlgEnd(c)}}};
const fin=async(p,m=60)=>{let d=0;Promise.resolve(p).then(()=>d=1);for(let i=0;i<m*4&&!d;i++)await ad(.25);await ad(.4)};const use=(sc,l)=>USE[sc].find(u=>(!u.on||u.on())&&u.l()===l);
const B={money:200,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1,tr:4,sct:1};
run2={...B,tl:1};resume();await ad(1);WANT=['Yes'];await fin(nobCab());WANT=[];LL.push('--- after yes: '+JSON.stringify({cab:S.cab,hp:S.hp,tl:S.tl})+' cabin uses: '+USE.cab.filter(u=>!u.on||u.on()).map(u=>u.l()).join(' | '));
await fin(use('cab','Go to him').f());LL.push('cab '+S.cab+' cap: '+document.querySelector('#cap').textContent+' / now: '+USE.cab.filter(u=>!u.on||u.on()).map(u=>u.l()).join(' | '));
go('town',0,16,PI);await ad(14);LL.push('--- town: dlk '+S.dlk);
// Sly, badge, asked for help, never went to the cot
for(const c of[0,1]){run2={...B,tl:2,hp:1,cab:c,doc:1,hd:1,cutr:1,cel:1,door:4,el:3,dlk:1,badge:1,bs:1,tr:6};resume();await ad(1);go('cel',0,-9,PI);await ad(3);LL.push('--- Sly, cab='+c);WANT=[c?'What\\'s a visage?':'Nobody needs a new face','Nothing','Not yet','That\\'s all'];await fin(cutTalk());LL.push('vq '+S.vq)}WANT=[];
// the debt road
run2={...B,debt:1,cab:1,doc:1,dlk:1};resume();await ad(1);go('sal',0,4,PI);await ad(3);LL.push('--- debt road, saloon');WANT=['Yes'];await fin(confront());LL.push('hp '+S.hp);
const J=()=>{openJour();const t=[...document.querySelectorAll('#jin h3,#jin p')].map(e=>e.tagName==='H3'?'['+e.textContent+']':e.textContent).join(' ');shutMenu();return t};
for(const[n,st]of[['asked for help, no cot',{...B,tl:2,hp:1,dlk:1}],['asked for help, saw the cot',{...B,tl:2,hp:1,cab:1,dlk:1}],['followed, said nothing yet (old save)',{...B,tl:2,dlk:1}]]){run2=st;resume();await ad(1);go('town',0,-11,0);await ad(3);LL.push('JOURNAL '+n+': '+J()+' // hint: '+(typeof goalNow==='function'?goalNow():''))}
return JSON.stringify({LL,img})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    r=json.loads(await g.evaluate(JS));print('\n'.join(r['LL']));print('ERR',E)
    if r['img']:open('/tmp/page.jpg','wb').write(base64.b64decode(r['img'].split(',')[1]))
    await b.close()
asyncio.run(main())
