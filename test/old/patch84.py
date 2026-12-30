p='/home/claude/game/index.html';s=open(p).read()
a="Folks down here call it a rougarou."
assert s.count(a)==1;s=s.replace(a,"Down here they call it a rougarou.");open(p,'w').write(s)
