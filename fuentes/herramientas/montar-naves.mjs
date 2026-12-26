// npm run naves  ->  modelos/naves/N.glb (completo) se aligera y se incrusta en aviones/index.html, en <script id="nave-N">.
// Quita lo que no se ve en vuelo (tren guardado, interiores), gira el morro a -z y separa una malla por cada hueso móvil.
import {readFileSync as lee,writeFileSync as escribe} from 'node:fs';import {fileURLToPath} from 'node:url';import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import sharp from 'sharp';import * as T from 'three';
const R=p=>fileURLToPath(new URL('../../'+p,import.meta.url)),HTML=R('aviones/index.html');
const NAVES={Vencejo:{esc:1.4,alto:-2.25,z:.3,quita:/^(tren_|eje_)/,movil:/^(aleron_|timon_|tobera_|freno$)/}};
let html=lee(HTML,'utf8');
for(const[n,C]of Object.entries(NAVES)){
 const d=await new NodeIO().registerExtensions(ALL_EXTENSIONS).read(R(`modelos/naves/${n}.glb`)),r=d.getRoot(),nodos=r.listNodes(),pad=new Map();for(const o of nodos)for(const c of o.listChildren())pad.set(c,o);
 // pose: animaciones en un instante (0..1) aplicadas sobre el reposo
 const pose=an=>{const g=new Map();for(const[k,t]of Object.entries(an))for(const c of r.listAnimations().find(a=>a.getName()==k).listChannels()){const s=c.getSampler(),I=s.getInput().getArray(),O=s.getOutput().getArray(),x=I[0]+t*(I.at(-1)-I[0]);let i=0;while(i<I.length-2&&I[i+1]<x)i++;const f=Math.min(1,Math.max(0,(x-I[i])/(I[i+1]-I[i]||1)));g.set(c.getTargetNode(),new T.Quaternion().fromArray(O,i*4).slerp(new T.Quaternion().fromArray(O,i*4+4),f).toArray())}
  const m=new Map(),w=o=>{if(!m.has(o)){const l=new T.Matrix4().compose(new T.Vector3(...o.getTranslation()),new T.Quaternion(...(g.get(o)||o.getRotation())),new T.Vector3(...o.getScale()));m.set(o,pad.has(o)?w(pad.get(o)).clone().multiply(l):l)}return m.get(o)};nodos.forEach(w);return m};
 const sk=r.listSkins()[0],J=sk.listJoints(),ib=sk.getInverseBindMatrices().getArray(),IB=J.map((_,i)=>new T.Matrix4().fromArray(ib,i*16)),
  juego=new T.Matrix4().makeScale(-C.esc,C.esc,-C.esc).setPosition(0,C.alto,C.z),
  mats=an=>{const p=pose(an);return J.map((j,i)=>juego.clone().multiply(p.get(j)).multiply(IB[i]))};
 const P=[],N=[],UV=[],MA=[],H=[],TR=[];let blando=0;
 for(const m of r.listMeshes())for(const q of m.listPrimitives()){const b=P.length,a=k=>q.getAttribute(k),mt=q.getMaterial().getName(),v=[];
  for(let i=0;i<a('POSITION').getCount();i++){const w=a('WEIGHTS_0').getElement(i,[]),k=w.indexOf(Math.max(...w));if(w[k]<.99)blando++;P.push(new T.Vector3(...a('POSITION').getElement(i,v)));N.push(new T.Vector3(...a('NORMAL').getElement(i,v)));UV.push(a('TEXCOORD_0').getElement(i,[]));H.push(a('JOINTS_0').getElement(i,v)[k]);MA.push(/CRISTAL/.test(mt)?2:/LUZ/.test(mt)?1:0)}
  const I=q.getIndices().getArray();for(let i=0;i<I.length;i+=3)if(!C.quita.test(J[H[b+I[i]]].getName()))TR.push([b+I[i],b+I[i+1],b+I[i+2]])}
 // visibilidad: z-buffer desde muchas direcciones y en varias posturas
 const vis=new Uint8Array(TR.length),RS=1500,DI=70;
 for(const[an,nd]of[[{Tren:0},DI],[{Tren:0,Mandos:.25},DI/2],[{Tren:0,Mandos:.75,Aerofreno:1},DI/2]]){const M=mats(an),X=P.map((p,i)=>p.clone().applyMatrix4(M[H[i]]));
  for(let k=0;k<nd;k++){const y=1-2*(k+.5)/nd,f=k*2.39996,s=Math.sqrt(1-y*y),D=new T.Vector3(Math.cos(f)*s,y,Math.sin(f)*s),A=new T.Vector3(.3,1,.2).cross(D).normalize(),B=D.clone().cross(A),e=RS/22,Z=new Float32Array(RS*RS).fill(-1e9),Q=new Int32Array(RS*RS).fill(-1),S=X.map(p=>[p.dot(A)*e+RS/2,p.dot(B)*e+RS/2,p.dot(D)]);
   TR.forEach((t,i)=>{const[a,b,c]=t.map(j=>S[j]),ar=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);if(Math.abs(ar)<1e-6)return;const x1=Math.ceil(Math.max(a[0],b[0],c[0])),y1=Math.ceil(Math.max(a[1],b[1],c[1]));
    for(let y=Math.max(0,Math.floor(Math.min(a[1],b[1],c[1])));y<=y1&&y<RS;y++)for(let x=Math.max(0,Math.floor(Math.min(a[0],b[0],c[0])));x<=x1&&x<RS;x++){const u=((b[0]-x)*(c[1]-y)-(b[1]-y)*(c[0]-x))/ar,v=((c[0]-x)*(a[1]-y)-(c[1]-y)*(a[0]-x))/ar,w=1-u-v;if(u<-.01||v<-.01||w<-.01)continue;const z=u*a[2]+v*b[2]+w*c[2],o=y*RS+x;if(z>Z[o]){Z[o]=z;Q[o]=i}}});
   for(const i of Q)if(i>=0)vis[i]=1}}
 // una malla por hueso móvil; el resto, fijo
 const M=mats({Tren:0}),nor=M.map(m=>new T.Matrix3().getNormalMatrix(m)),W=pose({Tren:0}),G={fijo:[]};TR.forEach((t,i)=>{if(!vis[i])return;const h=J[H[t[0]]].getName();(G[C.movil.test(h)?h:'fijo']??=[]).push(t)});
 // eje de giro de cada pieza, en el sistema del juego: se saca de su animación
 const giro=(h,an,t)=>{const j=J.findIndex(j=>j.getName()==h),m=mats({Tren:0,...{[an]:t}})[j].clone().multiply(M[j].clone().invert()),q=new T.Quaternion().setFromRotationMatrix(m);if(q.w<0)q.set(-q.x,-q.y,-q.z,-q.w);const a=2*Math.acos(Math.min(1,q.w)),s=Math.sin(a/2)||1;return a<.01?[0,0,0]:[q.x/s*a,q.y/s*a,q.z/s*a].map(v=>+v.toFixed(4))};
 const cab={piezas:[]},trozos=[];let des=0,tri=0;const mete=a=>{const b=Buffer.from(a.buffer,a.byteOffset,a.byteLength),o=des;trozos.push(b);des+=b.length;const f=(4-des%4)%4;if(f){trozos.push(Buffer.alloc(f));des+=f}return o};
 const caja=new T.Box3();for(const L of Object.values(G))for(const t of L)for(const i of t)caja.expandByPoint(P[i].clone().applyMatrix4(M[H[i]]));const med=caja.getCenter(new T.Vector3()),K=Math.max(...caja.getSize(new T.Vector3()).toArray())/2;cab.k=K;cab.c=med.toArray();
 for(const[h,L]of Object.entries(G)){const mv=h!='fijo',j=J.findIndex(j=>j.getName()==h),piv=mv?new T.Vector3().setFromMatrixPosition(juego.clone().multiply(W.get(J[j]))):new T.Vector3();
  for(let a=0;a<L.length;){const id=new Map(),p=[],no=[],uv=[],ma=[],I=[];for(;a<L.length&&id.size<65530;a++)for(const i of L[a]){const x=P[i].clone().applyMatrix4(M[H[i]]).sub(med).divideScalar(K),y=N[i].clone().applyMatrix3(nor[H[i]]).normalize(),g=[...x.toArray().map(v=>Math.round(v*32767)),...y.toArray().map(v=>Math.round(v*127)),...UV[i].map(v=>Math.round(Math.min(1,Math.max(0,v))*65535)),MA[i]],k=g.join();if(!id.has(k)){id.set(k,id.size);p.push(...g.slice(0,3),0);no.push(...g.slice(3,6),g[8]);uv.push(g[6],g[7])}I.push(id.get(k))}
   tri+=I.length/3;const o={h,nv:id.size,ni:I.length,p:mete(new Int16Array(p)),n:mete(new Int8Array(no)),u:mete(new Uint16Array(uv)),i:mete(new Uint16Array(I))};
   if(mv){o.piv=piv.toArray().map(v=>+v.toFixed(4));o.alabeo=giro(h,'Mandos',.25);o.cabeceo=giro(h,'Mandos',0);o.freno=giro(h,'Aerofreno',1)}cab.piezas.push(o)}}
 for(const[k,t,l,q]of[['color',/_color/,2048,82],['orm',/_orm/,1024,80]]){const b=await sharp(Buffer.from(r.listTextures().find(x=>t.test(x.getName())).getImage())).resize(l,l,{kernel:'lanczos3'}).jpeg({quality:q}).toBuffer();cab[k]=[mete(b),b.length]}
 const dat=JSON.stringify(cab)+'\n'+Buffer.concat(trozos).toString('base64'),et=`<script type="text/plain" id="nave-${n}">`,i=html.indexOf(et),nuevo=et+dat+'</script>';
 if(i<0){const m='<script type="module">';html=html.replace(m,()=>nuevo+'\n'+m)}else html=html.slice(0,i)+nuevo+html.slice(html.indexOf('</script>',i)+9);
 console.log(n,TR.length,'->',tri,'triángulos;',(dat.length/1e6).toFixed(2),'MB; pesos blandos',blando,'; caja',caja.min.toArray().map(v=>v.toFixed(2)).join(),caja.max.toArray().map(v=>v.toFixed(2)).join());for(const p of cab.piezas)console.log(' ',p.h,p.nv,p.ni/3,JSON.stringify([p.piv,p.alabeo,p.cabeceo,p.freno]));
}
escribe(HTML,html);
