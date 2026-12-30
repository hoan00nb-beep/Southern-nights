# The phone and iPad check. Plays the start of the game on a touch screen at four screen sizes, with real finger
# taps and drags (not test shortcuts) for everything a thumb does, and takes a picture at each stop.
#   python3 phone.py A B [game.html]   -> runs screen sizes A..B-1, writes /tmp/phone_<n>.json and /tmp/phone/<n>_<stop>.png
#   python3 phone.py sheet OUT.jpg     -> lays the pictures out on one sheet for Noah
# It is Chrome set to a phone-sized touch screen, not a real iPhone's Safari. It checks layout and touch, not speed.
import asyncio,sys,json,os,glob,textwrap
from playwright.async_api import async_playwright
SIZES=[('iPhone, on its side',844,390),('iPhone, upright',390,844),('iPad, on its side',1180,820),('iPad, upright',820,1180)]
STOPS=['Title','Opening','Walking','Left thumb','Menu','Talking','Card table']
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
# what is on screen and where: every button the player can see, as [name, left, top, right, bottom]
SEEN=r"""(qs)=>{const o=[];for(const q of qs)for(const e of document.querySelectorAll(q)){if(e.hidden||e.closest('[hidden]'))continue;const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||+s.opacity===0)continue;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)continue;let sc=0;for(let a=e.parentElement;a;a=a.parentElement){const y=getComputedStyle(a).overflowY;if((y==='auto'||y==='scroll')&&a.scrollHeight>a.clientHeight+1){sc=1;break}}o.push([(e.id?'#'+e.id:q)+' "'+(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,22)+'"',r.left,r.top,r.right,r.bottom,sc])}return{b:o,w:innerWidth,h:innerHeight,sw:document.documentElement.scrollWidth}}"""
async def one(p,n,html):
    name,W,H=SIZES[n];R={'name':name,'w':W,'h':H,'bad':[],'ok':[],'notes':[],'shots':[]}
    def chk(ok,what,why=''):
        (R['ok'] if ok else R['bad']).append(what+((' ('+why+')') if why and not ok else ''))
        return ok
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    c=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=2)
    g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
    cdp=await c.new_cdp_session(g)
    async def fingers(kind,pts):   # real touches, straight into the browser
        await cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':x,'y':y,'id':i,'radiusX':9,'radiusY':9,'force':1} for i,x,y in pts]})
    async def shot(stop):
        f='/tmp/phone/%d_%d.png'%(n,STOPS.index(stop));await g.screenshot(path=f);R['shots'].append(stop)
    async def fits(stop,qs,need=()):
        """every button the player can see is whole, on the screen, and not under another one"""
        s=await g.evaluate(SEEN,list(qs));B=s['b'];names=' '.join(x[0] for x in B)
        for q in need:chk(('#'+q+' ') in names,stop+': the '+q+' button is showing','not found')
        # a button further down a list that scrolls is fine: a finger can scroll to it. It still has to fit side to side.
        off=[x[0] for x in B if x[1]<-1 or x[3]>s['w']+1 or (not x[5] and (x[2]<-1 or x[4]>s['h']+1))]
        chk(not off,stop+': every button is whole and on the screen, or a scroll away',', '.join(off)[:160])
        B=[x for x in B if x[2]>=-1 and x[4]<=s['h']+1]
        ov=[B[i][0]+' over '+B[j][0] for i in range(len(B)) for j in range(i+1,len(B)) if min(B[i][3],B[j][3])-max(B[i][1],B[j][1])>2 and min(B[i][4],B[j][4])-max(B[i][2],B[j][2])>2]
        chk(not ov,stop+': no button sits on top of another',', '.join(ov)[:160])
        small=[x[0] for x in B if min(x[3]-x[1],x[4]-x[2])<30]
        chk(not small,stop+': every button is big enough for a thumb',', '.join(small)[:160])
        chk(s['sw']<=s['w']+1,stop+': the page is not wider than the screen','%d wide on a %d screen'%(s['sw'],s['w']))
    async def tap(q):
        r=await g.evaluate("q=>{const e=document.querySelector(q);if(!e||e.hidden)return null;e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}",q)
        if not r:return False
        await g.wait_for_timeout(120);await g.touchscreen.tap(r[0],r[1]);return True
    async def until(js,ms,poke=None):
        t=0
        while t<ms:
            if await g.evaluate(js):return True
            if poke:await poke()
            await g.wait_for_timeout(250);t+=250
        return False
    async def tapdlg():   # a finger on the talk box; if it is asking a question, the first answer
        if await g.evaluate("!!dl&&!!dl.done&&!!dl.opts"):await tap('#dlg button')
        elif await g.evaluate("!!dl"):await tap('#dlg')
    async def stand(x,z,tx,tz):   # put the player down facing a thing (a test shortcut; walking there is not what this checks)
        await g.evaluate("([x,z,tx,tz])=>{pl.x=x;pl.z=z;pl.yaw=atan2(tx-x,tz-z);pl.pitch=0}",[x,z,tx,tz])
    BTN=['#title button','#fs','#mute','#menu','#jbtn','#run','#cro','#act','#pause button','#dlg button','#btns button','#quit']
    try:
        await g.goto('file://'+html,wait_until='domcontentloaded');await g.wait_for_timeout(1800)
        # ---- the title
        chk(await g.evaluate("touch===true&&mode==='title'"),'Title: the game sees a touch screen')
        await fits('Title',BTN,need=['go']);await shot('Title')
        # a button lying across the title art is a thing for Noah to look at, not a failure: everything still works
        lg=await g.evaluate("""(()=>{const i=document.querySelector('#title h1 img');if(!i)return[];const a=i.getBoundingClientRect(),o=[];for(const q of['#fs','#mute']){const e=document.querySelector(q);if(!e||e.hidden)continue;const r=e.getBoundingClientRect(),w=Math.min(a.right,r.right)-Math.max(a.left,r.left),h=Math.min(a.bottom,r.bottom)-Math.max(a.top,r.top);if(w>8&&h>8)o.push((e.textContent.trim()||'Full screen')+' button')}return o})()""")
        if lg:R['notes'].append('Title: the '+' and the '.join(lg)+(' sits' if len(lg)==1 else ' sit')+' across the Mercy title art')
        # ---- Ride in, with a finger
        await tap('#go');chk(await until("mode!=='title'",3000),'Ride in: one tap starts the game')
        await g.wait_for_timeout(1600);await shot('Opening')
        async def skip():await g.touchscreen.tap(W*.6,H*.5)
        chk(await until("mode==='play'",20000,skip),'Opening: a tap skips it and the town shows up')
        await g.wait_for_timeout(2600)
        await fits('Walking',BTN,need=['run','cro','menu']);await shot('Walking')
        # ---- left thumb walks
        p0=await g.evaluate("[pl.x,pl.z,pl.yaw]");x,y=W*.18,H*.7
        await fingers('touchStart',[(1,x,y)])
        for i in range(1,7):await fingers('touchMove',[(1,x,y-i*10)]);await g.wait_for_timeout(40)
        await g.wait_for_timeout(700);st=await g.evaluate("!document.querySelector('#stick').hidden");await shot('Left thumb')
        await g.wait_for_timeout(900);await fingers('touchEnd',[]);await g.wait_for_timeout(200)
        p1=await g.evaluate("[pl.x,pl.z,pl.yaw]");d=((p1[0]-p0[0])**2+(p1[1]-p0[1])**2)**.5
        chk(st,'Left thumb: the stick shows under the thumb');chk(d>.4,'Left thumb: dragging it walks you forward','moved %.2f'%d)
        # ---- right thumb looks
        x,y=W*.72,H*.5;await fingers('touchStart',[(2,x,y)])
        for i in range(1,9):await fingers('touchMove',[(2,x-i*14,y)]);await g.wait_for_timeout(40)
        await fingers('touchEnd',[]);await g.wait_for_timeout(200)
        p2=await g.evaluate("[pl.x,pl.z,pl.yaw]");chk(abs(p2[2]-p1[2])>.2,'Right thumb: dragging it turns your head','turned %.2f'%abs(p2[2]-p1[2]))
        # ---- Run and Crouch
        await tap('#run');await g.wait_for_timeout(150);chk(await g.evaluate("!!RUN.tg||!!RUN.on"),'Run: a tap turns it on')
        await tap('#run');await g.wait_for_timeout(150)
        await tap('#cro');await g.wait_for_timeout(150);chk(await g.evaluate("CR.tg===1"),'Crouch: a tap turns it on')
        await tap('#cro');await g.wait_for_timeout(150);chk(await g.evaluate("!CR.tg"),'Crouch: a second tap turns it off')
        # ---- the menu
        await tap('#menu');chk(await until("mode==='menu'&&!document.querySelector('#pause').hidden",2500),'Menu: a tap opens it')
        await g.wait_for_timeout(500);await fits('Menu',['#pause button'],need=['mback']);await shot('Menu')
        await tap('#mback');chk(await until("mode==='play'",2500),'Menu: the way back to the game works')
        # ---- into the saloon (test shortcut), then talk to Dolores with the Use button
        await g.evaluate("()=>{TST=1;start();S.seen=1;void enter()}")
        chk(await until("mode==='play'&&scn==='sal'",25000,tapdlg),'Saloon: the walk in plays out')
        await g.wait_for_timeout(600);await stand(-4.6,3.0,-4.6,1.6)
        chk(await until("!document.querySelector('#act').hidden&&/Talk/.test(document.querySelector('#act').textContent)",3000),'Use button: it shows when you face someone')
        await fits('Use button',BTN,need=['act'])
        await tap('#act');chk(await until("!!dl",12000),'Use button: a tap starts the talk')
        await until("!!dl&&!!dl.done",6000);await g.wait_for_timeout(300)
        s=await g.evaluate("(()=>{const e=document.querySelector('#dlg'),r=e.getBoundingClientRect(),p=e.querySelector('p');return[r.left,r.top,r.right,r.bottom,innerWidth,innerHeight,p.scrollHeight-p.clientHeight,p.scrollWidth-p.clientWidth]})()")
        chk(s[0]>=-1 and s[1]>=-1 and s[2]<=s[4]+1 and s[3]<=s[5]+1,'Talking: the talk box is whole and on the screen',str([round(v) for v in s[:6]]))
        chk(s[6]<=2 and s[7]<=2,'Talking: none of the words are cut off','%d too tall, %d too wide'%(s[6],s[7]))
        await fits('Talking',BTN);await shot('Talking')
        t0=await g.evaluate("dl?dl.text:''");await tapdlg()
        chk(await until("!dl||dl.text!==%s"%json.dumps(t0),5000),'Talking: a tap moves the talk on')
        chk(await until("mode==='play'&&!dl",60000,tapdlg),'Talking: tapping gets you to the end of it')
        # ---- the card table
        await g.wait_for_timeout(400);await stand(2.6,3.7,2.6,2.3)
        chk(await until("!document.querySelector('#act').hidden&&/deal/.test(document.querySelector('#act').textContent)",3000),'Card table: the Use button offers a seat')
        await tap('#act');chk(await until("!document.querySelector('#tbl').hidden",12000),'Card table: a tap sits you down')
        await until("document.querySelectorAll('#btns button').length>0",12000,tapdlg);await g.wait_for_timeout(1200)
        s=await g.evaluate("(()=>{const r=document.querySelector('#tbl .in').getBoundingClientRect();return[r.left,r.top,r.right,r.bottom,innerWidth,innerHeight]})()")
        chk(s[0]>=-1 and s[1]>=-1 and s[2]<=s[4]+1 and s[3]<=s[5]+1,'Card table: the whole table is on the screen',str([round(v) for v in s]))
        await fits('Card table',['#btns button','#quit','#menu','#fs','#mute']);await shot('Card table')
        chk(await g.evaluate("(()=>{try{return !localStorage.snErr}catch(e){return true}})()"),'The game did not log a breakdown of its own')
    except Exception as e:
        chk(False,'The run finished',type(e).__name__+': '+str(e)[:200])
    chk(not E,'No errors from the page',' ; '.join(E)[:300])
    await b.close();json.dump(R,open('/tmp/phone_%d.json'%n,'w'))
    print(name,'ok' if not R['bad'] else 'BAD: '+' ; '.join(R['bad']),('| to look at: '+' ; '.join(R['notes'])) if R['notes'] else '')
