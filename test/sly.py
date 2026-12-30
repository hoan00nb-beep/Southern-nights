# film the Sly quest: python3 sly.py <who option text> out.jpg [every] [frames]
import asyncio,base64,sys,json
from playwright.async_api import async_playwright
WHO,OUT=sys.argv[1],sys.argv[2];EV=float(sys.argv[3]) if len(sys.argv)>3 else .7;NF=int(sys.argv[4]) if len(sys.argv)>4 else 24;T0=float(sys.argv[5]) if len(sys.argv)>5 else 1.2
HTML='/home/claude/game/index.html'
JS="""async([WHO,EV,NF,T0])=>{window.HOLD=1;TST=1;const W=478,H=300,CO=4;const LOG=[];
const WANT=[WHO,'Somebody else','Not yet','That\\'s all'];let hh=0;
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.4){hh=0;LOG.push((dl.who||'')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' | ')+']':''));let c=0;if(dl.opts){c=-1;for(const w of WANT){c=dl.opts.indexOf(w);if(c>=0)break}if(c<0)c=0}dlgFull();dlgEnd(c)}}};
const c=document.createElement('canvas');c.width=CO*W;c.height=Math.ceil(NF/CO)*H;const x=c.getContext('2d');let n=0;
const shot=lab=>{render();render();x.drawImage(cv,(n%CO)*W,(n/CO|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='12px sans-serif';x.fillText(lab,(n%CO)*W+4,(n/CO|0)*H+13);n++};
{const L=[];for(let g=0;g<JG.length;g++)for(const[k,nm]of JG[g][1])if(k!=='cash')L.push([g,k,nm]);const[g,k]=L.find(q=>q[1]===41);openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(3)}
LOG.push('at '+scn+' '+mode);
if((S.wall||0)<.9){S.wall=1;S.cel=1}S.cutr=1;inCel&&0;
const pr=cutTalk();await ad(14);LOG.push('after talk '+mode+' sold '+JSON.stringify(S.sq)+' $'+S.money);
const g=WHO==='The woman at the hotel desk'?go('lob',0,4.2,PI):go('sal',-6.95,-3.75,.9);let t=T0;await ad(T0);
for(let i=0;i<NF;i++){shot((t).toFixed(1)+'s '+mode);await ad(EV);t+=EV}
await ad(6);LOG.push('end '+scn+' '+mode+' '+JSON.stringify(S.sq)+' cap '+document.querySelector('#cap').textContent);
return JSON.stringify({LOG,img:c.toDataURL('image/jpeg',.85)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=json.loads(await g.evaluate(JS,[WHO,EV,NF,T0]));print('\n'.join(o['LOG']))
    open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())
