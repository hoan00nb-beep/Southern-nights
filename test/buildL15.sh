# The live game, 1.25: the saved 1.24 file, then the cabin (169b), the barber's back room (177) and the version label (209).
# It comes out identical to game/v125.html. The next build script starts from that file.
cd /home/claude/game && cp v124.html index.html && python3 /home/claude/test/patch169b.py
python3 /home/claude/test/patch177.py
python3 /home/claude/test/patch209.py
