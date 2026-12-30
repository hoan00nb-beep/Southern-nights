# film a whole skip from its first frame: film3.py <skip name> <hook file or -> <sec between> <option> <out.jpg> [start sec] [max frames 25]
# "<skip name>" "<js>" [seconds between frames] [option text to pick] [html]
import asyncio,sys,json,base64
from playwright.async_api import async_playwright
NAME=sys.argv[1];HOOK='' if sys.argv[2]=='-' else open(sys.argv[2]).read();EV=float(sys.argv[3]);OPT=sys.argv[4];OUT=sys.argv[5];T0=float(sys.argv[6]) if len(sys.argv)>6 else 0;NF=int(sys.argv[7]) if len(sys.argv)>7 else 25;HTML='/home/claude/game/index.html'
JS="""async([NAME,HOOK,EV,OPT,T0,NF])=>{window.HOLD=1;TST=1;window.RALL=0;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const OPTS=[],ERR=[];window.addEventListener('unhandledrejection',e=>ERR.push('REJ '+(e.reason&&e.reason.stack||e.reason)));window.addEventListener('error',e=>ERR.push('ERR '+e.message));
const it=L.find(x=>x[2].toLowerCase().includes(NAME.toLowerCase()));if(!it)return{n:'NOT FOUND'};const[g,k,n]=it;
const GC=document.createElement('canvas');GC.width=5*400;GC.height=Math.ceil(NF/5)*252;const GX=GC.getContext('2d');let GN=0;const shot=t=>{if(GN>=NF)return;const d0=dark;dark*=1.5;try{render();render()}catch(e){ERR.push('RENDER '+e.stack)}dark=d0;GX.drawImage(cv,(GN%5)*400,(GN/5|0)*252,398,250);GX.fillStyle='#fff';GX.font='11px sans-serif';GX.fillText(t.slice(0,60),(GN%5)*400+4,(GN/5|0)*252+11);GN++};
openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();let t=0,calm=0,h=0,nx=0,last='';
const loop=async(T,film)=>{calm=0;const t0=t;while(t-t0<T){try{step(.05)}catch(e){ERR.push('STEP '+e.stack);break}if(film&&window.RALL){try{render()}catch(e){if(ERR.length<3)ERR.push('RENDER@'+t.toFixed(2)+' '+scn+' '+String(e.stack).slice(0,500))}}for(let z=0;z<5;z++)await null;t+=.05;if(dl&&(h+=.05)>.6){h=0;last=dl.text;dlgFull();let j0=0;if(dl.opts&&dl.opts.length>1){OPTS.push(dl.opts.join(' / '));const j=dl.opts.findIndex(o=>OPT&&o.toLowerCase().includes(OPT.toLowerCase()));if(j>=0)j0=j}dlgEnd(j0)}if(film&&t>=nx&&mode!=='play'&&(!window.FCOND||window.FCOND())){nx=t+EV;shot(t.toFixed(0)+'s '+scn+' '+last)}if(mode==='over')break;if(mode==='play'){calm+=.05;if(calm>(window.CALM||6)&&t-t0>(window.TMIN||8))break}else calm=0}};
const pre=mode+' '+scn;nx=T0;window.SAID=[];const say0=say;say=(w,x,o)=>{SAID.push(t.toFixed(0)+' '+(w||'(you)')+': '+x+(o?' ['+o.join(' / ')+']':''));return say0(w,x,o)};if(HOOK){await loop(20,0);nx=t;try{await eval('(async()=>{'+HOOK+'})()')}catch(e){ERR.push('HOOK '+e.stack)}}await loop(300,1);shot('end '+mode+' '+scn);
return{said:SAID,n,pre,mode,scn,t,opts:OPTS,ERR,audio:[!!A.c,A.c&&A.c.state,!!A.buf,Object.keys(A).filter(k=>/buf|spr|sfx/i.test(k)).join(',')],over:mode==='over'?$('#over h1').textContent:'',err:[dTL.err,dTL.err2],img:GC.toDataURL('image/jpeg',.85)}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=await (await b.new_context(viewport={'width':800,'height':500})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:600]));g.on('console',lambda m:E.append('C '+m.text[:300]) if m.type=='error' and 'ERR_' not in m.text else 0)
    await g.goto(HTML if HTML.startswith('http') else 'file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    r=await g.evaluate(JS,[NAME,HOOK,EV,OPT,T0,NF])
    if 'img' in r:open(OUT,'wb').write(base64.b64decode(r.pop('img').split(',')[1]))
    said=r.pop('said',[]);print(json.dumps(r)[:1500]);print('\n'.join('  '+x[:170] for x in said));print('PAGEERR',E[:4]);await b.close()
asyncio.run(main())
