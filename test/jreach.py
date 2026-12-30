import asyncio,json,sys
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,od:1};resume();await ad(1);go('room',-2,2.2,PI-.5);await ad(2.5);cut(1);
const p=rider;Object.assign(p,{x:.3,z:-.2,yaw:0,pose:'stand',hold:null,J:null,still:1});await ad(1.5);const out=[];
for(const t of[[.1,1.5,.45],[-.2,1.3,.5],[.3,1.8,.4],[-.3,1.0,.3],[0,2.0,.5]]){const q=[p.x+t[0],t[1],p.z+t[2]];const a=reach(p,q);p.aR=[a[0],a[1],a[2],0,0,0,.3,0];await ad(1.2);render();const h=p.hand,g=p.grip;const o=onto(p,1);for(let i=0;i<30;i++){o(q);await ad(.05);render()}const hl=p.handL;out.push('target '+t.join()+'  reach: hand off by '+Math.hypot(h[0]-q[0],h[1]-q[1],h[2]-q[2]).toFixed(3)+'  onto(left): off by '+Math.hypot(hl[0]-q[0],hl[1]-q[1],hl[2]-q[2]).toFixed(3));p.aL=null}
return JSON.stringify(out)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for F in sys.argv[1:]:
        g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
        await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
        print(F);print('\n'.join(json.loads(await g.evaluate(JS))));print('ERR',E[:3])
    await b.close()
asyncio.run(main())