def sheet(out):
    from PIL import Image,ImageDraw,ImageFont
    def font(s):
        try:return ImageFont.load_default(size=s)
        except TypeError:return ImageFont.load_default()
    CW,CH,L,T=430,330,230,54;rows=[json.load(open(f)) for f in sorted(glob.glob('/tmp/phone_*.json'))]
    im=Image.new('RGB',(L+CW*len(STOPS),T+CH*len(rows)),(24,18,18));d=ImageDraw.Draw(im)
    for k,s in enumerate(STOPS):d.text((L+k*CW+12,16),s,fill=(239,230,210),font=font(26))
    for r,R in enumerate(rows):
        n=[i for i,z in enumerate(SIZES) if z[0]==R['name']][0];y=T+r*CH
        d.text((12,y+14),R['name'],fill=(239,230,210),font=font(22));d.text((12,y+46),'%d by %d'%(R['w'],R['h']),fill=(170,160,150),font=font(18))
        d.text((12,y+76),'all good' if not R['bad'] else '%d failed'%len(R['bad']),fill=(140,200,140) if not R['bad'] else (230,120,100),font=font(20))
        for q,t in enumerate((R['bad']+['look: '+x for x in R.get('notes',[])])[:6]):
            for w,ln in enumerate(textwrap.wrap(t,27)[:3]):d.text((12,y+108+q*62+w*19),ln,fill=(230,170,120),font=font(15))
        for k in range(len(STOPS)):
            f='/tmp/phone/%d_%d.png'%(n,k)
            if not os.path.exists(f):d.text((L+k*CW+12,y+CH//2),'(not reached)',fill=(230,120,100),font=font(18));continue
            s=Image.open(f).convert('RGB');s.thumbnail((CW-16,CH-16));im.paste(s,(L+k*CW+(CW-s.width)//2,y+(CH-s.height)//2))
    im.save(out,quality=88);print('sheet',out,im.size)
async def main():
    A,B=int(sys.argv[1]),int(sys.argv[2]);html=sys.argv[3] if len(sys.argv)>3 else '/home/claude/game/index.html'
    os.makedirs('/tmp/phone',exist_ok=True)
    async with async_playwright() as p:
        for n in range(A,B):await one(p,n,html)
if sys.argv[1]=='sheet':sheet(sys.argv[2])
else:asyncio.run(main())
