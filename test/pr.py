import asyncio,sys
from playwright.async_api import async_playwright
JS=r"""async()=>{window.HOLD=1;TST=1;A.init=()=>{};const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};const o=[];
run2={money:170,cv:1,clue:{},q:{},met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,cab:1,bk:1,rump:2,jn:2,nm:2,nameK:1,hp:1,tl:2,el:3,cat:1,pk:1,ch2:1,jk:1,ps:1,tb:1,aw:1,hd:1};resume();await adv(1);
for(const sc of ['room']){void go(sc,sc==='room'?-2:0,sc==='room'?2.2:1.6,PI);await adv(3);o.push(sc+' mode '+mode+' scn '+scn+' USE: '+USE[scn].map(u=>u.l()+'@'+u.x.toFixed(1)+','+u.z.toFixed(1)+(u.on?(u.on()?' on':' OFF'):'')).join(' ; '));
 for(const u of USE[scn]){if(u.on&&!u.on())continue;if(!/Talk|Go to|Tell him/.test(u.l()))continue;pl.x=u.x;pl.z=u.z+1;near=u;u.f();let t=0;const seen=[];while(t++<400){await adv(.05);if(dl){seen.push(dl.text+' => '+JSON.stringify(dl.opts));dlgFull();await null;if(dl.opts&&dl.opts.length>1){const j=dl.opts.findIndex(t=>/sale|Buy/.test(t));if(j<0)break;dlgEnd(j);continue}dlgEnd(0);}if(mode==='play'&&t>60)break}o.push('  '+u.l()+': '+seen.join(' || '));
 let g=0;while(dl&&g++<30){dlgFull();await null;dlgEnd(dl.opts?dl.opts.length-1:0);await adv(.1)}await adv(3)}}
return o.join('\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700],flush=True))
    await g.goto('file://'+sys.argv[1],wait_until='domcontentloaded');await g.wait_for_timeout(1200);print(await g.evaluate(JS));await b.close()
asyncio.run(main())
