const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const [,,src,out,w,h]=process.argv;const b=await chromium.launch({args:['--disable-gpu','--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:+w||1600,height:+h||560}});
await p.goto('file://'+require('path').resolve(src));await p.waitForTimeout(300);await p.screenshot({path:out});await b.close()})()
