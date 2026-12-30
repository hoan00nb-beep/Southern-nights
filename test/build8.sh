cd /home/claude/game && cp v56.html index.html && python3 ../test/patch69.py && grep -oE "(async )?function [A-Za-z0-9_]+" index.html | sort | uniq -d; node -e "
const h=require('fs').readFileSync('index.html','utf8');for(const x of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)){try{new Function('return async()=>{'+x[1]+'}')}catch(e){console.log('ERR',e.message)}}"
