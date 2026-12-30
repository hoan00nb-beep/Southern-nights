# held 1.21 (Noah, 29 Dec 21:30, voice): "And maybe you can move the entrance to where Bo's grave is. Or make it wider."
# Beau's grave is at z 18.35 and the town's back fence runs along z 17, so a gate down there would open onto ground outside the town.
# -> wider instead: the gateway ran z 13.9..15.7, now 13.9..16.6 (as far as the corner of the town fence), with a second leaf.
import re
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("fence(13.5,15.7,13.5,19.4);","fence(13.5,16.6,13.5,19.4);")
rep("for(const z of[13.9,15.7])w.box(13.5,0,z,.2,2.5,.2,[.28,.19,.16]);w.box(13.5,2.45,14.8,.14,.12,2.1,[.28,.19,.16]);",
    "for(const z of[13.9,16.6])w.box(13.5,0,z,.2,2.5,.2,[.28,.19,.16]);w.box(13.5,2.45,15.25,.14,.12,3,[.28,.19,.16]);")
a=s.index("if(cam.z>3){const M=mul(T(13.5,0,13.98),RY((yardOpen()?1.35:0)");b=s.index("if((!S.hotel||S.fin)&&S.winL>.5)",a)
old=s[a:b];assert old.count("draw(")==2 and old.endswith("}"),old
s=s[:a]+"if(cam.z>3)for(const e of[1,-1]){/* two leaves now. They meet in the middle */const M=mul(T(13.5,0,e>0?13.98:16.52),RY(e*((yardOpen()?1.35:0)+(calm?0:.035*sin(tm*.9+e)+.014*sin(tm*2.3)))));for(let i=0;i<6;i++)draw(MS.cube,'white',mul(M,T(0,.08,e*(.1+i*.215)),Sc(.028,1.75+(i%2)*.1,.028)),[.09,.075,.075]);for(const y of[.3,1.45])draw(MS.cube,'white',mul(M,T(0,y,e*.64),Sc(.032,.045,1.2)),[.09,.075,.075])}"+s[b:]
rep("yd&&pl.x>13.2?(pl.x<14?15.5:19):16.5)","yd&&pl.x>13.2?(pl.x<14?16.25:19):16.5)")
open(p,'w').write(s);print('p175 ok',len(s))
