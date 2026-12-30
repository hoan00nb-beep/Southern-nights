p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("GOOD='Doc Kell',BAD='Cutter'","GOOD='Doctor Abrams',BAD='Mr. Sly'")
r("x.fillText('Ambrose Kell',64,30,104)","x.fillText('Dr. Abrams',64,30,104)")
r("x.fillText('AMBROSE',64,38,112);x.fillText('KELL, M.D.',64,58,112)","x.fillText('DOCTOR',64,38,112);x.fillText('ABRAMS',64,58,112)")
r("Ambrose Kell. I\\'m the doctor here. Let me get a look at you.","I\\'m Doctor Abrams. Let me get a look at you.")
r("There\\'s no Doc Kell. There\\'s just me, being nice.","There\\'s no Doctor Abrams. There\\'s just me, being nice.")
r("Ambrose Kell, M.D. Dead for years.","Doctor Abrams. Dead for years.")
r("Ambrose Kell, Doctor of Medicine. Philadelphia, 1841.","Dr. Abrams, Doctor of Medicine. Philadelphia, 1841.")
r("Ambrose Kell, M.D. Somebody didn\\'t want that read.","Doctor Abrams. Somebody didn\\'t want that read.")
r("say(p.name,BAD==='Cutter'?'Folks call me Cutter. Try","say(p.name,BAD==='Cutter'?'Folks call me Cutter. Try",0) if False else None
open(p,'w').write(s);import re
print(re.findall(r".{30}(?:Cutter|Ambrose|Doc Kell|KELL).{20}",s))
