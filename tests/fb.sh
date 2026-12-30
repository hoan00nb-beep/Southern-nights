# f.sh out name hook ev opt [t0] [nf]
timeout 285 python3 /home/claude/tests/film3b.py "$2" "$3" "$4" "$5" "/tmp/f_$1.jpg" ${6:-0} ${7:-25} > /tmp/f_$1.log 2>&1
