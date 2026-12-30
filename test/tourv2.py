import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];TI=int(sys.argv[2]);OUT=sys.argv[3]
JS="""async(TI_)=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};await ad(1);const L=['mode '+mode];TI=TI_;TT=-1;
const c=document.createElement('canvas');c.width=3*640;c.height=400;const x=c.getContext('2d');const TS=TI_===1?[5.5,1.5,1.5]:[.05,.1,.3];for(let n=0;n<3;n++){await ad(TS[n]);render();render();x.drawImage(cv,n*640,0,638,398)}L.push('scn '+scn+' TI '+TI+' LM '+JSON.stringify({x:LM.x,y:LM.y,z:LM.z,pose:LM.pose,lean:LM.lean,k:LM.J&&LM.J.k,sh:LM.sh_}));
return JSON.stringify({L,img:c.toDataURL('image/jpeg',.9)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    o=json.loads(await g.evaluate(JS,TI));print(o['L']);open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));print('ERR',E[:3]);await b.close()
asyncio.run(main())
