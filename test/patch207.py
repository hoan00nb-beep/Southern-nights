# HELD (Noah, 30 Dec 06:10 voice): "Oh yeah, the point was I don't think you should be able to get the potion without doing the cellar."
# The bottle comes off Mr. Sly two ways: the game at his table, and his shelf once he's dead. The shelf already needs the whole
# doctor story (S.ev>=7, which needs the errand delivered). The table didn't. Now he won't play until the doctor's errand under
# the undertaker's is done (S.el>=2: you've been down there and have the elixir). The gate sits in slyStake, in front of the game
# itself, so it holds for whatever game ends up at his table (dice now; the gator room or his own game later).
# His two lines are STAND-INS (blue in the list).
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("let LAMPW=1,SLYB=1,CABN=1,SIRQ=1,DOC1=1,TINZ=1;","let LAMPW=1,SLYB=1,CABN=1,SIRQ=1,DOC1=1,TINZ=1,DICEL=1;")
rep("async function slyStake(p,q){if(await q('What\\'ve you got that I\\'d want?',['This badge','Nothing'])!==0)",
    "async function slyStake(p,q){if(DICEL&&!(S.el>=2)){await q('Not tonight.');await q('You\\'ve still got an errand to run for the doctor. I don\\'t play a man with his mind somewhere else.');return 0}\n"
    "if(await q('What\\'ve you got that I\\'d want?',['This badge','Nothing'])!==0)")
# the skip menu: every place that starts with the bottle game ahead of you or behind you now has the errand done
for a in ["['Mr. Sly and the badge','Ask him what a visage is, then play him for the bottle.',{...DONE,doc:1,cutr:1,cel:1,door:4,",
          "['The bottle','Nobody wants it, and so does the bandaged man.',{...DONE,doc:1,cutr:1,cel:1,door:4,",
          "['Ask Mr. Sly about him','The man in the cabin got away.',{...DONE,doc:1,cutr:1,cel:1,door:4,",
          "['Nobody\\'s bottle','He asked you for help, and you found something.',{...DONE,doc:1,cutr:1,cel:1,door:4,",
          "['You gave it to him','The bandaged man left you in the woods.',{...DONE,doc:1,cutr:1,cel:1,door:4,"]:
    rep(a,a+"el:3,cat:1,")
open(p,'w').write(s);print('p207 ok',len(s))
