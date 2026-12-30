cd /home/claude/game && cp v51.html index.html && python3 ../test/patch64.py && node -e "
const h=require('fs').readFileSync('index.html','utf8');for(const x of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)){try{new Function('return async()=>{'+x[1]+'}')}catch(e){console.log('ERR',e.message)}}"
