# every skip in the menu, played until it settles or reaches its end card
import asyncio,sys,json
from playwright.async_api import async_playwright
A,B=int(sys.argv[1]),int(sys.argv[2]);HTML=sys.argv[3]
JS="""async([A,B])=>{window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const out=[];
for(const[g,k,n]of L.slice(A,B)){openMenu(1);document.querySelector(`[data-g="${g}"]`).click();const b=document.querySelector(`[data-j="${k}"]`);if(!b){out.push([n,'MISSING']);continue}b.click();let t=0,calm=0,h=0,lines=0;
while(t<420){step(.05);for(let z=0;z<5;z++)await null;t+=.05;if(dl&&(h+=.05)>.6){h=0;lines++;dlgFull();dlgEnd(0)}if(mode==='over')break;if(floor(t/15)!==floor((t-.05)/15))lines+=' | '+t.toFixed(0)+' '+scn+' pile'+(S.pile||0).toFixed(2)+' tw'+tw.length+' dg'+(typeof DIG!=='undefined'&&DIG.st);if(mode==='play'){calm+=.05;if(calm>4&&t>8)break}else calm=0}
out.push([n,mode==='over'?$('#over h1').textContent+' / '+$('#over p').textContent:mode==='play'?'play in '+scn:'STUCK '+mode+' '+scn,+t.toFixed(0),lines]);run++;tw.length=0;dl=null;el('#dlg',0);el('#over',0);toTitle();for(let i=0;i<20;i++){step(.05);await null}}
return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+HTML+'',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=await g.evaluate(JS,[A,B]);json.dump({'r':o,'err':E},open('/tmp/skd_%d.json'%A,'w'));await b.close()
asyncio.run(main())
