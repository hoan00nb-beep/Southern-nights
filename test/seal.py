# The sealed check (Noah's rule 6: the game stays sealed).
#   python3 seal.py [game.html]   -> prints what it found, writes /tmp/seal.json, exit 1 if the game is not sealed
# Three parts:
#  1. Reads the game file for anything that could reach out or run outside text as code.
#  2. Plays the game in a browser where every single request is caught before it leaves. The game's own file and its
#     audio folder are let through; anything else is stopped, written down, and fails the check.
#  3. Proves the alarm works: plants four outside calls in a throwaway copy and checks that parts 1 and 2 catch them.
#     The planted calls are stopped inside the browser too. Nothing goes out.
import asyncio,sys,json,os,re,shutil
from playwright.async_api import async_playwright
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
READ=[  # [what it is in plain words, pattern]
 ['a web address written into the game',r'\b(?:https?|wss?|ftp)://[^\s"\'<>)]{0,60}'],
 ['a file pulled in from another site',r'(?:src|href|action|srcset|poster)\s*=\s*["\']?\s*//[^\s"\'<>]{0,60}'],
 ['an outside script file',r'<script[^>]*\ssrc\s*='],
 ['an outside stylesheet or font',r'<link\b[^>]{0,80}'],['an outside stylesheet or font (@import)',r'@import[^;]{0,60}'],
 ['a page inside the page',r'<(?:iframe|object|embed|base|frame)\b[^>]{0,60}'],['a form that sends somewhere',r'<form\b[^>]{0,60}'],
 ['a page redirect',r'http-equiv[^>]{0,60}'],
 ['a picture or sound loaded from a file that is not built in',r'<(?:img|source|audio|video|track|input)\b[^>]*\s(?:src|srcset)\s*=\s*(?:["\']\s*(?!data:)|(?!["\'\s]|data:))[^\s"\'<>]{0,60}'],
 ['code that calls a server (XMLHttpRequest)',r'\bXMLHttpRequest\b'],['code that opens a live line (WebSocket)',r'\bWebSocket\b'],
 ['code that opens a live line (EventSource)',r'\bEventSource\b'],['code that reports back (sendBeacon)',r'\bsendBeacon\b'],
 ['code that opens a direct line (WebRTC)',r'\bRTC(?:PeerConnection|DataChannel)\b'],
 ['a background worker',r'\bserviceWorker\b|\bnew\s+(?:Shared)?Worker\b|\bimportScripts\b'],
 ['outside text run as code (eval)',r'\beval\s*\('],['outside text run as code (new Function)',r'\bnew\s+Function\b|\bFunction\s*\(\s*["\'`]'],
 ['outside text run as code (a timer given text)',r'set(?:Timeout|Interval)\s*\(\s*["\'`]'],
 ['code loaded while playing (import)',r'\bimport\s*\(|createElement\(\s*["\']script'],['the page written over (document.write)',r'\bdocument\.write'],
 ['a new window opened',r'\bwindow\.open\s*\('],['the page sent somewhere else',r'\blocation\s*(?:\.href\s*=[^=]|\.assign\s*\(|\.replace\s*\()'],
 ['a cookie',r'\.cookie\b'],['a database kept outside the save',r'\bindexedDB\b'],
 ['asking for the player\'s location, camera or microphone',r'\b(?:geolocation|getUserMedia|mediaDevices)\b'],
 ['a fetch that is not the game\'s own audio',r'\bfetch\s*\(\s*(?![\'"]audio/)[^)]{0,60}'],
]
PLANT="<script>try{fetch('https://planted.invalid/a')}catch(e){};try{new Image().src='https://planted.invalid/b.gif'}catch(e){};try{navigator.sendBeacon('https://planted.invalid/c','x')}catch(e){};try{new WebSocket('wss://planted.invalid/d')}catch(e){}</script>"
def read(html):
    s=open(html).read();out=[]
    for what,p in READ:
        m=list(re.finditer(p,s))
        if m:out.append('%s, %d time%s, such as: %s'%(what,len(m),'' if len(m)==1 else 's',re.sub(r'\s+',' ',m[0].group(0))[:70]))
    return out
