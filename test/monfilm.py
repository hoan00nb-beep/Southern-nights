# plays the saved stretches of story and photographs every moment the new rougarou head or Nobody's new face/hands are drawn
# python3 monfilm.py A B outprefix [html]
import asyncio,sys,json,base64
from playwright.async_api import async_playwright
A,B,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];HTML=sys.argv[4] if len(sys.argv)>4 else '/home/claude/game3d/index.html'
T=json.load(open('/home/claude/tests/traces.json'))[A:B]
CORE=open('/home/claude/test/core.js').read()
JS="async([SEED,T,A])=>{"+CORE+r"""
const BIG=window.BIGF,W=BIG?636:318,H=BIG?400:200,COLS=BIG?3:6,ROWS=BIG?5:8,sheets=[];let cvs=null,cx=null,n=0,MON=0,lastChk=0,lastCap=-9,lastScn='',TI=0,perT=0,kinds={};
const newSheet=()=>{cvs=document.createElement('canvas');cvs.width=COLS*W;cvs.height=ROWS*H;cx=cvs.getContext('2d');n=0};newSheet();
const d0=draw;draw=function(m,...r){if(m===BMD.wh)MON|=1;else if(m===BMD.nf)MON|=2;else if(m===BMD.hl||m===BMD.hr)MON|=4;return d0(m,...r)};
const s0=step;step=function(dt){s0(dt);if(mode==='menu'||tm-lastChk<(BIG?.2:.45))return;lastChk=tm;const g0=gs;MON=0;const dk=dark;dark=dk*1.5;render();const m=BIG&&!BIG.test(scn)?0:(window.BIGC?(eval(window.BIGC)?8:0):MON);
 if(m&&(tm-lastCap>=(BIG?window.BIGI:perT>40?6:perT>20?3:1.3)||scn!==lastScn)&&perT<(BIG?(window.BIGC?30:15):70)){render();lastCap=tm;lastScn=scn;perT++;kinds[TI]=(kinds[TI]||0)|m;
  cx.drawImage(cv,(n%COLS)*W,(n/COLS|0)*H,W-2,H-2);cx.fillStyle='#fff';cx.font='11px sans-serif';cx.fillText('#'+TI+' '+scn+' '+mode+' '+(m&1?'W':'')+(m&2?'F':'')+(m&4?'H':'')+' t'+tm.toFixed(0),(n%COLS)*W+4,(n/COLS|0)*H+12);
  if(++n>=COLS*ROWS){sheets.push(cvs.toDataURL('image/jpeg',.85));newSheet()}}
 dark=dk;gs=g0};
const bad=[];let ok=0;
for(let ti=0;ti<T.length;ti++){const t=T[ti];TI=A+ti;perT=0;lastCap=-9;await load(t.start,1);let fail=null;
 for(let si=0;si<t.steps.length&&!fail;si++){const s=t.steps[si];LOSE=s.lose;SLYW=s.sw;let ci=0;POL=(o,tx)=>{const w=(s.ch||[])[ci++];let i=o.indexOf(w);if(i<0&&/^(Go on, then|Two left|Last one)/.test(tx))i=o.findIndex(q=>!/Rumpelstiltskin|Nettlebone/.test(q));if(i<0&&!fail)fail='choice "'+w+'" not offered';return max(0,i)};
  const r=await doAct(s.a,s.seed);if(fail)break;const f=JSON.stringify(FL()),g=JSON.stringify(s.fl);
  if((CUR.over||null)!==(s.over||null))fail='step '+si+' '+s.a+': ended "'+CUR.over+'", expected "'+s.over+'"';else if(f!==g&&!s.over)fail='step '+si+' '+s.a+' flags differ'}
 if(fail)bad.push('#'+(A+ti)+' ('+t.why+') '+fail);else ok++}
if(n)sheets.push(cvs.toDataURL('image/jpeg',.85));
return JSON.stringify({ok,bad,kinds,sheets})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':954,'height':600} if len(sys.argv)>5 else {'width':477,'height':300})).new_page();g.set_default_timeout(0);E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    if len(sys.argv)>5:await g.evaluate("([r,i,c])=>{window.BIGF=new RegExp(r);window.BIGI=i;window.BIGC=c}",[sys.argv[5],float(sys.argv[6]),sys.argv[7] if len(sys.argv)>7 else ''])
    o=json.loads(await g.evaluate(JS,[1,T,A]))
    for i,s in enumerate(o['sheets']):open('%s_%d.jpg'%(OUT,i),'wb').write(base64.b64decode(s.split(',')[1]))
    print('monfilm',A,B,'ok',o['ok'],'bad',o['bad'],'errors',E,'sheets',len(o['sheets']),'kinds',o['kinds'])
asyncio.run(main())
