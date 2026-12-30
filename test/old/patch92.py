import re,json
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
T=json.load(open('/home/claude/up/tex/tex3.json'));i=s.index('const PIX={');j=s.index('\n',i);b=s[i:j]
for k in list(T):
    b,n=re.subn(r'(["\']?)\b%s\1:(["\'])data:image/jpeg;base64,[^"\']*\2'%k,lambda m:'"%s":"%s"'%(k,T[k]),b);print(k,n,end=' ')
    if not n:b=b.replace('const PIX={','const PIX={"%s":"%s",'%(k,T[k]),1)
s=s[:i]+b+s[j:]
r("'stone','canv',","'stone','canv','bark','rock',")
r("tree(w,","tree(G('bark'),",7)
i=s.index("const br=(m,l,r,d)=>at(m,()=>{w.lathe(");s=s[:i]+s[i:].replace("at(m,()=>{w.lathe(","at(m,()=>{G('bark').lathe(",1)
r("md(G,'well',6.8,0,7.5,.4,{s:[1.06,1,1.06],","md(G,'well',6.8,0,7.5,.4,{t:{stone:'rock'},s:[1.06,1,1.06],")
r("Western props by Lucian Pavel, and textures by Screaming Brain Studios, from OpenGameArt.org (CC0)","Western props by Lucian Pavel, and textures by Screaming Brain Studios, from OpenGameArt.org (CC0). More textures from Poly Haven and ambientCG (CC0)")
open(p,'w').write(s)