# a walk through the game: the title's own pages, Ride in, every place in town, the menu and the journal
TOUR=r"""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));const o=[];for(const sc of['lob','hall','room','my','dep','bsh','doc','und','mor','sal','cel','out','cab','town']){run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,el:1,cat:1,clue:{},q:{}};resume();void go(sc,0,sc==='town'?5:1.5,PI);await w(1500);if(scn===sc)o.push(sc)}
if(mode==='play'){openMenu();await w(300);shutMenu();await w(100);openJour();await w(300);shutMenu()}return o}"""
async def play(p,html,full):
    """plays the game with every request caught. Returns [what it asked for outside, how many of its own files it asked for, problems]"""
    home='file://'+os.path.dirname(html)+'/';out=[];own=[];bad=[]
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    c=await b.new_context(viewport={'width':600,'height':400})
    async def gate(route):
        u=route.request.url
        if u.startswith(home):own.append(u[len(home):]);await route.continue_()
        else:out.append(route.request.resource_type+' '+u[:120]);await route.abort()
    async def line(ws):out.append('websocket '+ws.url[:120]);await ws.close()
    await c.route('**/*',gate);await c.route_web_socket(re.compile('.*'),line)
    g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
    c.on('page',lambda q:bad.append('a second window or tab opened'))
    g.on('download',lambda d:bad.append('a download started'))
    try:
        await g.goto('file://'+html,wait_until='domcontentloaded');await g.wait_for_timeout(1500 if full else 2500)
        if full:
            for a,z in [('#cred','#crb'),('#tach','#aback'),('#cards','#dback')]:
                await g.click(a);await g.wait_for_timeout(400);await g.click(z);await g.wait_for_timeout(300)
            await g.click('#go');await g.wait_for_timeout(1500)
            for i in range(12):   # the opening: hold Space, the game's own way to skip a scene
                if await g.evaluate("mode==='play'"):break
                await g.keyboard.down('Space');await g.wait_for_timeout(1500);await g.keyboard.up('Space');await g.wait_for_timeout(300)
            else:bad.append('Ride in never reached the town')
            await g.wait_for_timeout(3000)
            seen=await g.evaluate(TOUR)
            if len(seen)!=14:bad.append('the walk through town only reached %d of 14 places'%len(seen))
            await g.wait_for_timeout(1000)
        if g.url!='file://'+html:bad.append('the page left the game for '+g.url[:80])
        ck=await c.cookies()
        if ck:bad.append('%d cookie(s) were set'%len(ck))
    except Exception as e:bad.append('the walk-through broke: '+type(e).__name__+' '+str(e)[:160])
    if E:bad.append('errors from the page: '+' ; '.join(E)[:200])
    await b.close();return out,own,bad
async def main():
    html=sys.argv[1] if len(sys.argv)>1 else '/home/claude/game/index.html'
    R={'file':html,'read':read(html)}
    d='/tmp/seal_plant';shutil.rmtree(d,ignore_errors=True);os.makedirs(d);s=open(html).read();assert s.count('</body>')==1
    open(d+'/index.html','w').write(s.replace('</body>',PLANT+'</body>'))
    async with async_playwright() as p:
        R['out'],own,R['bad']=await play(p,html,True);R['own']=sorted(set(own))
        pout,_,_=await play(p,d+'/index.html',False)
    pread=read(d+'/index.html');shutil.rmtree(d,ignore_errors=True)
    R['alarm_read']=len(pread);R['alarm_play']=sorted(set(x.split('/')[-1] for x in pout if 'planted.invalid' in x))
    R['alarm']=R['alarm_play']==['a','b.gif','c','d'] and len(pread)>=4
    R['ok']=not R['read'] and not R['out'] and not R['bad'] and R['alarm']
    json.dump(R,open('/tmp/seal.json','w'))
    print('reading the file:','clean' if not R['read'] else ' | '.join(R['read']))
    print('playing it: asked for %d of its own files (%s), and %d things outside%s'%(len(R['own']),', '.join(R['own'])[:200],len(R['out']),(': '+' | '.join(R['out'][:8])) if R['out'] else ''))
    if R['bad']:print('problems:',' | '.join(R['bad']))
    print('the alarm: caught %d of 4 planted calls while playing, and %d kinds while reading -> %s'%(len(R['alarm_play']),len(pread),'works' if R['alarm'] else 'DOES NOT WORK'))
    print('SEALED' if R['ok'] else 'NOT SEALED');sys.exit(0 if R['ok'] else 1)
asyncio.run(main())
