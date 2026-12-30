import asyncio,base64,sys,json
from playwright.async_api import async_playwright
JS=open(sys.argv[1]).read();OUT=sys.argv[2];HTML=sys.argv[3] if len(sys.argv)>3 else 'studio.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':900,'height':700})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]));g.on('console',lambda m:print(m.text[:6000]) if 'ERR_' not in m.text and 'GL Driver' not in m.text and 'GPU stall' not in m.text else None)
    await g.goto('file:///home/claude/bp/'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    await g.add_script_tag(content=open('/home/claude/bp/lib.js').read())
    r=await g.evaluate('async()=>{'+JS+'}')
    for k,v in (r or {}).items():
      if isinstance(v,str) and v.startswith('data:'): open(OUT+k,'wb').write(base64.b64decode(v.split(',')[1]))
      else: open(OUT+k,'w').write(v if isinstance(v,str) else json.dumps(v,indent=1))
    await b.close()
asyncio.run(main())
