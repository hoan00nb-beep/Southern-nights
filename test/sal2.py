import asyncio,sys,base64
from playwright.async_api import async_playwright
V=eval(sys.argv[1]);OUT=sys.argv[2];SC=sys.argv[3] if len(sys.argv)>3 else 'sal';PRE=sys.argv[4] if len(sys.argv)>4 else ''
JS="""async([V,SC,PRE])=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null;if(dl){dlgFull();dlgEnd(0)}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1};resume();void go(SC,0,1,PI);await ad(3);await(0,eval)('(async()=>{'+PRE+'})()');await ad(1);mode='cut';
const o=[];for(const[x,y,z,tx,ty,tz,f]of V){Object.assign(cam,{x,y,z,roll:0,sx:0,sy:0,fov:f},aim({x,y,z},[tx,ty,tz]));dark=1.6;render();render();dark=1;o.push(cv.toDataURL('image/jpeg',.9))}console.log(JSON.stringify([MP[4].rst,MP[4].aL,MP[4].handL,MP[4].yaw,MP[4].x,MP[4].z,MP[4].J&&MP[4].J.L]));return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':960,'height':640})).new_page();g.on("console",lambda m:print(m.text[:600]));g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    r=await g.evaluate(JS,[V,SC,PRE]);await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',')[1]),np.uint8),1) for q in r]
    while len(I)%2:I.append(I[0]*0)
    cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
asyncio.run(main())
