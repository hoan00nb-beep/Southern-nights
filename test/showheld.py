# Pictures of a place in the game from chosen spots, for showing Noah held work next to the live game.
#   python3 showheld.py SPEC.json OUT.jpg
# SPEC.json: {"title": "...", "rows": [{"label": "...", "html": "/home/claude/game/v124.html", "scene": "bsh",
#             "set": "optional js run once the place has loaded", "views": [["what it shows", x,y,z, lookx,looky,lookz, fov], ...]}, ...]}
# Each row is one line of pictures. The camera is put where the spec says; nobody is walked there.
import asyncio,sys,json,base64,io,textwrap
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
JS=r"""async([SC,SET,V])=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null;if(dl){dlgFull();dlgEnd(0)}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,el:1,cat:1,clue:{},q:{}};resume();void go(SC,0,1,PI);await ad(3);
if(SET)(0,eval)(SET);const o=[];for(const[,x,y,z,tx,ty,tz,f]of V){mode='cut';Object.assign(cam,{x,y,z,roll:0,sx:0,sy:0,fov:f||62},aim({x,y,z},[tx,ty,tz]));const d0=dark;dark=1.5;render();render();dark=d0;o.push(cv.toDataURL('image/jpeg',.92))}return{o,scn}}"""
def font(s):
    try:return ImageFont.load_default(size=s)
    except TypeError:return ImageFont.load_default()
async def main():
    S=json.load(open(sys.argv[1]));out=sys.argv[2];rows=[]
    async with async_playwright() as p:
        for R in S['rows']:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
            g=await (await b.new_context(viewport={'width':960,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await g.goto('file://'+R['html'],wait_until='domcontentloaded');await g.wait_for_timeout(1500)
            r=await g.evaluate(JS,[R['scene'],R.get('set',''),R['views']]);await b.close()
            if r['scn']!=R['scene'] or E:print('PROBLEM in row',R['label'],'| place reached:',r['scn'],'| errors:',E)
            rows.append([Image.open(io.BytesIO(base64.b64decode(q.split(',')[1]))).convert('RGB') for q in r['o']])
    CW,CH,PAD,TOP=620,400,14,70;n=max(len(r) for r in rows)
    im=Image.new('RGB',(PAD+n*(CW+PAD),TOP+len(rows)*(CH+86)),(24,18,18));d=ImageDraw.Draw(im);d.text((PAD,18),S['title'],fill=(239,230,210),font=font(32))
    for i,(R,pics) in enumerate(zip(S['rows'],rows)):
        y=TOP+i*(CH+86);d.text((PAD,y+4),R['label'],fill=(230,170,120),font=font(24))
        for k,pic in enumerate(pics):
            x=PAD+k*(CW+PAD);t=pic.copy();t.thumbnail((CW,CH-0));im.paste(t.resize((CW,int(CW*t.height/t.width))) if t.width<CW else t,(x,y+38))
            for q,ln in enumerate(textwrap.wrap(R['views'][k][0],62)[:2]):d.text((x,y+38+int(CW*pic.height/pic.width)+4+q*19),ln,fill=(200,192,178),font=font(16))
    im.save(out,quality=90);print('sheet',out,im.size)
asyncio.run(main())
