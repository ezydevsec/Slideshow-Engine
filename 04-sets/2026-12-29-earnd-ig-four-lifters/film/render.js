// node render.js [--stills t1,t2] : canvas film -> raw.mp4 (silent) or s_*.png
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const D=__dirname;const types={'.html':'text/html','.otf':'font/otf','.png':'image/png'};
const srv=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return;}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(b);});});
srv.listen(0,async()=>{const port=srv.address().port;
 const b=await chromium.launch({args:['--disable-lcd-text','--force-color-profile=srgb']});const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 pg.on('pageerror',e=>console.log('[pageerror]',e.message));
 await pg.goto(`http://127.0.0.1:${port}/index.html`);await pg.waitForFunction('window.READY===true');
 if(process.argv[2]==='--stills'){for(const t of process.argv[3].split(',').map(Number)){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:path.join(D,`s_${t.toFixed(2).padStart(5,'0')}.png`)});}}
 else{const FPS=30,end=await pg.evaluate('END_T'),n=Math.round(end*FPS);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-r',''+FPS,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium',path.join(D,'raw.mp4')],{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<n;i++){await pg.evaluate(`seek(${i/FPS})`);const buf=await pg.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300===0)console.log(i,'/',n);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('raw.mp4');}
 await b.close();srv.close();});
