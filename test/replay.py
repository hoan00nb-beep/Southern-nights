# plays saved stretches of the game back and checks they still end up in the same place
import asyncio,sys,json
from playwright.async_api import async_playwright
A,B,HTML=int(sys.argv[1]),int(sys.argv[2]),(sys.argv[3] if len(sys.argv)>3 else '/home/claude/game/index.html')
T=json.load(open('/home/claude/tests/traces.json'))[A:B]
CORE=open('/home/claude/test/core.js').read()
JS="async([SEED,T])=>{"+CORE+r"""
/* the recordings were made before Mr. Sly needed the badge and before the doctor's lamp waited for the cabin */if(typeof LAMPW!=='undefined'){LAMPW=0;SLYB=0;if(typeof CABN!=='undefined')CABN=0;if(typeof SIRQ!=='undefined')SIRQ=0;if(typeof DOC1!=='undefined')DOC1=0;if(typeof TINZ!=='undefined')TINZ=0;if(typeof DICEL!=='undefined')DICEL=0;if(typeof WAITQ!=='undefined')WAITQ=0}
const bad=[];let ok=0,YLOSE=0;
for(let ti=0;ti<T.length;ti++){const t=T[ti];await load(t.start,1);let fail=null;
 for(let si=0;si<t.steps.length&&!fail;si++){const s=t.steps[si];LOSE=s.lose;YLOSE=/He saw you|heard you move/.test(s.over||'')?1:0;SLYW=s.sw;let ci=0;POL=(o,tx)=>{if(/^(You've brought me something|Who else have you got)/.test(tx))return o.indexOf('Not yet');let w=(s.ch||[])[ci++];if(w==='South. I lost him')w=(s.ch||[])[ci++];w=({'What happens now?':'What shall we do now?','The man upstairs sold it to me':'The man across the hall sold it to me','I sold Bibles':'Preacher','A little of everything':'Carpenter','You could still go':'You had no choice','There\'s a cabin, out in the trees':'South. There\'s a cabin, out in the trees'})[w]||w;let i=o.indexOf(w);if(i<0&&/^(Go on, then|Two left|Last one)/.test(tx))i=o.findIndex(q=>!/Rumpelstiltskin|Nettlebone/.test(q));if(i<0&&!fail)fail='choice "'+w+'" not offered at "'+tx.slice(0,50)+'" ('+o.join(' / ')+')';return max(0,i)};
  const r=await doAct(s.a,s.seed);if(fail)break;const f=JSON.stringify(FL()),g=JSON.stringify(s.fl);
  if((CUR.over||null)!==(s.over||null))fail='step '+si+' '+s.a+': ended "'+CUR.over+'", expected "'+s.over+'"';else if(f!==g&&!s.over){const a=FL(),d=[];for(const k of new Set([...Object.keys(a),...Object.keys(s.fl)]))if(a[k]!==s.fl[k])d.push(k+' '+s.fl[k]+'->'+a[k]);fail='step '+si+' '+s.a+': '+d.join(', ')}}
 if(fail)bad.push('#'+ti+' ('+t.why+') '+fail);else ok++}
return JSON.stringify({ok,bad,prob:PROB})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.set_default_timeout(0);E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    o=json.loads(await g.evaluate(JS,[1,T]));o['err']=E;json.dump(o,open('/tmp/replay_%d.json'%A,'w'));print('replay',A,B,'ok',o['ok'],'bad',len(o['bad']),'errors',len(E))
asyncio.run(main())
