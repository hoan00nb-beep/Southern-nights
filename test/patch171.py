# v1.21 (Noah, 29 Dec 20:32 voice): "is the menu scroll taken from a different time? Because I just saw him on the menu and his hands are up."
# The title's shot of the deputy still used the old hands-up pose; the hands-on-knees fix only ran in play. Same resting hands on the title now.
p='/home/claude/game/index.html';s=open(p).read()
a="pose:'sit',stare:0,look:null,hold:null,aR:DHR,aL:DHL,lean:.05,hp:.1,hr:0,hy:0,smile:0})},a:[-2.1,1.5,2.0,.2,1.05,-1,50]"
b="pose:'sit',stare:0,look:null,hold:null,aR:null,aL:null,lean:.05,hp:.1,hr:0,hy:0,smile:0})},t(){const p=MP[3],R=(s,x,y,z,sp,cu)=>{const a=rch(p,xf(bodyM(p).t,[x,y,z]),s,sp);return[a[0],a[1],a[2],a[3],0,0,cu,0]};p.aR=R(-1,-.11,.07,.34,.12,.3);p.aL=R(1,.11,.07,.34,.12,.3)},a:[-2.1,1.5,2.0,.2,1.05,-1,50]"
assert s.count(a)==1;s=s.replace(a,b);open(p,'w').write(s);print('p171 ok',len(s))
