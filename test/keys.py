import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{const O=[];const w=ms=>new Promise(r=>setTimeout(r,ms));
const gp={connected:true,mapping:'standard',axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};navigator.getGamepads=()=>[gp];
const press=async i=>{gp.buttons[i]={pressed:true,value:1};await w(90);gp.buttons[i]={pressed:false,value:0};await w(90)};
await press(5);O.push('pad on '+PAD.on+' '+$('#how').textContent);
start();await w(200);gp.buttons[7]={pressed:true,value:1};gp.axes[1]=-1;await w(300);O.push('RT runs '+!!PAD.run+' my '+PAD.my);gp.buttons[7]={pressed:false,value:0};gp.axes[1]=0;await w(60);
gp.buttons[2]={pressed:true,value:1};await w(90);O.push('X runs '+!!PAD.run);gp.buttons[2]={pressed:false,value:0};await w(60);
await press(3);O.push('Y journal '+!$('#jour').hidden);await press(3);O.push('Y shuts '+$('#jour').hidden+' '+mode);
await press(9);O.push('menu '+mode+' '+!$('#pause').hidden);$('#mkeys').click();await w(80);O.push('keys '+!$('#keys').hidden+' '+$('#klist').textContent);
document.querySelector('[data-p=run]').click();await w(120);await press(6);O.push($('#kmsg').textContent+' '+PM.run);
document.querySelector('[data-p=use]').click();await w(120);await press(1);O.push($('#kmsg').textContent+' '+JSON.stringify(PM));
await press(1);O.push('B back '+$('#keys').hidden+' '+!$('#pause').hidden);await press(9);O.push('start shuts '+mode);return O.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':900,'height':760})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);print(await g.evaluate(JS))
    await g.evaluate("start()");await g.wait_for_timeout(300);await g.keyboard.press('Escape');await g.wait_for_timeout(200);await g.click('#mkeys');await g.wait_for_timeout(200);await g.click('[data-k=run]');await g.wait_for_timeout(100);await g.screenshot(path='k0.png');await g.keyboard.press('ShiftLeft');await g.wait_for_timeout(100)
    await g.click('[data-k=use]');await g.keyboard.press('KeyR');await g.wait_for_timeout(100);await g.screenshot(path='k1.png');print(await g.evaluate("JSON.stringify(KM)+$('#how').textContent"))
    await g.keyboard.press('Escape');await g.wait_for_timeout(100);await g.keyboard.press('Escape');await g.wait_for_timeout(100);await g.keyboard.down('ShiftLeft');print(await g.evaluate("[mode,K.Space,howT(),localStorage.snKeys]+''"));await b.close()
asyncio.run(main())
from PIL import Image
a=Image.open('k0.png');b=Image.open('k1.png');c=Image.new('RGB',(1810,760));c.paste(a,(0,0));c.paste(b,(910,0));c.save('KK.png')
