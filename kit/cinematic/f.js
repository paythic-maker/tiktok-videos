const {chromium}=require('/opt/npm-tools/node_modules/playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file:///home/claude/b/p.html');await p.evaluate(async()=>{window.PI=await Promise.all(['phone.jpg','desk.jpg','desk_red.jpg','blur.jpg'].map(async n=>{const i=new Image();i.src=n;await i.decode();return i}));render(1);render(5);await document.fonts.ready;for(const f of document.fonts)await f.load()});
const a=process.argv.slice(2);
for(const t of [1,5,9]){await p.evaluate(t=>render(t),t);await p.screenshot({type:'jpeg'})}
if(a[0]=='s'){for(const t of a.slice(1)){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`k${t.padStart(5,'0')}.jpg`,type:'jpeg',quality:92})}}
else{const [_,A,Z,o]=a;const ff=spawn('ffmpeg',`-y -loglevel error -f image2pipe -c:v mjpeg -framerate 30 -i - -vf noise=alls=5:allf=t,format=yuv420p -c:v libx264 -crf 22 -preset veryfast tmp-${o}`.split(' '),{stdio:['pipe','inherit','inherit']});
for(let i=+A;i<+Z;i++){await p.evaluate(t=>render(t),i/30);const b=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)process.exit(1);fs.renameSync('tmp-'+o,o)}
await br.close()})()
