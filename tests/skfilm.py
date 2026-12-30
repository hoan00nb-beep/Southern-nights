# film one skip from the menu: skfilm.py "<part of its name>" [seconds between frames] -> /tmp/skfilm.jpg ; with "list" prints the names
import asyncio,sys,json,base64
from playwright.async_api import async_playwright
NAME=sys.argv[1];EV=float(sys.argv[2]) if len(sys.argv)>2 else 1.5;OPT=sys.argv[3] if len(sys.argv)>3 else ''
JS="""async([NAME,EV,OPT])=>{const OPTS=[];window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
if(NAME==='list')return{names:L.map(x=>x[2])};const it=L.find(x=>x[2].toLowerCase().includes(NAME.toLowerCase()));if(!it)return{names:['NOT FOUND']};const[g,k,n]=it;
const GC=document.createElement('canvas');GC.width=6*400;GC.height=5*252;const GX=GC.getContext('2d');let GN=0;const shot=t=>{if(GN>=30)return;const d0=dark;dark*=1.5;render();render();dark=d0;GX.drawImage(cv,(GN%6)*400,(GN/6|0)*252,398,250);GX.fillStyle='#fff';GX.font='11px sans-serif';GX.fillText(t.slice(0,60),(GN%6)*400+4,(GN/6|0)*252+11);GN++};
openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();let t=0,calm=0,h=0,nx=0,last='';
while(t<300){step(.05);for(let z=0;z<5;z++)await null;t+=.05;if(dl&&(h+=.05)>.6){h=0;last=dl.text;dlgFull();let k=0;if(dl.opts&&dl.opts.length>1){OPTS.push(dl.opts.join(' / '));const j=dl.opts.findIndex(o=>OPT&&o.toLowerCase().includes(OPT.toLowerCase()));if(j>=0)k=j}dlgEnd(k)}if(t>=nx&&mode!=='play'){nx=t+EV;shot(t.toFixed(0)+'s '+scn+' '+last)}if(mode==='over')break;if(mode==='play'){calm+=.05;if(calm>4&&t>8)break}else calm=0}
shot('end '+mode+' '+scn);return{n,mode,scn,t,opts:OPTS,over:mode==='over'?$('#over h1').textContent:'',err:[dTL.err,dTL.err2],img:GC.toDataURL('image/jpeg',.85)}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':800,'height':500})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    r=await g.evaluate(JS,[NAME,EV,OPT])
    if 'names' in r:print(' | '.join(r['names']))
    else:
      open('/tmp/skfilm.jpg','wb').write(base64.b64decode(r['img'].split(',')[1]));print(r['n'],r['mode'],r['scn'],round(r['t']),r['err'],r['over']);print('OPTS',r['opts'])
    print('ERR',E[:3]);await b.close()
asyncio.run(main())
