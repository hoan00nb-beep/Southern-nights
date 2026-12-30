# v1.21 (Noah, 29 Dec 20:33 voice): "can you put the name of the version like at the bottom right corner on the title screen?"
# BUMP THE NUMBER IN #ver WITH EVERY NEW VERSION.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep('<button id="wipe" hidden>New player, clear endings</button><p id="how"></p></div>','<button id="wipe" hidden>New player, clear endings</button><p id="how"></p><span id="ver" style="position:fixed;right:12px;bottom:6px;font-size:13px;line-height:1.2;color:#efe6d2;opacity:.75;pointer-events:none;text-shadow:0 1px 2px #000;z-index:4">Version 1.21</span></div>')
open(p,'w').write(s);print('p172 ok',len(s))
