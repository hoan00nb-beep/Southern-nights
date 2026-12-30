#!/bin/bash
# Link this clone into /home/claude, where every script expects to find things. Safe to run twice.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/up/logo
for d in game test tests bp bm bm_out blend blendfile refs; do
  if [ -e "/home/claude/$d" ] && [ ! -L "/home/claude/$d" ]; then echo "/home/claude/$d already exists: left alone"; else ln -sfn "$HERE/$d" "/home/claude/$d"; fi
done
[ -e /home/claude/up/logo/mercy ] || ln -sfn "$HERE/up/logo/mercy" /home/claude/up/logo/mercy
[ -e "$HERE/game/index.html" ] || cp "$HERE/game/v125.html" "$HERE/game/index.html"
echo "ready: live game at /home/claude/game/index.html (1.25)"
