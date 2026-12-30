import asyncio,json,sys
from playwright.async_api import async_playwright
JS="""()=>{const o={};const pick=p=>{const r={};for(const k of ['name','h','w','hs','nk','fat','skirt','hat','limb','bp','coat','pants','shirt','dress','slv','acc','sk','glove','shoes','hatc','bun','cuff','frame','ribbon','fingers','lens','specs','round','sus','left','hsz']){if(p[k]!==undefined)r[k]=p[k]}r.f={rx:p.f.rx,ry:p.f.ry,rz:p.f.rz,skin:p.f.skin,hairc:p.f.hairc,gaunt:p.f.gaunt,taper:p.f.taper,chin:p.f.chin,nose:p.f.nose,brow:p.f.brow,old:p.f.old,longh:p.f.longh,stash:p.f.stash,beard:p.f.beard,stub:p.f.stub,frown:p.f.frown};const b=bodyM(p);r.hipY=b.hip;r.t=[b.t[12],b.t[13],b.t[14]];r.hd=[b.hd[12],b.hd[13],b.hd[14]];r.hdS=Math.hypot(b.hd[0],b.hd[1],b.hd[2]);r.pose=p.pose;return r};
const L={abel:MP[0],pell:MP[1],cobb:MP[2],hale:MP[3],nobody:MP[4],dol:PE.dol,tul:PE.tul,cor:PE.cor,drk:PE.drk,osc:osc,rec:rec,kell:kell};for(const k in L){const p=L[k];const s={pose:p.pose,x:p.x,z:p.z,yaw:p.yaw,y:p.y};Object.assign(p,{pose:'stand',x:0,z:0,yaw:0,y:0,J:null});o[k]=pick(p);Object.assign(p,s)}
o.SHW=typeof SHW!=='undefined'?SHW:null;return JSON.stringify(o)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    r=json.loads(await g.evaluate(JS));json.dump(r,open('/home/claude/refs/cast_now.json','w'),indent=1);print(json.dumps(r['pell']));print('SHW',r['SHW'],E)
    await b.close()
asyncio.run(main())
