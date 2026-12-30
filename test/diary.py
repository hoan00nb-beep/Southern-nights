import asyncio,base64,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const LOG=[];let hh=0,L=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;L.push(dl.text);dlgFull();dlgEnd(0)}}};const fin=async(p,m=40)=>{let d=0;p.then(()=>d=1);for(let i=0;i<m*4&&!d;i++)await ad(.25);await ad(.4)};
const av=()=>USE.my.filter(u=>!u.on||u.on()).map(u=>u.l()).join(' | ');
run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1};resume();await ad(1);LOG.push('start: '+av());
await fin(brush());LOG.push('after brushing: '+av()+' | mirror cracks: '+S.ck);await fin(curtain());LOG.push('after curtain: '+av()+' | thought: '+document.querySelector('#cap').textContent);
const c=document.createElement('canvas');c.width=478;c.height=300;const p=diary();await ad(1.2);render();render();c.getContext('2d').drawImage(cv,0,0,478,300);await fin(p);LOG.push('after writing: '+av()+' | thought: '+document.querySelector('#cap').textContent);LOG.push(...L.map(l=>'  > '+l));L=[];
S.slept=1;S.btn=1;LOG.push('next morning: '+av());await fin(diary());LOG.push(...L.map(l=>'  > '+l));
return JSON.stringify({LOG,img:c.toDataURL('image/jpeg',.9)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=json.loads(await g.evaluate(JS));print('\n'.join(o['LOG']));print('ERR',E);open('/tmp/diary.jpg','wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())
