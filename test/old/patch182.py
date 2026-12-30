# TONIGHT item 26: the game is called MERCY now (Noah 22:38 "Yeah, rename the game tonight."). Title art in the same style, same font (Rye), made by up/logo/logo.py
import base64,re
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/up/logo/mercy/'+f,'rb').read()).decode()
j=s.index('alt="Southern Nights"');i=s.rindex('<h1><picture>',0,j);k=s.index('</picture></h1>',j)
s=s[:i]+'<h1><picture><source media="(min-aspect-ratio:1/1)" srcset="'+B('m1.webp')+'"><img src="'+B('m2.webp')+'" alt="Mercy" draggable="false">'+s[k:]
rep("<title>Southern Nights</title>","<title>Mercy</title>")
rep("<h1>Credits</h1><h2>Southern Nights</h2>","<h1>Credits</h1><h2>Mercy</h2>")
assert 'Southern Nights' not in s,[m.start() for m in re.finditer('Southern Nights',s)]
open(p,'w').write(s);print('p182 ok',len(s))
