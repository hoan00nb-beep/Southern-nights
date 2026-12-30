cd /home/claude/test; bash ${B:-buildL15.sh} > /tmp/b.log 2>&1; tail -1 /tmp/b.log | cut -c1-300; node parse.js; cd /home/claude/bp; python3 mkst.py
