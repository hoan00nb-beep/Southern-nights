p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
r("let capT=0;function cap(","const cq=t=>typeof t==='string'?t.replace(/(^|[\\s(])\"/g,'$1\\u201c').replace(/\"/g,'\\u201d'):t;\nlet capT=0;function cap(")
r("c.textContent=t;c.className=big?'big':'';","c.textContent=cq(t);c.className=big?'big':'';")
r("textContent=dl.text.slice(0,n)","textContent=cq(dl.text).slice(0,n)")
r("$('#dlg p').textContent=dl.text;if(dl.opts)","$('#dlg p').textContent=cq(dl.text);if(dl.opts)")
r("b.textContent=o;b.onclick=e=>{e.stopPropagation();dlgEnd(i","b.textContent=cq(o);b.onclick=e=>{e.stopPropagation();dlgEnd(i")
i=s.index('<h2>Music</h2>');j=s.index('<button id="crb"',i);b=s[i:j]
import re
b=re.sub(r'"([^"]+)"','\u201c\\1\u201d',b);s=s[:i]+b+s[j:]
open(p,'w').write(s)
