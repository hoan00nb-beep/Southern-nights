import asyncio,json,sys
from playwright.async_api import async_playwright
JS="""()=>{const o={};const L={abel:MP[0],pell:MP[1],cobb:MP[2],hale:MP[3],nobody:MP[4],tul:PE.tul,osc:osc,you:you};
for(const k in L){const p=L[k];const r={};for(const a of ['name','h','w','hs','nk','round','fat','skirt','dress','hat','limb','garter','mourn','cuff','glove','hglv','wrap','fingers','ribbon','drape','hsz','sus','bun','star'])if(p[a]!=null)r[a]=p[a];
r.acc=(p.acc||[]).map(a=>a[0]);r.f={};for(const a in p.f){const v=p.f[a];if(typeof v==='number'||typeof v==='string')r.f[a]=v}
const b=bodyM(p);r.t=[b.t[12]-p.x,b.t[13]-(p.y||0),b.t[14]-p.z];r.hd=[b.hd[12]-p.x,b.hd[13]-(p.y||0),b.hd[14]-p.z];r.hdS=Math.hypot(b.hd[4],b.hd[5],b.hd[6]);r.hip=b.hip;r.pose=p.pose;r.yaw=p.yaw;o[k]=r}
o.SHW=String(SHW);o.ACC=Object.keys(ACC);o.bodyM=String(bodyM).slice(0,1500);return JSON.stringify(o)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    r=json.loads(await g.evaluate(JS));json.dump(r,open('/home/claude/refs/cast_bones.json','w'),indent=1)
    for k,v in r.items():
        if isinstance(v,dict):print(k,json.dumps({a:(round(x,4) if isinstance(x,float) else x) for a,x in v.items() if a not in('f',)})[:420])
    print('ACC',r['ACC']);print(r['bodyM']);print(E)
    await b.close()
asyncio.run(main())
