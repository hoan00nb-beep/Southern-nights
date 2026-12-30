import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/game3d/index.html'
SHOTS=sys.argv[2] if len(sys.argv)>2 else 'std'
JS="""async(SH)=>{window.HOLD=1;TST=1;let hh=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;dlgFull();dlgEnd(0)}}};
run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,od:1};resume();await ad(1);go('room',-2,2.2,PI-.5);await ad(2.5);cut(1);
const p=rider;const N=SH.length,cols=3,CW=640,CH=400,rows=Math.ceil(N/cols),c=document.createElement('canvas');c.width=cols*CW;c.height=rows*CH;const x=c.getContext('2d');let n=0;
for(const s of SH){Object.assign(p,{hide:0,J:null,pose:'stand',walk:0,lean:0,hp:0,hr:0,hy:0,smile:1,mo:0,gape:0,jo:0,blink:0,aR:null,aL:null,look:null,stare:1,hold:'lantern',htilt:0,...(s.p||{})});if(s.js)eval(s.js);await ad(s.t||.6);const a=s.a??0,d=s.d??3,hh2=s.y??1.5,q={x:p.x+Math.sin(p.yaw+a)*d,y:s.cy??1.5,z:p.z+Math.cos(p.yaw+a)*d};Object.assign(cam,{...q,...aim(q,[p.x,hh2,p.z]),fov:s.fov||60,roll:0,sx:0,sy:0});const d0=dark;dark=d0*(s.dk||1.7);render();render();dark=d0;x.drawImage(cv,(n%cols)*CW,(n/cols|0)*CH,CW-2,CH-2);x.fillStyle='#ff0';x.fillText(s.n||'',(n%cols)*CW+4,(n/cols|0)*CH+12);n++}
return c.toDataURL('image/jpeg',.9)}"""
STD=[dict(n='front',d=4.2,y=1.35,cy=1.4),dict(n='3/4',a=.7,d=4.2,y=1.35,cy=1.4),dict(n='side',a=1.57,d=4.2,y=1.35,cy=1.4),dict(n='back',a=3.14,d=4.2,y=1.35,cy=1.4),
 dict(n='face smile1 mo0',d=1.1,y=2.38,cy=2.3,fov=45),dict(n='face smile.1',d=1.1,y=2.38,cy=2.3,fov=45,p=dict(smile=.1)),dict(n='smile1 mo1',d=1.1,y=2.38,cy=2.3,fov=45,p=dict(mo=1)),dict(n='gape1 ',d=1.1,y=2.38,cy=2.3,fov=45,p=dict(mo=1,gape=1))]
SETS={'std':STD}
exec(open('/home/claude/test/jsets.py').read()) if __import__('os').path.exists('/home/claude/test/jsets.py') else None
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None)
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    try:
        await g.click('#skip',timeout=5000)
        open('/tmp/jview.jpg','wb').write(base64.b64decode((await g.evaluate(JS,SETS[SHOTS])).split(',')[1]))
    except Exception as e:print('EXC',str(e)[:600])
    print('ERR',E[:6]);await b.close()
asyncio.run(main())
