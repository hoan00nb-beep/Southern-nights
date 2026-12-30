#!/bin/bash
# The whole routine in one command (Noah's rule 9: after every change, run the full tests).
#   cd /home/claude/tests && nohup bash routine.sh > /tmp/routine.log 2>&1 &
# About 30 minutes on two cores. The answer is /tmp/routine/report.txt, and it is printed at the end.
# For each line in lines.txt (live, then held): builds the game from its patch scripts, checks the code parses, and runs
# the full tests on that very file. Then the safety check over the whole repository. Then puts the live game back.
# Nothing here uploads anything. Don't build, test or render while it runs.
TESTS="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"; ROOT="$(dirname "$TESTS")"; R=/tmp/routine; T0=$(date +%s)
if pgrep -f "run_all\.sh|run_held\.sh|skend\.py|replay\.py|clip\.py|bot\.py|phone\.py|seal\.py" > /dev/null || pgrep -f "rt.py" > /dev/null; then echo "A test run is already going. Wait for it to finish."; exit 2; fi
rm -rf $R; mkdir -p $R; ALL=1
while read -r NAME BUILD RUN; do
  case "$NAME" in ''|\#*) continue;; esac
  UP=$(echo "$NAME" | tr a-z A-Z)
  { echo; echo "===== $UP ====="; } >> $R/report.txt
  ( cd /home/claude/test && bash "$BUILD" ) > $R/build_$NAME.log 2>&1 < /dev/null; BX=$?
  PARSE=$(cd /home/claude/test && node parse.js 2>&1 | tail -1)
  if [ $BX -ne 0 ] || grep -q -E "Traceback|AssertionError|No such file" $R/build_$NAME.log || [ "$PARSE" != "scripts ok 1" ]; then
    { echo "FAIL  The build ($BUILD) did not finish cleanly. The tests were not run on it."; tail -3 $R/build_$NAME.log | cut -c1-300; echo "parse: $PARSE"; } >> $R/report.txt; ALL=0; continue
  fi
  cp /home/claude/game/index.html $R/$NAME.html
  BUILD="$BUILD" bash "$TESTS/$RUN" > $R/$NAME.txt 2>&1 < /dev/null
  cat $R/$NAME.txt >> $R/report.txt; cp -r /tmp/suite $R/suite_$NAME; cp /tmp/suite/phone_sheet.jpg $R/phone_$NAME.jpg 2>/dev/null
  if grep -q "^FAIL" $R/$NAME.txt || ! grep -q "^PASS" $R/$NAME.txt; then ALL=0; fi
done < "$TESTS/lines.txt"
[ -f $R/live.html ] && cp $R/live.html /home/claude/game/index.html
{ echo; echo "===== SAFETY CHECK (before anything is uploaded) ====="; } >> $R/report.txt
python3 "$ROOT/tools/scan.py" "$ROOT" > $R/scan.txt 2>&1; SX=$?
cat $R/scan.txt >> $R/report.txt
if [ $SX -ne 0 ]; then echo "STOP: the safety check found a key, a password or a secret. Nothing goes up until Noah has heard." >> $R/report.txt; ALL=0; fi
( cd "$ROOT" && N=$(git status --short | wc -l) && echo && echo "Files changed or new since the last upload: $N" && git status --short | head -40 ) >> $R/report.txt 2>&1
{ echo; echo "===== RESULT ====="
  if [ $ALL -eq 1 ]; then echo "ALL PASS. Both games built and passed every check, and the safety check found no secrets."; else echo "SOMETHING FAILED. Look for FAIL or STOP above."; fi
  echo "The live game is back in place at game/index.html. Pictures of the phone and iPad check: $R/phone_live.jpg and $R/phone_held.jpg"
  echo "Took $(( ($(date +%s)-T0)/60 )) minutes. Finished $(TZ=America/Chicago date '+%d %b %Y, %H:%M Central')."; } >> $R/report.txt
{ echo "MERCY: THE WHOLE ROUTINE"; cat $R/report.txt; } > $R/report.tmp && mv $R/report.tmp $R/report.txt
cat $R/report.txt
[ $ALL -eq 1 ]
