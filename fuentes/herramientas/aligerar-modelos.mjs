// npm run modelos [-- Uro Lince]  ->  modelos/N.glb (completo) pasa a fuentes/coches/modelos/N.glb (ligero, el que usa el juego).
import {readdirSync,existsSync} from 'node:fs';import {fileURLToPath} from 'node:url';import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import * as f from '@gltf-transform/functions';import sharp from 'sharp';
const R=p=>fileURLToPath(new URL('../../'+p,import.meta.url)),pide=process.argv.slice(2),L=pide.length?pide:existsSync(R('modelos'))?readdirSync(R('modelos')).filter(n=>n.endsWith('.glb')).map(n=>n.slice(0,-4)):[];
if(!L.length)console.log('No hay modelos/*.glb');
for(const n of L){const io=new NodeIO().registerExtensions(ALL_EXTENSIONS),d=await io.read(R(existsSync(R(`modelos/juego/${n}.glb`))?`modelos/juego/${n}.glb`:`modelos/${n}.glb`)) /* modelos/juego: malla ya reducida en Blender, si la hay */;
 for(const m of d.getRoot().listMaterials()){m.setOcclusionTexture(null);m.setEmissiveTexture(null)}
 await d.transform(f.prune(),f.dedup(),f.weld(),f.quantize({quantizePosition:14,quantizeNormal:8,quantizeTexcoord:12,quantizeWeight:8}));
 for(const t of d.getRoot().listTextures()){const c=/color/.test(t.getName());t.setImage(new Uint8Array(await sharp(Buffer.from(t.getImage())).resize(c?2048:1024,null,{kernel:'lanczos3'}).jpeg({quality:c?86:84}).toBuffer())).setMimeType('image/jpeg')}
 await io.write(R(`fuentes/coches/modelos/${n}.glb`),d);console.log(n,'listo:',d.getRoot().listMeshes().reduce((s,m)=>s+m.listPrimitives().reduce((a,q)=>a+q.getIndices().getCount()/3,0),0),'triángulos')}
