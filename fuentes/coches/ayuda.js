/* ---------- Ayudas a la conducción: S.con = 2 deportiva (de serie), 1 fácil, 0 experta ---------- */
/* Se pega en juego.js donde pone AYUDA. Con «Experta» no interviene nada de esto.
   Deportiva: corre y solo frena sola en el último momento. La cola no se suelta con gas y giro: se probó y acababa en zigzag; para derrapar está el freno de mano. Fácil: tranquila, frena pronto y no se cruza.
   Cada ayuda tiene su interruptor en el menú (S.ay): d dirección, e estabilidad, g guía, f frenada. hay('f') dice si está puesta. Los modos son atajos: fácil y deportiva las encienden todas y experta las apaga.
   1. El giro máximo es el que aguantan las ruedas a esa velocidad (giMax), y el volante entra y sale sin tirones.
   2. Control de tracción y de estabilidad en paso(): no patina al acelerar ni se cruza. Con freno de mano se sueltan, para derrapar.
   3. Sobre una carretera y mirando hacia ella: guía suave hacia el camino y frenada sola antes de las curvas. */
/* gi = parte del agarre que se deja usar al girar; gui = cuánto completa la guía (con 1 se conduce solo) y ced = cuánto cede cuando giras tú; ag = agarre con el que se calcula la velocidad de cada curva [circuito, resto]; fr = frenada prevista; est = control de estabilidad; top = velocidad máxima en carretera, m/s */
const MOD=[null,{gi:.70,gui:.65,ced:.75,ag:[.40,.33],fr:6.5,est:7,lat:1.6,top:40},{gi:.80,gui:.65,ced:.50,ag:[.56,.47],fr:9,est:6,lat:1,top:99}],mo=()=>MOD[S.con],hay=k=>S.con>0&&!!S.ay[k];
const AY={gi:0,guia:0,vmx:99,act:false};
const agarreL=(asf,C=CO)=>C.mu[asf?0:1]*C.giro[asf?0:1]*9.8,batalla=()=>CO.W[0][1]-CO.W[1][1];
const giMax=va=>min(CO.dir*(1-.45*ss(4,12,abs(va))),Math.atan(batalla()*min(agarreL(WH[2].as&&WH[3].as)*mo().gi/max(4,va*va),.95/max(3,abs(va))))); // como mucho 55° por segundo: con reflejos normales, girar más rápido acaba en bandazos
/* curvatura con signo de cada vía (+ = hacia la izquierda), suavizada; se calcula una vez */
function curvas(v){if(v.cu)return v.cu;const n=v.n,w=i=>v.cer?(i+n)%n:clamp(i,0,n-1),c=v.t.map((_,i)=>{const a=v.t[w(i-2)],b=v.t[w(i+2)],d=hypot(v.p[w(i+2)].x-v.p[w(i-2)].x,v.p[w(i+2)].z-v.p[w(i-2)].z)||1;return Math.asin(clamp(a.z*b.x-a.x*b.z,-1,1))/d});return v.cu=c.map((_,i)=>(c[w(i-1)]+2*c[i]+c[w(i+1)])/4)}
function ayuda(dt){const va=B.v.dot(ade),vh=max(0,va),sube=ent.gir*AY.gi<=0||abs(ent.gir)<abs(AY.gi);AY.gi+=clamp(ent.gir-AY.gi,-dt*(sube?6:3.4),dt*(sube?6:3.4));AY.guia=0;AY.vmx=hay('f')?mo().top:999;AY.act=false;
 if(!jugando||ent.man||va<2)return;const o=enVia(B.p.x,B.p.z),v=o.v,m=o.m,i0=o.i;if(!v||m>2.5)return;
 const q=v.p[i0],t=v.t[i0],al=t.x*ade.x+t.z*ade.z,se=al>=0?1:-1;if(abs(al)<.75)return;AY.act=true;
 const n=v.n,DS=v.ds??=hypot(v.p[1].x-v.p[0].x,v.p[1].z-v.p[0].z),w=i=>v.cer?((i%n)+n)%n:clamp(i,0,n-1),cu=curvas(v);
 /* guía: persigue un punto de la carretera por delante, respetando el carril que llevas mientras no te salgas */
 const lad=(B.p.x-q.x)*-t.z+(B.p.z-q.z)*t.x,bor=max(.6,v.w-CO.W[0][0]-.9),of=clamp(lad,-bor,bor),Ld=5+vh*.42,k=w(i0+se*Math.round(Ld/DS)),g=v.p[k],u=v.t[k],dx=g.x-u.z*of-B.p.x,dz=g.z+u.x*of-B.p.z,a=atan2(dx,dz)-yaw(),s=sin(atan2(sin(a),cos(a)));
 if(hay('g'))AY.guia=Math.atan(batalla()*2*s/max(4,hypot(dx,dz)));
 /* frenada: la velocidad más alta con la que se llega bien a cada curva de delante */
 if(!hay('f'))return;const ag=agarreL(v.tipo!==1)*mo().ag[v.tipo===2?0:1],fr=mo().fr*(v.tipo===1?.6:1),N=Math.ceil((vh*vh/(2*fr)+8)/DS);for(let j=0;j<=N;j++){if(!v.cer&&(i0+se*j<0||i0+se*j>=n))break;const c=abs(cu[w(i0+se*j)]);if(c>.002)AY.vmx=min(AY.vmx,sqrt(ag/c+2*fr*max(0,j*DS-vh*(S.con>1?.05:.12))))}
 AY.vmx=max(AY.vmx,7);const ex=vh-AY.vmx;if(ex>-1)ent.gas*=clamp(-ex,0,1);if(ex>.4)ent.fre=max(ent.fre,clamp(ex*.22,0,S.con>1?1:.8))}
/* ángulo de las ruedas que pide la conducción fácil: lo del pulgar manda y la guía solo completa */
const dirFacil=(va,lim)=>{const g=giMax(va),d=hay('d'),l=d?g:lim,p=(d?AY.gi:ent.gir)*l;return clamp(p+clamp(AY.guia,-g,g)*mo().gui*(1-mo().ced*abs(AY.gi)),-l,l)};
/* control de estabilidad: el coche gira lo que dicen las ruedas delanteras, ni más ni menos */
function estable(va){if(ent.man||WH.filter(w=>w.g).length<3||abs(va)<3)return;const ob=va*Math.tan(est.dir)/batalla();TQ.addScaledVector(up,clamp((ob-B.w.dot(up))*Iv.y*mo().est,-Iv.y*9,Iv.y*9));F.addScaledVector(izq,-clamp(B.v.dot(izq)*MASA*mo().lat,-MASA*3,MASA*3))}
