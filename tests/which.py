# Says exactly which game a test run is looking at, so a result can never be pinned on the wrong one.
#   python3 which.py live|held [build script]   -> one line: the line, the version on the title screen, how it was built,
#   its size, its fingerprint (the first 12 letters of its sha256), and which saved file in game/ it is identical to.
import sys,re,hashlib,glob,os
G='/home/claude/game/';d=open(G+'index.html','rb').read();h=hashlib.sha256(d).hexdigest()
v=re.search(rb'id="ver"[^>]*>([^<]*)<',d);v=v.group(1).decode().strip() if v else 'no version on the title screen'
same=[os.path.basename(f) for f in sorted(glob.glob(G+'*.html')) if not f.endswith('/index.html') and os.path.getsize(f)==len(d) and hashlib.sha256(open(f,'rb').read()).hexdigest()==h]
line=sys.argv[1] if len(sys.argv)>1 else '';build=sys.argv[2] if len(sys.argv)>2 and sys.argv[2] else ''
print('Tested: %s. %s%s, %d bytes, fingerprint %s, %s'%({'live':'the LIVE game','held':'the HELD build'}.get(line,'game/index.html'),v,(', built just now by '+build) if build else '',len(d),h[:12],
      ('identical to game/'+' and game/'.join(same)) if same else 'not identical to any saved file in game/ (a new build)'))
