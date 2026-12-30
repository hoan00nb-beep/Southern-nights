import asyncio,base64,sys
from playwright.async_api import async_playwright
# scene ST N DT out [WxH]
SC,ST,N,DT,OUT=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5];VW,VH=map(int,(sys.argv[6] if len(sys.argv)>6 else '1000x564').split('x'))
JS="""async([SC,ST,N,DT])=>{window.HOLD=1;TST=1;const tall=innerHeight>innerWidth,BIG=N<=6,C=tall?6:BIG?2:4,W=tall?270:BIG?960:500,H=tall?520:BIG?541:284;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');
const B={money:200,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,bg:1,bs:1,vq:1,pot:2,sv:2,rump:2,jn:1,tl:2,el:1,cat:1,clue:{},q:{}};
const log=[];let lc='',TT=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);TT+=.05;for(let k=0;k<6;k++)await null;const q=$('#cap').textContent;if(q&&q!==lc){lc=q;log.push(TT.toFixed(1)+' cap '+q)}}};
run2={...B};resume();await ad(1);
if(SC==='mor'){S.lmp=1;void go('mor',0,5.35,PI);while(mode!=='play'||scn!=='mor')await ad(.05)}
if(SC==='sir'){S.lmp=1;void go('out',path(26),26,-PI/2);await ad(3);pl.x=-13;pl.z=swT(-13);for(let i=0;i<400&&!(S.si&&S.si.s);i++)await ad(.1);let i=0;while(mode==='play'&&i++<900){const q=S.si;pl.yaw=atan2(q.x-pl.x,q.z-pl.z);const d=hypot(q.x-pl.x,q.z-pl.z);if(d>4.1){pl.x+=(q.x-pl.x)/d*.12;pl.z+=(q.z-pl.z)/d*.12}await ad(.05)}log.push('met after '+i)}
if(SC==='snap'){Object.assign(S,{ros:2,lmp:2,ev:7,el:3,pk:1});void go('room',-2,2.2,PI-.5);await ad(3);cut(1);void quitting();let i=0;while(!(dl&&dl.text==='A funeral.')&&i++<4000){if(dl){dlgFull();dlgEnd(0)}await ad(.05)}dlgFull();dlgEnd(0)}
if(SC==='shop'){void go('room',-2,2.2,PI-.5);await ad(3);cut(1);void report()}
let n=0,t=0,nx=ST,hold=0;while(n<N&&t<260&&mode!=='over'){await ad(.05);t+=.05;if(dl){hold+=.05;if(hold>.9){hold=0;log.push(TT.toFixed(1)+' '+$('#dlg h2').textContent+': '+dl.text+(dl.opts?' ['+dl.opts.join('/')+']':''));let k=(dl.opts||[]).findIndex(o=>/for sale|Buy it|Give it/.test(o));dlgFull();dlgEnd(k<0?0:k)}}else hold=0;if(t>=nx){nx+=DT;render();render();x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(1)+' '+(dl?dl.text.slice(0,50):''),(n%C)*W+4,(n/C|0)*H+12);n++}
if(SC==='shop'&&mode==='play')break;if(SC!=='shop'&&mode==='play'&&t>nx+3)break}
log.push('end '+mode+' '+scn+' lmp'+S.lmp+' $'+S.money+' t'+t.toFixed(0));return[c.toDataURL('image/jpeg',.9),log.join('\\n')]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':VW,'height':VH})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    r=await g.evaluate(JS,[SC,ST,N,DT]);open(OUT,'wb').write(base64.b64decode(r[0].split(',')[1]));print(r[1]);await b.close()
asyncio.run(main())
