import asyncio,base64,sys,json
from playwright.async_api import async_playwright
OUT=sys.argv[1];EV=float(sys.argv[2]);NF=int(sys.argv[3]);T0=float(sys.argv[4])
JS="""async([EV,NF,T0])=>{window.HOLD=1;TST=1;const W=478,H=300,CO=4;const LOG=[];let hh=0;
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.9){hh=0;LOG.push((dl.who||'')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' | ')+']':''));dlgFull();dlgEnd(0)}}};
const c=document.createElement('canvas');c.width=CO*W;c.height=Math.ceil(NF/CO)*H;const x=c.getContext('2d');let n=0;
const shot=lab=>{const d0=dark;dark*=3;render();render();dark=d0;lab+=' hat:'+rider.hat+' ph:'+(S.ph?S.ph.y.toFixed(2):'-')+' cy:'+cam.y.toFixed(2)+' pit:'+cam.pitch.toFixed(2);x.drawImage(cv,(n%CO)*W,(n/CO|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='12px sans-serif';x.fillText(lab+(dl?' "'+dl.text.slice(0,40)+'"':''),(n%CO)*W+4,(n/CO|0)*H+13);n++};
{const L=[];for(let g=0;g<JG.length;g++)for(const[k,nm]of JG[g][1])if(k!=='cash')L.push([g,k,nm]);const[g,k]=L.find(q=>q[1]===42);openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click()}
let t=T0;await ad(T0);for(let i=0;i<NF&&mode!=='over';i++){shot(t.toFixed(1)+'s');await ad(EV);t+=EV}
await ad(8);LOG.push('end '+scn+' '+mode+' '+(mode==='over'?document.querySelector('#over h1').textContent+' / '+document.querySelector('#over p').textContent:''));
return JSON.stringify({LOG,img:c.toDataURL('image/jpeg',.85)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=json.loads(await g.evaluate(JS,[EV,NF,T0]));print('\n'.join(o['LOG']))
    open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())
