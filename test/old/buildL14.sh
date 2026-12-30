# The live game. Builds start from the saved 1.24 file now (they used to replay 27 patches on top of 1.17).
# New work: a new patchNNN.py, a line for it added to the end of a new buildL15.sh, and that name put in tests/lines.txt.
cd /home/claude/game && cp v124.html index.html && echo "live from v124.html ok $(wc -c < index.html)"
