cd /home/claude/game && cp v46.html index.html && python3 ../test/patch58.py && python3 ../test/patch59.py && grep -oE "(async )?function [A-Za-z0-9_]+" index.html | sort | uniq -d
node -e "
const h=require('fs').readFileSync('index.html','utf8');for(const x of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)){try{new Function('return async()=>{'+x[1]+'}')}catch(e){console.log('ERR',e.message)}}"
for w in SONG HEZ LOGS hezSet bootM bootT bootO whoAre nameBack hezDraw; do grep -oE "(const|let|function|,)\s*$w\b *[=(]" index.html | sort | uniq -c | awk -v w=$w '$1>1{print w,$0}'; done
