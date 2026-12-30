#!/bin/bash
# r.sh script out [html]
timeout ${T:-110} python3 run.py "$1" "$2" ${3:-studio.html} > /tmp/run.log 2>&1; head -c ${C:-1800} /tmp/run.log
