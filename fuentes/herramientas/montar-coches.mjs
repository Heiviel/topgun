// npm run coches  ->  une fuentes/coches/* en un solo coches/index.html que funciona sin conexión.
import {readFileSync as lee,writeFileSync as escribe} from 'node:fs';import {fileURLToPath} from 'node:url';import {build} from 'esbuild';
const R=p=>fileURLToPath(new URL('../../'+p,import.meta.url)),t=p=>lee(R(p),'utf8').replace(/\r\n/g,'\n'),b64=p=>lee(R(p)).toString('base64');
const juego=t('fuentes/coches/juego.js'),i=juego.indexOf('const COCHES={'),coches=[...juego.slice(i,juego.indexOf('let CO=',i)).matchAll(/^ (\w+):\{titulo:/gm)].map(m=>m[1]); // un GLB por cada entrada de COCHES
const cir=t('fuentes/coches/circuito.js').split('//---- ESCENARIO');
// carrera.js y circuito.js no son módulos: van en /*CARRERA*/, /*CIRCUITO*/ y /*ESCENARIO*/.
// carrera.js no es un módulo: se pega dentro de juego.js, en /*CARRERA*/, porque usa todo su estado
const {outputFiles:[o]}=await build({entryPoints:[R('fuentes/coches/juego.js')],bundle:true,format:'esm',minify:true,legalComments:'inline',charset:'utf8',write:false,plugins:[{name:'carrera',setup(b){b.onLoad({filter:/juego\.js$/},()=>({contents:juego.replace('/*AYUDA*/',()=>t('fuentes/coches/ayuda.js')).replace('/*PILOTO*/',()=>t('fuentes/coches/piloto.js')).replace('/*CARRERA*/',()=>t('fuentes/coches/carrera.js')).replace('/*CIRCUITO*/',()=>cir[0]).replace('/*ESCENARIO*/',()=>cir[1]),loader:'js'}))}}]});
const pon=(s,a,b)=>{if(!s.includes(a))throw Error('Falta '+a+' en pagina.html');return s.split(a).join(b)};
let h=t('fuentes/coches/pagina.html');
// pantalla.js es común a los dos juegos: aquí se pega en los coches y se renueva en los aviones
const PA=t('fuentes/pantalla.js').trim(),av=t('aviones/index.html'),nu=av.replace(/<script>\/\*(PANTALLA\*\/<|\ Pantalla:)[\s\S]*?(\/script>)/,(m,a)=>'<script>'+PA+'\n</script>');if(!nu.includes(PA))throw Error('Falta el hueco de pantalla en aviones');if(nu!==av)escribe(R('aviones/index.html'),nu);
h=pon(h,'/*PANTALLA*/',PA+'\n');
h=pon(h,'/*FUENTES*/',[500,700].map(w=>`@font-face{font-family:'Pixelify Sans';font-weight:${w};src:url(data:font/woff2;base64,${b64(`node_modules/@fontsource/pixelify-sans/files/pixelify-sans-latin-${w}-normal.woff2`)}) format('woff2')}`).join(''));
// los modelos van en trozos: tras cada uno, la barra de carga avanza con lo que se ha descargado de verdad
const TZ=400000,tz=coches.flatMap(n=>{const d=b64(`fuentes/coches/modelos/${n}.glb`),r=[];for(let i=0;i<d.length;i+=TZ)r.push([n,d.slice(i,i+TZ)]);return r}),modelos='<script>function baja(p){document.querySelector("#barra i").style.width=p*.7+"%";document.getElementById("msg").textContent="Descargando "+p+" %"}</script>\n'+tz.map(([n,d],i)=>`<script type="text/plain" data-glb="${n}">${d}</script><script>baja(${Math.round((i+1)/tz.length*100)})</script>\n`).join('');
h=pon(h,'<!--GUION-->',modelos+'<script type="module">'+o.text.split('</script').join('<\\/script')+'</script>');
h=pon(h,'<!--VOLVER-->','<a class="b" href="../index.html">Otros juegos</a>');h=pon(h,'<!--ENLACES-->','<link rel="manifest" href="../manifest.webmanifest"><link rel="apple-touch-icon" href="../img/icono-192.png">');
escribe(R('coches/index.html'),h);console.log('coches/index.html',(h.length/1e6).toFixed(1)+' MB:',coches.join(', '));
