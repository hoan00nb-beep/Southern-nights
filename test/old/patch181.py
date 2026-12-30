# TONIGHT item 17: the "I trust you" lines (all six were my stand-ins). Drier now, and once you've sold somebody or killed Oscar nobody praises you:
# they tell you because people keep going missing and they want it said while they can.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("s:['You\\'re all right, mister. I had you wrong.',","w:'Folks keep going missing, mister. I got to tell somebody.',s:['Heard what you did. Didn\\'t figure you for it.',")
rep("s:['You\\'ve been kind, dear. Kinder than this town deserves.',","w:'There are empty chairs in that saloon, dear. I\\'d rather say this while I can.',s:['I heard what you did, dear. That\\'s more than most here would.',")
rep("s:['I had you wrong. I don\\'t say that often.',","w:'People are going missing. I\\'m saying this once.',s:['Heard what you did. All right.',")
rep("s:['You\\'re not as crooked as you deal, honey.',","w:'The chairs are emptying out, honey. Might as well tell somebody.',s:['Word gets around, honey. You surprised me.',")
rep("s:['You\\'ve got a better face than I gave you credit for.',","w:'I can\\'t read your face anymore. I\\'ll say it anyway.',s:['I read you wrong. That doesn\\'t happen.',")
rep("s:['You\\'ve done some good here. I didn\\'t think you would.',","w:'Rooms keep coming up empty. Somebody ought to know this.',s:['I heard what you did. I didn\\'t expect it.',")
rep("const q=slS();p.known=1;for(const l of d.s)await say(p.name,l);q.sec[k]=1;","const q=slS();p.known=1;/* no thanks from anybody once people have started going missing on your account */const bad=S.ros===2||Object.keys(q.sold).length>0;for(const l of bad?[d.w,...d.s.slice(1)]:d.s)await say(p.name,l);q.sec[k]=1;")
open(p,'w').write(s);print('p181 ok',len(s))
