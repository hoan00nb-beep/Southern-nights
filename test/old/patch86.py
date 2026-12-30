p='/home/claude/game/index.html';s=open(p).read()
a="<p>By Noah. Made with Claude.</p>"
assert s.count(a)==1;s=s.replace(a,"<p>Created by Noah Brooks</p><p>Made with Claude</p>");open(p,'w').write(s)
