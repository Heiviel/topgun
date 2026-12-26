// npm run probar  ->  abre los juegos desde el disco, sin conexión, los conduce solos y deja capturas en trabajo/capturas.
import {mkdirSync} from 'node:fs';import {fileURLToPath,pathToFileURL} from 'node:url';import {chromium} from 'playwright-core';
const R=p=>fileURLToPath(new URL('../../'+p,import.meta.url)),U=(p,h='')=>pathToFileURL(R(p)).href+h,C=n=>R('trabajo/capturas/'+n);mkdirSync(R('trabajo/capturas'),{recursive:true});
const sinGPU=process.platform==='linux'?['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:[];
const nav=await chromium.launch({channel:process.env.NAVEGADOR||'chrome',args:sinGPU});let mal=0;const di=(ok,t)=>{if(!ok)mal++;console.log(ok?'BIEN':'MAL ',t)};
async function abre(o,antes){const p=await(await nav.newContext({offline:true,viewport:{width:1280,height:720},...o})).newPage();p.on('pageerror',e=>di(false,'error en la página: '+e.message));if(antes)await p.addInitScript(antes);return p}
const S={timeout:120000};
// ---- Ruta Ámbar
{const p=await abre();await p.goto(U('coches/index.html'));await p.waitForFunction(()=>document.getElementById('carga').hidden||/No se/.test(document.getElementById('msg').textContent),null,{timeout:180000});di(await p.evaluate(()=>document.getElementById('carga').hidden),'Ruta Ámbar carga desde el disco');
 await p.evaluate(()=>{window.__para=true});await p.click('#go');const coches=await p.evaluate(()=>[...document.querySelectorAll('#ini [data-coche]')].map(b=>b.dataset.coche));
 for(const c of coches){const r=await p.evaluate(c=>{const t=__t;t.usa(c);t.S.mejor=0;t.vta.on=false;t.salida();const v=t.anillo;let mi=1,fu=0,x=0;
   for(let i=0;i<60*300&&!t.S.mejor;i++){const e=t.B,q=e.q,yaw=Math.atan2(2*(q.x*q.z+q.w*q.y),1-2*(q.x*q.x+q.y*q.y)),via=t.enVia(e.p.x,e.p.z),k=via.v===v?via.i:0,sp=e.v.length();if(via.v!==v||via.m>0)fu++;const g=v.p[(k+Math.round(2+sp*.24))%v.n],a=Math.atan2(g.x-e.p.x,g.z-e.p.z),d=Math.atan2(Math.sin(a-yaw),Math.cos(a-yaw)),c1=v.t[k],c2=v.t[(k+Math.round(3+sp*.45))%v.n],cu=Math.abs(c1.x*c2.z-c1.z*c2.x),ob=Math.min(130/3.6,cu>.05?8/Math.sqrt(cu)+4:99);t.tec.a=d>.03;t.tec.d=d<-.03;t.tec.w=sp<ob;t.tec.s=sp>ob+2;t.avanza(1/60);x=Math.max(x,sp*3.6);mi=Math.min(mi,1-2*(q.x*q.x+q.z*q.z))}
   for(const k in t.tec)t.tec[k]=0;return{v:t.S.mejor,mi,fu:fu/60,x}},c);di(r.v>0&&r.mi>.5&&r.fu<5,`${c}: vuelta en ${r.v.toFixed(0)} s, máxima ${r.x.toFixed(0)} km/h, fuera ${r.fu.toFixed(1)} s`);
  for(const e of[0,1]){await p.evaluate(e=>{const t=__t;t.estilo(e);const i=Math.round(t.anillo.n*.24)-22,q=t.anillo.p[i],d=t.anillo.t[i];t.coloca(q.x,q.z,Math.atan2(d.x,d.z));for(let k=0;k<30;k++)t.avanza(1/60);t.ang(-2.5,-.12);t.carga(t.B.p,400);t.fondo(t.B.p,true);t.camAqui();for(let i=0;i<5;i++)t.camara(1);t.pinta(1/60)},e);await p.screenshot({path:C(`${c}-${e?'realista':'pixel'}.png`),...S})}}
 await p.context().close()}
// ---- Vuelo Ámbar
{const p=await abre({},()=>{window.__hold=true});await p.goto(U('aviones/index.html'));await p.waitForFunction(()=>window.game,null,{timeout:180000});di(true,'Vuelo Ámbar carga desde el disco');
 for(const e of[0,1]){const ok=await p.evaluate(e=>{const g=game;g.estilo(e);g.start('free');for(let i=0;i<200;i++)g.step(1/60);g.stream(g.pos,400);g.render();return g.s.state==='play'},e);di(ok,'Vuelo libre en '+(e?'realista':'pixel art'));await p.screenshot({path:C(`avion-${e?'realista':'pixel'}.png`),...S})}
 // todos los aviones del hangar, y una captura de cada nave con textura
 for(const e of[0,1]){const L=await p.evaluate(async e=>{const g=game,o=[];g.estilo(e);g.choose(0);do{o.push(g.s.plane);g.start('free');for(let i=0;i<20;i++)g.step(1/60);g.render();g.choose(g.S.plane+1)}while(g.S.plane);g.choose(-1);await new Promise(s=>setTimeout(s,1500));g.start('free');for(let i=0;i<60;i++)g.step(1/60);g.setStick(.6,-.5);for(let i=0;i<25;i++)g.step(1/60);g.setStick(0,0);g.stream(g.pos,400);g.render();return o},e);di(L.includes('Vencejo VX'),L.length+' aviones en '+(e?'realista':'pixel art'));await p.screenshot({path:C(`nave-${e?'realista':'pixel'}.png`),...S})}
 await p.context().close()}
// ---- Menú
{const p=await abre({viewport:{width:390,height:844}});await p.goto(U('index.html'));const l=await p.evaluate(()=>[document.querySelectorAll('a[href$="index.html"]').length,document.documentElement.scrollWidth<=innerWidth]);di(l[0]>=2&&l[1],'Menú con '+l[0]+' juegos, cabe en el móvil');for(const c of['tejon','lince']){await p.goto(U(c+'/index.html')).catch(()=>{});await p.waitForURL('**/coches/index.html#'+c,{timeout:30000}).catch(()=>{});di(p.url().endsWith('coches/index.html#'+c),'Enlace antiguo '+c)}}
await nav.close();console.log(mal?`${mal} fallos`:'Todo bien','· capturas en trabajo/capturas');process.exit(mal?1:0);
