# starts skip points and lets them run (talk auto-advanced), photographing whenever the new rougarou / Nobody models are drawn
# python3 monskip.py "34,35" secs outprefix [html]
import asyncio,sys,json,base64
from playwright.async_api import async_playwright
IDX=[x.split(':') if ':' in x else [x,''] for x in sys.argv[1].split(',')];SECS=float(sys.argv[2]);OUT=sys.argv[3];HTML=sys.argv[4] if len(sys.argv)>4 else '/home/claude/game3d/index.html'
JS=r"""async([IDX,SECS])=>{window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};A.init=()=>{};
const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
const W=318,H=200,COLS=6,ROWS=8,sheets=[],info=[];let cvs=null,cx=null,n=0,MON=0,lastCap=-9,lastScn='',TI=0,perT=0;
const newSheet=()=>{cvs=document.createElement('canvas');cvs.width=COLS*W;cvs.height=ROWS*H;cx=cvs.getContext('2d');n=0};newSheet();
const d0=draw;draw=function(m,...r){if(m===BMD.wh)MON|=1;else if(m===BMD.nf)MON|=2;else if(m===BMD.hl||m===BMD.hr)MON|=4;return d0(m,...r)};
const shoot=()=>{const g0=sd;MON=0;const dk=dark;dark=dk*1.5;render();const m=MON;
 if(m&&(tm-lastCap>=(perT>30?4:1.6)||scn!==lastScn)&&perT<48){render();lastCap=tm;lastScn=scn;perT++;
  cx.drawImage(cv,(n%COLS)*W,(n/COLS|0)*H,W-2,H-2);cx.fillStyle='#fff';cx.font='11px sans-serif';cx.fillText(TI+' '+scn+' '+mode+' '+(m&1?'W':'')+(m&2?'F':'')+(m&4?'H':'')+' t'+tm.toFixed(0),(n%COLS)*W+4,(n/COLS|0)*H+12);
  if(++n>=COLS*ROWS){sheets.push(cvs.toDataURL('image/jpeg',.85));newSheet()}}
 dark=dk;sd=g0};
let hh=0,acc=0;
for(const[I0,CALL]of IDX){const I=+I0;const[g,k,nm]=L[I];TI=I+(CALL?' '+CALL:'');perT=0;lastCap=-9;if(mode==='over')el('#over',0);openMenu(1);document.querySelector(`[data-g="${g}"]`).click();const b=document.querySelector(`[data-j="${k}"]`);if(!b){info.push(I+' missing');continue}b.click();for(let i=0;i<30;i++){step(.05);for(let q=0;q<5;q++)await null}if(CALL)(0,eval)(CALL);const t0=tm;
 while(tm-t0<SECS&&mode!=='over'){step(.05);for(let q=0;q<5;q++)await null;if(dl&&(hh+=.05)>.6){hh=0;dlgFull();dlgEnd(0)}if((acc+=.05)>=.45){acc=0;shoot()}}
 info.push(I+' '+nm+' -> '+(mode==='over'?$('#over h1').textContent:'still '+scn+' '+mode)+' shots '+perT)}
if(n)sheets.push(cvs.toDataURL('image/jpeg',.85));return JSON.stringify({info,sheets})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':477,'height':300})).new_page();g.set_default_timeout(0);E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    o=json.loads(await g.evaluate(JS,[IDX,SECS]))
    for i,s in enumerate(o['sheets']):open('%s_%d.jpg'%(OUT,i),'wb').write(base64.b64decode(s.split(',')[1]))
    print('\n'.join(o['info']),'errors',E,'sheets',len(o['sheets']))
asyncio.run(main())
