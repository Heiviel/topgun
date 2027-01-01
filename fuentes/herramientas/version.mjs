// Pone la misma versión en el menú y en los dos juegos, y la escribe en version.json. Solo cambia si cambió algo.
import {readFileSync,writeFileSync,existsSync} from 'node:fs';import {createHash} from 'node:crypto';import {fileURLToPath} from 'node:url';
const R=p=>fileURLToPath(new URL('../../'+p,import.meta.url)),PAG=[['index.html','./'],['aviones/index.html','../'],['coches/index.html','../']],HUE=/<script>\/\*VERSION\*\/[\s\S]*?<\/script>/,src=readFileSync(R('fuentes/version.js'),'utf8').trim();
const lee=p=>readFileSync(R(p),'utf8');export const huella=()=>{const h=createHash('sha256').update(src);for(const[p]of PAG){const t=lee(p);if(!HUE.test(t))throw Error('Falta el hueco de versión en '+p);h.update(t.replace(HUE,''))}return h.digest('hex').slice(0,12)};
export const actual=()=>existsSync(R('version.json'))?JSON.parse(lee('version.json')):{};
export function pone(){const h=huella(),a=actual();let v=a.v;if(a.h!==h){const d=new Intl.DateTimeFormat('es-ES',{timeZone:'Europe/Madrid',day:'numeric',month:'numeric',year:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),g=k=>d.find(x=>x.type===k).value;v=`${g('day')}-${g('month')}-${g('year')} ${g('hour')}.${g('minute')}`;writeFileSync(R('version.json'),JSON.stringify({v,h})+'\n')}
 for(const[p,m]of PAG){const t=lee(p),n=t.replace(HUE,()=>'<script>/*VERSION*/'+src.replace("/*V*/'0'/*V*/",JSON.stringify(v)).replace("/*M*/'./'/*M*/",JSON.stringify(m))+'</script>');if(n!==t)writeFileSync(R(p),n)}return v}
if(process.argv[1]===fileURLToPath(import.meta.url))console.log('Versión',pone());
