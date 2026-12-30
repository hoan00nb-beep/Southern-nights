import asyncio,json,sys,base64
from playwright.async_api import async_playwright
INIT="""async()=>{window.HOLD=1;TST=1;window.adv1=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
run2={money:200,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1,tr:4,sct:1,tl:1};resume();await adv1(1);cut(1);return scn}"""
SEE="""async(a)=>{const[who,dist,up,side,drop]=a;const L={abel:MP[0],pell:MP[1],cobb:MP[2],nobody:MP[4],tul:PE.tul,osc:osc,you:you,hale:MP[3]},p=L[who];if(!p)return 'none';
const b=bodyM(p),h=[b.hd[12],b.hd[13],b.hd[14]],l=Math.hypot(b.hd[8],b.hd[10])||1,fx=b.hd[8]/l,fz=b.hd[10]/l,c=Math.cos(side),sn=Math.sin(side),dx=fx*c+fz*sn,dz=-fx*sn+fz*c;
const P={x:h[0]+dx*dist,y:h[1]+up,z:h[2]+dz*dist},A=[h[0],h[1]-drop,h[2]];Object.assign(cam,P,aim(P,A),{fov:42});await adv1(.2);Object.assign(cam,P,aim(P,A),{fov:42});const d0=dark;dark*=1.6;render();render();dark=d0;window.LAST=cv.toDataURL('image/jpeg',.9);return scn+' '+p.name+' pose '+p.pose+' bm '+(p._bm?p._bm.k:p._bm)}"""
async def main():
  shots=json.loads(sys.argv[1]);pre=sys.argv[2] if len(sys.argv)>2 else None;out=sys.argv[3] if len(sys.argv)>3 else '/tmp/look10.jpg'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':480})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    print(await g.evaluate(INIT))
    if pre:print(await g.evaluate(pre))
    from PIL import Image;import io;ims=[]
    for a in shots:
      print(await g.evaluate(SEE,a));d=await g.evaluate('()=>LAST');ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((640,480)))
    n=len(ims);cols=min(4,n);rows=(n+cols-1)//cols;W=Image.new('RGB',(640*cols,480*rows))
    for i,im in enumerate(ims):W.paste(im,(640*(i%cols),480*(i//cols)))
    if W.width>1920:W=W.resize((1920,int(W.height*1920/W.width)))
    W.save(out,quality=85);print('ERR',E[:3]);await b.close()
asyncio.run(main())
