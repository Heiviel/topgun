import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {CREAL,RTer,RArb,RObj,RPuf,RVia,RAgu,RCie,RCar,VHie,RHie,PREAL,BLO} from './realista.js';
T.ColorManagement.enabled=false;
const $=i=>document.getElementById(i),V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),{sin,cos,abs,min,max,PI,exp,hypot,sqrt,floor,atan2,random}=Math;
const clamp=(v,a,b)=>max(a,min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const EX=V(1,0,0),EY=V(0,1,0),EZ=V(0,0,1),movil=PAN.tac;
/* ---------- Guardado ---------- */
const S={coche:'Tejon',est:0,cal:1,px:1,hud:true,son:false,glo:[],mejor:0,con:2,ay:{d:1,e:1,g:1,f:1}};try{Object.assign(S,JSON.parse(localStorage.getItem('ruta-ambar')||'{}'))}catch{}
const guarda=()=>{try{localStorage.setItem('ruta-ambar',JSON.stringify(S))}catch{}};
/* ---------- Coches ---------- */
const COCHES={
 Tejon:{titulo:'Tejón 4x4',R:.52,W:[[.9,1.42],[.9,-1.42]],masa:1850,I:[2900,3100,1500],cg:[0,.62,.05],K:23500,C:2900,rec:.36,baj:.205,mu:[1.10,1.02],par:[4700,4700],vmax:46,dir:.56,dirV:.050,vol:7,porton:-1.5,puerta:1.1,capo:.95,
  cab:[.36,1.80,-.17],mira:[.30,1.30,4],dist:7.2,largo:2.3,
  choq:[[.8,.88,2.28],[.8,.9,-2.2],[.62,2.12,.4],[.62,2.1,-.62],[.8,1.5,2.0],[.82,1.52,-2.05],[.85,.88,0]]},
 Lince:{titulo:'Lince GT',R:.335,W:[[.785,1.36],[.775,-1.36]],masa:1420,I:[2100,2400,620],cg:[0,.40,.04],K:39000,C:3700,rec:.165,baj:.09,mu:[1.35,.80],par:[600,5200],vmax:64,dir:.60,dirV:.050,vol:7,porton:.85,puerta:1.05,capo:.9,
  cab:[.36,1.05,-.29],mira:[.34,.60,4],dist:6.0,largo:2.25,
  choq:[[.72,.24,2.2],[.75,.26,-2.2],[.55,1.2,.1],[.6,1.17,-.5],[.78,.76,2.0],[.8,.93,-2.0],[.85,.2,0]]},
 /* muscle de carreras: más ancho, más motor y mucho agarre en asfalto; en tierra se va de atrás */
 Uro:{titulo:'Uro R',R:.335,W:[[.865,1.44],[.885,-1.40]],masa:1380,I:[2150,2450,680],cg:[0,.36,.0],K:42000,C:3900,rec:.165,baj:.09,mu:[1.50,.74],par:[0,7400],vmax:74,dir:.58,dirV:.052,vol:7,porton:.85,puerta:1.05,capo:.9,
  cab:[.36,1.035,-.29],mira:[.34,.60,4],dist:6.3,largo:2.3,
  choq:[[.85,.22,2.2],[.78,.26,-2.25],[.53,1.17,.1],[.58,1.13,-.5],[.78,.76,2.0],[.8,.95,-2.0],[.95,.17,0]]},
 /* todoterreno gigante: rueda de metro y medio, pasa por encima de casi todo; lento de dirección y pesado */
 Orix:{titulo:'Órix',R:.76,W:[[1.18,1.80],[1.18,-1.80]],masa:2600,I:[5200,5600,2900],cg:[0,.86,.05],K:35500,C:4300,rec:.28,baj:.18,mu:[1.02,1.06],par:[6600,6600],vmax:44,dir:.36,dirV:.035,vol:12.5,porton:.95,puerta:1.1,capo:.85,barra:.34,anr:.24,rc:1.42,
  cab:[.38,2.09,-.28],mira:[.34,1.62,4],dist:9.4,largo:2.6,
  choq:[[.6,.98,2.55],[.75,1.55,-2.7],[.62,2.5,.3],[.62,2.5,-.85],[.75,1.85,2.0],[.8,2.0,-2.3],[.86,.98,0]]}};
for(const n in COCHES)COCHES[n]={barra:.225,anr:.12,rc:.86,giro:[1.6,1.7],...COCHES[n]}; // giro = agarre lateral extra [asfalto, tierra]; brazo de dirección, semiancho de apoyo de la rueda y radio de choque
let CO=COCHES[S.coche]||COCHES.Tejon;

/* ---------- Ruido (el mismo de Vuelo Ámbar) ---------- */
const P=new Uint8Array(512);{let s=9137;const r=()=>(s=(s*16807)%2147483647)/2147483647,a=[...Array(256).keys()];for(let i=255;i;i--){const j=floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}for(let i=0;i<512;i++)P[i]=a[i&255]}
const GR=[1,0,-1,0,0,1,0,-1,.7,.7,-.7,.7,.7,-.7,-.7,-.7];
function noise(x,y){const X=floor(x),Y=floor(y),i=X&255,j=Y&255;x-=X;y-=Y;const u=x*x*x*(x*(x*6-15)+10),v=y*y*y*(y*(y*6-15)+10),g=(h,a,b)=>{h=(h&7)*2;return GR[h]*a+GR[h+1]*b},A=P[i]+j,B=P[i+1]+j;return 1.5*lerp(lerp(g(P[A],x,y),g(P[B],x-1,y),u),lerp(g(P[A+1],x,y-1),g(P[B+1],x-1,y-1),u),v)}
const dado=s=>{s=(s>>>0)||1;return()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return(s>>>0)/4294967296}};
/* el circuito va en una vega suave: dentro del óvalo manda nat1, fuera el monte natural */
const CIX=-760,CIZ=1480;function nat(x,z){const d=hypot((x-CIX)/660,(z-CIZ)/440);if(d>1.5)return nat0(x,z);const h=24+7*noise(x/330+4,z/330)+2.2*noise(x/120,z/120+8);return d<=1?h:lerp(h,nat0(x,z),ss(1,1.5,d))}
function nat0(x,z){const b=noise(x/560,z/560)+.42*noise(x/230+9,z/230)+.13*noise(x/85,z/85+5),m=ss(-.02,.5,noise(x/1500+31.5,z/1500+7.2)+b*.22),r=1.08-sqrt(noise(x/420+3,z/420+17)**2+.012),q=1.08-sqrt(noise(x/150+13,z/150)**2+.012);return b*34+9+m*(r*r*118+q*q*r*26-12)}
const bosque=(x,z)=>noise(x/210+50,z/210+20)+.5*noise(x/70,z/70+70);

/* ---------- Carreteras: se tallan en el terreno ---------- */
const VIAS=[],HA=new Map(),HC=48;
const viaR={d:999,h:0,i:0,v:null,m:999};
function via(pts,cer,w,tipo,fija,fin){let c=new T.CatmullRomCurve3(pts.map(p=>V(p[0],0,p[1])),cer,'centripetal');if(tipo===2){/* curvatura sin tirones */let q=c.getSpacedPoints(900).slice(0,900);for(let k=0;k<50;k++)q=q.map((a,i)=>a.clone().multiplyScalar(2).add(q[(i+899)%900]).add(q[(i+1)%900]).multiplyScalar(.25));c=new T.CatmullRomCurve3(q,true,'centripetal')}const L=c.getLength(),n=Math.round(L/4);c.arcLengthDivisions=n*2;c.updateArcLengths();const p=[],t=[];for(let i=0;i<n+(cer?0:1);i++){p.push(c.getPointAt(i/n));t.push(c.getTangentAt(i/n))}
  const N=p.length;let h=p.map(q=>max(3.2,nat(q.x,q.z)));if(fija!=null)h[0]=fija;if(fin!=null)h[N-1]=fin;for(let k=0;k<(tipo===1?70:tipo?130:260);k++)h=h.map((v,i)=>!cer&&(i===0||i===N-1)?v:(h[(i+N-1)%N]+2*v+h[(i+1)%N])/4);
  if(tipo!==2){/* pendiente máxima: la media de las dos envolventes que la cumplen es lo que menos mueve el terreno. Los extremos fijos se respetan */const g=4*(tipo?.28:.22);for(const s of[1,-1]){const e=h.slice();for(let v=0;v<2;v++){for(let i=cer||v?0:1;i<N;i++)e[i]=s>0?max(e[i],e[(i+N-1)%N]-g):min(e[i],e[(i+N-1)%N]+g);for(let i=N-1;i>=0;i--)if(cer||i<N-1)e[i]=s>0?max(e[i],e[(i+1)%N]-g):min(e[i],e[(i+1)%N]+g);if(!cer)break}if(s>0)var eA=e;else h=e.map((q,i)=>(q+eA[i])/2)}
   const sua=(k,f)=>{for(;k--;)h=h.map((v,i)=>f&&f(i)||!cer&&(i===0||i===N-1)?v:(h[(i+N-1)%N]+2*v+h[(i+1)%N])/4)};sua(40);
   /* cerca de otra vía ya hecha, a su altura: así los cruces quedan lisos */if(!cer){const lo=Array(N).fill(-1e9),hi=Array(N).fill(1e9),pg=new Set();p.forEach((q,i)=>{const o=enVia(q.x,q.z);if(!o.v||o.m>39)return;const k=max(0,o.m-3)*.3;lo[i]=o.h-k;hi[i]=o.h+k;if(o.m<3)pg.add(i)});if(fija!=null)lo[0]=hi[0]=fija;if(fin!=null)lo[N-1]=hi[N-1]=fin;
    const ba=(a,b)=>{lo[a]=max(lo[a],lo[b]-g);hi[a]=min(hi[a],hi[b]+g)};for(let i=1;i<N;i++)ba(i,i-1);for(let i=N-2;i>=0;i--)ba(i,i+1);h=h.map((q,i)=>lo[i]>hi[i]?(lo[i]+hi[i])/2:clamp(q,lo[i],hi[i]));sua(8,i=>pg.has(i))}}
  const v={p,t,h,n:N,cer,w,tipo,id:VIAS.length};VIAS.push(v);
  for(let i=0;i<N;i++){const a=floor(p[i].x/HC),b=floor(p[i].z/HC);for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++){const K=(a+j)*4096+b+k;let l=HA.get(K);if(!l)HA.set(K,l=[]);l.push(v.id*65536+i)}}return v}
function enVia(x,z){const l=HA.get(floor(x/HC)*4096+floor(z/HC)),o=viaR;o.d=o.m=999;o.v=null;if(!l)return o;let bm=1e9,bi=0,bv=null;
  for(const c of l){const v=VIAS[c>>16],i=c&65535,q=v.p[i],d=sqrt((q.x-x)**2+(q.z-z)**2)-v.w;if(d<bm){bm=d;bi=i;bv=v}}
  const q=bv.p[bi],t=bv.t[bi],s=(x-q.x)*t.x+(z-q.z)*t.z,j=bv.cer?(bi+(s>0?1:-1)+bv.n)%bv.n:clamp(bi+(s>0?1:-1),0,bv.n-1),r=bv.p[j],ex=r.x-q.x,ez=r.z-q.z,e2=ex*ex+ez*ez||1,k=clamp(((x-q.x)*ex+(z-q.z)*ez)/e2,0,1);
  o.d=hypot(x-q.x-ex*k,z-q.z-ez*k);o.h=lerp(bv.h[bi],bv.h[j],k);o.i=bi;o.v=bv;o.m=o.d-bv.w;return o}
const anillo=via([...Array(22)].map((_,i)=>{const a=i/22*2*PI,r=610+150*sin(3*a+.6)+95*sin(5*a+1)+45*cos(9*a);return[cos(a)*r,sin(a)*r]}),true,5.4,0);
const cruce=(i,o)=>{const q=anillo.p[i],t=anillo.t[i];return[q.x-t.z*o,q.z+t.x*o]};
{const n=anillo.n,A=Math.round(n*.10),B=Math.round(n*.58);via([cruce(A,0),[250,150],[90,30],[-60,-110],[-250,-120],cruce(B,0)],false,3.0,1,anillo.h[A]);
 const C=Math.round(n*.80);const c=anillo.p[C];via([[c.x,c.z],[c.x*1.22+60,c.z*1.25],[c.x*1.5-40,c.z*1.45],[c.x*1.62+150,c.z*1.75],[c.x*1.3+260,c.z*2.0]],false,3.0,1,anillo.h[C])}
/* explanadas: parque de obstáculos y aldeas */
/*CIRCUITO*/
const LLA=[];const llano=(i,o,r)=>{const[x,z]=cruce(i,o);LLA.push({x,z,r,h:anillo.h[i]+.2,a:atan2(anillo.t[i].x,anillo.t[i].z)});return LLA.at(-1)};
const INI=6,PAR=llano(INI+8,-62,48);[.24,.44,.70].forEach((k,i)=>llano(Math.round(anillo.n*k),i%2?-40:40,30));
function alt0(x,z){let h=nat(x,z);for(const l of LLA){const d=hypot(x-l.x,z-l.z);if(d<l.r+34)h=lerp(l.h,h,ss(l.r,l.r+34,d))}
  const v=enVia(x,z);if(v.v&&v.m<40){const m=v.m,k=v.v.tipo;h=k===2?lerp(v.h,h,ss(24,40,m)):lerp(v.h,h,ss(1.6,k?26:39,m))}return h}
/* rejilla de 4 m compartida por la malla y la física: lo que se ve es lo que se pisa */
const D=4,GH=new Map();const gh=(i,j)=>{const k=i*65536+j;let h=GH.get(k);if(h===undefined){if(GH.size>90000)GH.clear();GH.set(k,h=alt0(i*D,j*D))}return h};
function suelo(x,z){const a=x/D,b=z/D,i=floor(a),j=floor(b),u=a-i,v=b-j,h00=gh(i,j),h10=gh(i+1,j),h01=gh(i,j+1),h11=gh(i+1,j+1);return u+v<1?h00+(h10-h00)*u+(h01-h00)*v:h11+(h01-h11)*(1-u)+(h10-h11)*(1-v)}

/* ---------- Render en baja resolución ---------- */
if(!document.createElement('canvas').getContext('webgl2')){$('msg').textContent='Este navegador no tiene gráficos 3D (WebGL 2): prueba con otro';throw Error('sin WebGL 2')}
const R=new T.WebGLRenderer({canvas:$('c'),antialias:false,powerPreference:'high-performance'});R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=true;
const esc=new T.Scene(),cam=new T.PerspectiveCamera(60,1,.22,4200);let W=600,H=270,rt,fovB=58;
const SUN=V(-.55,.40,-.74).normalize(),MS=1024,shRT=new T.WebGLRenderTarget(MS,MS,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthTexture:new T.DepthTexture(MS,MS,T.UnsignedIntType)}),shC=new T.OrthographicCamera(-26,26,26,-26,1,160);shC.layers.set(1);
const U={uT:{value:0},uSun:{value:SUN},uSM:{value:new T.Matrix4()},uSh:{value:shRT.depthTexture},uF:{value:0},uFp:{value:V()},uFd:{value:V(0,0,1)},uHo:{value:null},uCa:{value:new T.Vector4(0,-99,0,1)},uCy:{value:0}};
const COMUN=`uniform float uT,uF;uniform vec3 uSun,uFp,uFd;uniform mat4 uSM;uniform highp sampler2D uSh;
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 haze(vec3 d){float s=max(dot(normalize(vec3(d.x,0.,d.z)),normalize(vec3(uSun.x,0.,uSun.z))),0.);return mix(vec3(.62,.50,.68),vec3(1.,.74,.44),s*s);}
vec3 fog(vec3 c,vec3 w){vec3 d=w-cameraPosition;float l=length(d);float f=1.-exp(-pow(l/1050.,1.6));return mix(c,haze(d/l),f);}
float som(vec3 w,vec3 n){vec4 p=uSM*vec4(w+n*.07,1.);vec3 q=p.xyz*.5+.5;if(q.x<0.||q.x>1.||q.y<0.||q.y>1.||q.z>1.)return 0.;return step(texture2D(uSh,q.xy).r+.0012,q.z);}
vec3 lit(vec3 a,vec3 n,vec3 w,float k){float d=dot(n,uSun)*.62+.34+n.y*.20+k;
 float sh=smoothstep(.56,.62,vn(w.xz/190.+uT*.012)*.65+vn(w.xz/70.)*.35);d-=sh*.17;d=mix(d,min(d,.36)-.05,som(w,n));
 float b=smoothstep(.30,.36,d)*.45+smoothstep(.56,.62,d)*.4+smoothstep(.82,.88,d)*.3;vec3 c=mix(vec3(.42,.34,.62),vec3(1.12,1.0,.84),b);
 if(uF>0.){vec3 e=w-uFp;float l=length(e);c+=vec3(1.,.86,.55)*uF*step(.88,dot(e/l,uFd))*max(0.,1.-l/34.);}return a*c;}
`;
const MATS=[],mat=(vs,fs,o={})=>{const m=new T.ShaderMaterial({defines:S.est?{REAL:1}:{},uniforms:{...U,...o.u},vertexShader:vs,fragmentShader:COMUN+'\n#ifdef REAL\n'+CREAL+o.re+'\n#else\n'+fs+'\n#endif\n',vertexColors:!!o.vc,side:o.side??T.FrontSide,depthWrite:o.dw??true,transparent:!!o.tr,polygonOffset:!!o.po,polygonOffsetFactor:-(o.po||0),polygonOffsetUnits:-(o.po||0)});MATS.push(m);return m};
const VS=`varying vec3 vW,vN,vC;varying vec2 vU;
#ifdef TERR
attribute vec2 f;
#endif
void main(){vec4 p=vec4(position,1.);vec3 n=normal;vC=vec3(1.);vU=vec2(0.);
#ifdef TERR
vU=f;
#else
vU=uv;
#endif
#ifdef USE_INSTANCING
p=instanceMatrix*p;n=mat3(instanceMatrix)*n;
#endif
#ifdef USE_COLOR
vC=color;
#endif
#ifdef USE_INSTANCING_COLOR
vC*=instanceColor;
#endif
p=modelMatrix*p;vW=p.xyz;vN=mat3(modelMatrix)*n;gl_Position=projectionMatrix*viewMatrix*p;}`,VY='varying vec3 vW,vN,vC;varying vec2 vU;';
/* f.x = bosque, f.y = metros hasta el borde de la vía */
const mTer=mat('#define TERR\n'+VS,VY+`void main(){vec3 n=normalize(vN);float g=vn(vW.xz/5.)*.55+vn(vW.xz/1.3)*.45,y=vW.y+g*6.-3.;
 vec3 c=mix(vec3(.50,.58,.26),vec3(.84,.64,.27),smoothstep(.35,.7,vn(vW.xz/60.)));c=mix(c,vec3(.72,.36,.2),smoothstep(-.05,.22,vU.x)*.8);c*=.84+.30*step(.5,g);
 c=mix(c,vec3(.93,.80,.42),step(.80,vn(vW.xz*1.9))*.5*step(vU.x,.1));
 vec3 r=mix(vec3(.47,.40,.52),vec3(.70,.57,.57),step(.48,vn(vec2(vW.x+vW.z,vW.y*2.6)/7.)));c=mix(c,r,smoothstep(.84,.76,n.y+g*.07));c=mix(c,r,smoothstep(88.,112.,y));c=mix(c,vec3(1.,.93,.92),smoothstep(122.,132.,y)*smoothstep(.5,.65,n.y));
 c=mix(vec3(.95,.80,.55)*(.92+.12*step(.5,g)),c,smoothstep(1.1,2.2,vW.y+g*1.1));c=mix(vec3(.74,.50,.33)*(.86+.22*step(.5,g)),c,smoothstep(.6,3.6,vU.y+g*2.4));
 gl_FragColor=vec4(fog(lit(c,n,vW,(g-.5)*.16),vW),1.);}`,{re:RTer});
const mArb=mat(VS,VY+`void main(){vec3 n=normalize(vN);float g=vn(vW.xz*1.5+vW.y*1.3)*.6+vn(vW.xz*3.7-vW.y*3.1)*.4;gl_FragColor=vec4(fog(lit(vC*(.84+.32*step(.52,g)),n,vW,(g-.5)*.42),vW),1.);}`,{re:RArb});
const mObj=mat(VS,VY+`void main(){vec3 n=normalize(vN);float g=vn(vW.xz*2.3+vW.y*2.1);gl_FragColor=vec4(fog(lit(vC*(.94+.1*step(.5,g)),n,vW,.04),vW),1.);}`,{vc:true,side:T.DoubleSide,re:RObj});
const mPuf=mat(VS,VY+`void main(){vec3 n=normalize(vN);if(mod(floor(gl_FragCoord.x)+floor(gl_FragCoord.y),2.)<.5&&vn(vW.xz*4.+vW.y*3.)>.42)discard;gl_FragColor=vec4(fog(lit(vC,n,vW,.26),vW),1.);}`,{re:RPuf});
const mVia=mat(`varying vec3 vW,vN;varying vec3 q;attribute vec3 uv2;void main(){q=uv2;vW=position;vN=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`varying vec3 vW,vN;varying vec3 q;uniform float tp,uL;void main(){vec3 n=normalize(vN);float g=vn(vW.xz*1.6)*.6+vn(vW.xz*5.)*.4,a=abs(q.x);vec3 c;
 if(tp<.5){c=vec3(.40,.37,.47)*(.90+.16*step(.5,g));c*=1.-.10*step(abs(a-1.7),.45);c=mix(c,vec3(.98,.92,.80),step(abs(a-4.75),.10)*step(.22,g));c=mix(c,vec3(1.,.76,.32),step(a,.09)*step(fract(q.y/9.),.5));if(a>5.05)c=mix(vec3(.74,.50,.33),c,step(.62,g+(5.4-a)));
  if(q.y<4.)c=mix(vec3(.16,.13,.2),vec3(1.,.95,.84),mod(floor(q.x/1.1)+floor(q.y/1.),2.));}
 else if(tp>1.5){if(tp<2.5){c=vec3(.34,.32,.42)*(.92+.13*step(.5,g));c*=1.-.20*step(abs(abs(q.x-q.z)-.85),.55)*step(.25,g);float l=step(abs(a-7.12),.14);for(int k=0;k<4;k++){float y=q.y-(uL-9.-float(k)*8.+2.7),x=abs(q.x-(mod(float(k),2.)<.5?3.4:-3.4));l=max(l,step(x,1.4)*step(abs(y),.16));l=max(l,step(abs(x-1.4),.14)*step(y,0.)*step(-1.4,y));}c=mix(c,vec3(.98,.95,.88),l);if(q.y<1.9)c=mix(vec3(.16,.13,.2),vec3(1.,.95,.84),mod(floor(q.x/.95)+floor(q.y/.95),2.));}
  else if(tp<3.5){c=mix(vec3(.86,.72,.52),vec3(.74,.60,.43),step(.5,vn(vW.xz*2.6)*.5+g*.5));c*=1.-.12*step(.5,sin(q.z*5.+g*2.));if(q.z<.4&&g>.55)discard;}
  else{c=vec3(.50,.47,.55)*(.93+.12*step(.5,g));c=mix(c,vec3(.98,.95,.88),step(abs(q.x-.4),.1)+step(abs(q.x-8.5),.08)*step(fract(q.y/4.),.5));}}
 else{c=mix(vec3(.72,.47,.31),vec3(.60,.38,.27),step(abs(a-1.05),.42));c*=.88+.2*step(.5,g);c=mix(c,vec3(.55,.52,.26),step(a,.38)*step(.45,g));if(a>2.4&&g<.3+(a-2.4))discard;}
 gl_FragColor=vec4(fog(lit(c,n,vW,(g-.5)*.10),vW),1.);}`,{po:3,re:RVia,u:{uL:{value:1}}});
const mAgu=mat(`attribute float d;varying float vD;varying vec3 vW;void main(){vD=d;vec4 p=modelMatrix*vec4(position,1.);vW=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
 `varying float vD;varying vec3 vW;void main(){vec2 p=vW.xz;float t=uT;float a=vn(p/14.+t*.12),b=vn(p/vec2(5.,3.)-vec2(t*.35,t*.2)),e=vn(p/1.4+t*.6);vec3 c=mix(vec3(.18,.58,.62),vec3(.10,.27,.50),smoothstep(1.,9.,vD+a*3.));c=mix(c,vec3(.09,.17,.40),smoothstep(9.,26.,vD+a*8.));c*=.9+.22*step(.55,b);
 vec3 v=normalize(cameraPosition-vW);float l=length(cameraPosition-vW),fr=pow(1.-max(v.y,0.),4.);c=mix(c,haze(-v)*vec3(.95,.8,.9),fr*.55);vec3 n=normalize(vec3((b-.5)*.5+(e-.5)*.3,1.,(a-.5)*.3+(vn(p/2.+9.-t*.4)-.5)*.5));float s=max(dot(reflect(-v,n),uSun),0.);c=mix(c,vec3(1.,.90,.66),step(.968,s)*.9);
 float f=vD+(b-.5)*.8;c=mix(c,vec3(.97,.95,.92),max(step(f,.35),step(abs(f-1.1-sin(t*.7)*.2),.09)*step(.4,a))*step(l,700.));gl_FragColor=vec4(fog(c,vW),1.);}`,{re:RAgu});
const mCie=mat(`varying vec3 vP;void main(){vP=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`,
 `varying vec3 vP;float fb(vec2 p){return vn(p)*.5+vn(p*2.1+3.)*.27+vn(p*4.3+7.)*.15+vn(p*9.+1.)*.08;}
 void main(){vec3 d=normalize(vP);float y=max(d.y,0.),s=dot(d,uSun);vec3 c=mix(haze(d),vec3(.86,.58,.60),smoothstep(.0,.22,y));c=mix(c,vec3(.47,.38,.66),smoothstep(.14,.5,y));c=mix(c,vec3(.24,.24,.52),smoothstep(.45,1.,y));c=mix(c,vec3(1.,.80,.46),smoothstep(.90,1.,s)*.7);c=mix(c,vec3(1.,.95,.74),smoothstep(.9925,.9932,s));
 if(d.y>.015){vec2 p=d.xz/(d.y+.16)*1.5+uT*.004;float q=fb(p),q2=fb(p+uSun.xz*.13),m=smoothstep(.50,.56,q)*smoothstep(.015,.10,d.y);vec3 k=mix(vec3(.50,.40,.62),vec3(1.,.80,.66),smoothstep(-.02,.07,q-q2+.02));k=mix(k,vec3(.40,.33,.58),smoothstep(.62,.74,q));k=mix(k,vec3(1.,.90,.70),smoothstep(.86,1.,s)*.6);c=mix(c,k,m*.93);}
 gl_FragColor=vec4(c,1.);}`,{side:T.BackSide,dw:false,re:RCie});
const cielo=new T.Mesh(new T.SphereGeometry(100,24,16),mCie);cielo.frustumCulled=false;cielo.renderOrder=-1;esc.add(cielo);
/* coche: textura horneada + luz por bandas + brillo duro */
const mCar=(map,o={})=>mat(`varying vec3 vW,vN;varying vec2 vU;
#include <common>
#include <skinning_pars_vertex>
void main(){vU=uv;
#include <beginnormal_vertex>
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <begin_vertex>
#include <skinning_vertex>
vec4 p=modelMatrix*vec4(transformed,1.);vW=p.xyz;vN=mat3(modelMatrix)*objectNormal;gl_Position=projectionMatrix*viewMatrix*p;}`,
 `varying vec3 vW,vN;varying vec2 vU;uniform sampler2D tx;uniform float em,gl;void main(){vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;vec3 v=normalize(cameraPosition-vW),r=reflect(-v,n);float s=dot(r,uSun),o=som(vW,n);
 if(gl>.5){vec3 c=mix(vec3(.16,.15,.30),haze(r)*.95,step(.12,r.y)*(.35+.3*step(.5,vn(r.xz*5.))));c=mix(c,vec3(1.,.95,.8),step(.95,s)*(1.-o));gl_FragColor=vec4(c,.62);return;}
 vec3 t=texture2D(tx,vU).rgb;t=pow(t,vec3(.88));vec3 c=lit(t,n,vW,.13);c+=t*step(.35,r.y)*.10+vec3(1.,.9,.7)*(step(.955,s)*.45+step(.985,s)*.4)*(1.-o)*step(.12,dot(t,vec3(.4)));c=mix(c,max(t,vec3(.5))*vec3(1.25,1.15,1.),em);gl_FragColor=vec4(fog(c,vW),1.);}`,{re:RCar,u:{tx:{value:map},rm:{value:o.rm||null},em:{value:o.em||0},gl:{value:o.gl?1:0}},side:T.DoubleSide,tr:o.gl,dw:!o.gl});
/* postproceso: contornos, 13 niveles y tramado Bayer */
const pE=new T.Scene(),pC=new T.OrthographicCamera(-1,1,1,-1,0,1),mPos=new T.ShaderMaterial({uniforms:{c:{value:null},z:{value:null},px:{value:new T.Vector2()}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D c;uniform highp sampler2D z;uniform vec2 px;float L(vec2 o){float d=texture2D(z,u+o*px).r*2.-1.;return 2.*.22*4200./(4200.22-d*4199.78);}
 float B2(vec2 a){a=floor(a);return fract(a.x/2.+a.y*a.y*.75);}
 void main(){vec3 k=texture2D(c,u).rgb;float o=L(vec2(0)),e=max(L(vec2(1,0))+L(vec2(-1,0))-2.*o,L(vec2(0,1))+L(vec2(0,-1))-2.*o)/o;float w=smoothstep(.05,.10,e)*(1.-smoothstep(90.,320.,o));k=mix(k,k*vec3(.36,.28,.44),w);k=mix(vec3(dot(k,vec3(.3,.59,.11))),k,1.14);vec2 q=u-.5;k*=1.-dot(q,q)*.42;
 vec2 f=gl_FragCoord.xy;float by=B2(f*.5)*.25+B2(f);gl_FragColor=vec4(floor(clamp(k,0.,1.)*13.+by*.9+.05)/13.,1.);}`});pE.add(new T.Mesh(new T.PlaneGeometry(2,2),mPos));
const PX=[216,288,400],QL=[540,800,1200];
const pm=(f,u)=>new T.ShaderMaterial({uniforms:u,vertexShader:mPos.vertexShader,fragmentShader:f,depthTest:false,depthWrite:false}),pQ=pE.children[0],mRe=pm(PREAL,{c:{value:null},b:{value:null}}),mBl=pm(BLO,{c:{value:null},d:{value:new T.Vector2()},um:{value:0}});let b1,b2;
function brillo(){const p=(o,d,x,y,um)=>{mBl.uniforms.c.value=o;mBl.uniforms.d.value.set(x,y);mBl.uniforms.um.value=um;R.setRenderTarget(d);R.render(pE,pC)};pQ.material=mBl;p(rt.texture,b1,1/b1.width,0,1.25);p(b1.texture,b2,0,1/b1.height,0);p(b2.texture,b1,2.6/b1.width,0,0);p(b1.texture,b2,0,2.6/b1.height,0)}
function tam(){const w=VW()||800,h=VH()||400,re=S.est,k=re?min(QL[S.cal]/min(w,h),devicePixelRatio||1):PX[S.px]/min(w,h),mx=re?2400:1000;W=max(2,Math.round(w*k));H=max(2,Math.round(h*k));if(max(W,H)>mx){const q=mx/max(W,H);W=floor(W*q);H=floor(H*q)}
 R.setPixelRatio(1);R.setSize(W,H,false);rt?.depthTexture?.dispose();rt?.dispose();b1?.dispose();b2?.dispose();b1=b2=null;$('c').style.imageRendering=re?'auto':'';
 if(re){rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:S.cal?4:2});const o={type:T.HalfFloatType,depthBuffer:false};b1=new T.WebGLRenderTarget(W>>2,H>>2,o);b2=b1.clone();mRe.uniforms.c.value=rt.texture;mRe.uniforms.b.value=b2.texture}
 else rt=new T.WebGLRenderTarget(W,H,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthTexture:new T.DepthTexture(W,H,T.UnsignedIntType)});mPos.uniforms.c.value=rt.texture;mPos.uniforms.z.value=rt.depthTexture;mPos.uniforms.px.value.set(1/W,1/H);cam.aspect=W/H;fovB=cam.fov=W<H?74:58;cam.updateProjectionMatrix()}
addEventListener('encaja',tam);tam();

/* ---------- Geometrías ---------- */
const teje=(p,n,c)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));if(n)g.setAttribute('normal',new T.Float32BufferAttribute(n,3));if(c)g.setAttribute('color',new T.Float32BufferAttribute(c,3));if(!n)g.computeVertexNormals();return g};
const blob=(d,j)=>{const g=new T.IcosahedronGeometry(1,d),p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const v=V().fromBufferAttribute(p,i).normalize();n.setXYZ(i,v.x,v.y,v.z);const k=1+j*(noise(v.x*1.7+3,v.y*1.7+v.z*2.1)*.8);p.setXYZ(i,v.x*k,v.y*k,v.z*k)}return g};
const gB2=blob(2,.35),gB1=blob(1,.3),gB0=blob(0,0),gTr=new T.CylinderGeometry(.16,.26,1,6,1,true).translate(0,.5,0),gRoc=new T.IcosahedronGeometry(1,1);
function pieza(){const p=[],c=[];return{caja(x,y,z,a,b,d,col,ry=0){const g=new T.BoxGeometry(a,b,d).toNonIndexed();g.rotateY(ry);g.translate(x,y,z);this.mete(g,col)},mete(g,col){if(g.index)g=g.toNonIndexed();const k=new T.Color(col);p.push(...g.attributes.position.array);for(let i=0;i<g.attributes.position.count;i++)c.push(k.r,k.g,k.b)},geo:()=>teje(p,null,c)}}
const PAL=['#c9302c','#e2502b','#ee7a2c','#f3a531','#e8bf45','#a8323f','#b9a13c','#d9622a'].map(c=>new T.Color(c)),CTR=new T.Color('#5d3f45'),CRO=['#8d7f92','#a08a90','#756880'].map(c=>new T.Color(c));
/* copas de hojas: tarjetas con textura recortada. Su uv va de 4 a 5 para distinguirlas del resto */
{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),r=dado(991);x.fillStyle='#000';x.fillRect(0,0,256,256);for(let i=0;i<150;i++){const a=r()*2*PI,d=sqrt(r())*102,g=floor(70+i/150*150+r()*35);x.save();x.translate(128+cos(a)*d,128+sin(a)*d);x.rotate(r()*7);x.fillStyle=`rgb(255,${g},0)`;x.beginPath();const l=11+r()*9,w=l*.46;x.moveTo(-l,0);x.quadraticCurveTo(-l*.2,-w*1.5,l,0);x.quadraticCurveTo(-l*.2,w*1.5,-l,0);x.fill();x.restore()}const t=new T.CanvasTexture(c);t.colorSpace=T.NoColorSpace;t.anisotropy=4;U.uHo.value=t}
const copa=(n,ta,sem)=>{const r=dado(sem),p=[],no=[],uv=[],I=[],a=V(),b=V(),c=V(),o=V(),q=V();for(let i=0;i<n;i++){const z=1-2*(i+.5)/n,f=i*2.39996,s=sqrt(1-z*z);c.set(cos(f)*s,z,sin(f)*s);const k=(.55+.40*r())*(1+.35*noise(c.x*1.7+3,c.y*1.7+c.z*2.1)*.8);o.copy(c).add(q.set(r()-.5,r()-.5,r()-.5).multiplyScalar(1.5)).normalize();a.set(r()-.5,r()-.5,r()-.5).cross(o).normalize();b.crossVectors(o,a);const e=ta*(.75+r()*.5);for(const[u,v]of[[-1,-1],[1,-1],[1,1],[-1,1]]){q.copy(c).multiplyScalar(k).addScaledVector(a,u*e).addScaledVector(b,v*e);p.push(q.x,q.y,q.z);q.normalize().multiplyScalar(.75).addScaledVector(c,.35).normalize();no.push(q.x,q.y,q.z);uv.push(4.5+u*.49,4.5+v*.49)}const j=i*4;I.push(j,j+1,j+2,j,j+2,j+3)}const g=teje(p,no);g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(I);return g};
const gH2=copa(150,.27,5),gH1=copa(56,.42,6),gH0=copa(15,.68,7),LOD=[[gB2,gB1,gB0],[gH2,gH1,gH0]];
const M4=new T.Matrix4(),Q=new T.Quaternion(),E=new T.Euler();

/* ---------- Mundo por trozos ---------- */
const CS=96,SG=CS/D,RAD=movil?4:5,trozos=new Map(),N1=SG+1,ix=[];for(let j=0;j<SG;j++)for(let i=0;i<SG;i++){const a=j*N1+i;ix.push(a,a+N1,a+1,a+1,a+N1,a+N1+1)}const IX=new T.BufferAttribute(new Uint16Array(ix),1);
const ARB=new Map();   // troncos por casilla de 16 m para los choques
function crea(cx,cz){
 const ox=cx*CS,oz=cz*CS,i0=cx*SG,j0=cz*SG,pos=new Float32Array(N1*N1*3),nor=new Float32Array(N1*N1*3),f=new Float32Array(N1*N1*2),d=new Float32Array(N1*N1);let lo=1e9,hi=-1e9;
 for(let j=0;j<N1;j++)for(let i=0;i<N1;i++){const k=j*N1+i,h=gh(i0+i,j0+j),nx=gh(i0+i-1,j0+j)-gh(i0+i+1,j0+j),nz=gh(i0+i,j0+j-1)-gh(i0+i,j0+j+1),l=hypot(nx,2*D,nz);pos[k*3]=i*D;pos[k*3+1]=h;pos[k*3+2]=j*D;nor[k*3]=nx/l;nor[k*3+1]=2*D/l;nor[k*3+2]=nz/l;f[k*2]=bosque(ox+i*D,oz+j*D);f[k*2+1]=min(60,enVia(ox+i*D,oz+j*D).m);d[k]=-h;lo=min(lo,h);hi=max(hi,h)}
 const grp=new T.Group();grp.position.set(ox,0,oz);const g=new T.BufferGeometry();g.setIndex(IX);g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(nor,3));g.setAttribute('f',new T.BufferAttribute(f,2));g.boundingSphere=new T.Sphere(V(CS/2,(lo+hi)/2,CS/2),hypot(CS*.72,(hi-lo)/2+2));grp.add(new T.Mesh(g,mTer));const geos=[g],ins=[],cas=[];
 if(lo<1){const w=new T.BufferGeometry(),wp=pos.slice();for(let k=1;k<wp.length;k+=3)wp[k]=0;w.setIndex(IX);w.setAttribute('position',new T.BufferAttribute(wp,3));w.setAttribute('d',new T.BufferAttribute(d,1));w.boundingSphere=new T.Sphere(V(CS/2,0,CS/2),CS*.72);grp.add(new T.Mesh(w,mAgu));geos.push(w)}
 const r=dado((cx*73856093)^(cz*19349663)),ar=[],ma=[],ro=[];
 for(let n=0;n<64;n++){const x=r()*CS,z=r()*CS,X=ox+x,Z=oz+z,a=r(),b=r(),k=r(),fo=bosque(X,Z);if((fo<-.05&&a>.12)||enVia(X,Z).m<4.5||limpio(X,Z)||LLA.some(l=>hypot(X-l.x,Z-l.z)<l.r+2))continue;const y=suelo(X,Z);if(y<1.8||y>92+fo*20||abs(suelo(X+2,Z)-y)+abs(suelo(X,Z+2)-y)>2.4)continue;
  if(k<.52){const s=1.7+b*1.9,al=1.5+a*2.4,c=PAL[clamp(floor(noise(X/75,Z/75+40)*5+3+b*2.6),0,7)];ar.push([x,y,z,s,al,c]);const q=floor(X/16)*8192+floor(Z/16);let l=ARB.get(q);if(!l)ARB.set(q,l=[]);l.push({x:X,z:Z,r:.34,y});cas.push(q)}else if(k<.86)ma.push([x,y,z,.35+b*.75,PAL[clamp(floor(noise(X/40,Z/40+9)*5+4+b*2),0,7)]]);else ro.push([x,y,z,.3+b*b*1.3,CRO[floor(a*2.99)]])}
 const mete=(geo,m,L,fn)=>{if(!L.length)return null;const o=new T.InstancedMesh(geo,m,L.length);L.forEach((q,i)=>{fn(q);o.setMatrixAt(i,M4);o.setColorAt(i,q.at(-1))});o.computeBoundingSphere();o.layers.enable(1);grp.add(o);ins.push(o);return o};
 const cop=mete(gB1,mArb,ar,q=>M4.makeScale(q[3],q[3]*.86,q[3]).setPosition(q[0],q[1]+q[4]+q[3]*.55,q[2]));if(cop){const o=new T.InstancedMesh(gTr,mArb,ar.length);ar.forEach((q,i)=>{M4.makeScale(1.1,q[4]+q[3]*.4,1.1).setPosition(q[0],q[1]-.2,q[2]);o.setMatrixAt(i,M4);o.setColorAt(i,CTR)});o.computeBoundingSphere();o.layers.enable(1);grp.add(o);ins.push(o)}
 const mat2=mete(gB1,mArb,ma,q=>M4.makeScale(q[3]*1.2,q[3]*.8,q[3]*1.2).setPosition(q[0],q[1]+q[3]*.35,q[2]));mete(gRoc,mArb,ro,q=>M4.makeScale(q[3]*1.2,q[3]*.75,q[3]).setPosition(q[0],q[1]+q[3]*.2,q[2]));
 grp.traverse(o=>{o.updateMatrix();o.matrixAutoUpdate=false});esc.add(grp);return{grp,geos,ins,cop,mat2,cas,cx,cz}}
function tira(c){esc.remove(c.grp);c.geos.forEach(g=>g.dispose());c.ins.forEach(o=>o.dispose());c.cas.forEach(q=>ARB.delete(q))}
function carga(p,n){const px=floor(p.x/CS),pz=floor(p.z/CS),f=[];for(let j=-RAD;j<=RAD;j++)for(let i=-RAD;i<=RAD;i++){const d=i*i+j*j;if(d>RAD*RAD+1)continue;const k=(px+i)+','+(pz+j);if(!trozos.has(k))f.push([d,px+i,pz+j,k])}
 f.sort((a,b)=>a[0]-b[0]);for(const q of f.slice(0,n))trozos.set(q[3],crea(q[1],q[2]));for(const[k,c]of trozos){const d=hypot((c.cx+.5)*CS-p.x,(c.cz+.5)*CS-p.z);if(d>(RAD+1.8)*CS){tira(c);trozos.delete(k)}else{const L=LOD[S.est],g=d<110?L[0]:d<260?L[1]:L[2];if(c.cop)c.cop.geometry=g;if(c.mat2)c.mat2.geometry=S.est?(d<110?L[1]:L[2]):gB1}}return f.length}
/* fondo: una rejilla grande y basta que sigue al coche, hundida donde ya hay detalle */
const FN=130,FD=24,fP=new Float32Array((FN+1)**2*3),fNo=new Float32Array((FN+1)**2*3),fF=new Float32Array((FN+1)**2*2),fA=new Float32Array((FN+1)**2*3),fDd=new Float32Array((FN+1)**2),fI=[];for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const a=j*(FN+1)+i;fI.push(a,a+FN+1,a+1,a+1,a+FN+1,a+FN+2)}
const gF=new T.BufferGeometry();gF.setIndex(fI);gF.setAttribute('position',new T.BufferAttribute(fP,3));gF.setAttribute('normal',new T.BufferAttribute(fNo,3));gF.setAttribute('f',new T.BufferAttribute(fF,2));const gFA=new T.BufferGeometry();gFA.setIndex(gF.index);gFA.setAttribute('position',new T.BufferAttribute(fA,3));gFA.setAttribute('d',new T.BufferAttribute(fDd,1));
const lej=new T.Mesh(gF,mTer),lejA=new T.Mesh(gFA,mAgu);lej.frustumCulled=lejA.frustumCulled=false;esc.add(lej,lejA);const NL=movil?1500:2600,lejB=new T.InstancedMesh(gB0,mArb,NL);lejB.frustumCulled=false;for(let i=0;i<NL;i++)lejB.setColorAt(i,PAL[0]);esc.add(lejB);let foX=1e9,foZ=1e9;const FH=new Map();
function fondo(p,ya){const S2=96,x=Math.round(p.x/S2)*S2,z=Math.round(p.z/S2)*S2;if(!ya&&hypot(x-foX,z-foZ)<S2*1.4)return;foX=x;foZ=z;const n=FN+1,h=new Float32Array(n*n);if(FH.size>70000)FH.clear();for(let j=0;j<n;j++)for(let i=0;i<n;i++){const X=x+(i-FN/2)*FD,Z=z+(j-FN/2)*FD,k=(X/FD+30000)*65536+Z/FD+30000;let v=FH.get(k);if(v===undefined)FH.set(k,v=alt0(X,Z));h[j*n+i]=v}
 const rr=(RAD-.9)*CS;let b=0;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=j*n+i,X=x+(i-FN/2)*FD,Z=z+(j-FN/2)*FD,v=h[k],de=hypot(X-x,Z-z),hu=de<rr?16:1.2;fP[k*3]=fA[k*3]=X;fP[k*3+1]=v-hu;fP[k*3+2]=fA[k*3+2]=Z;fA[k*3+1]=de<rr?-14:-.15;fDd[k]=-v;const nx=h[k-(i?1:0)]-h[k+(i<FN?1:0)],nz=h[k-(j?n:0)]-h[k+(j<FN?n:0)],l=hypot(nx,2*FD,nz);fNo[k*3]=nx/l;fNo[k*3+1]=2*FD/l;fNo[k*3+2]=nz/l;const bo=fF[k*2]=bosque(X,Z);fF[k*2+1]=60;
  if(b<NL&&de>rr+30&&de<1300&&bo>.02&&v>2&&v<95){const r=dado((X*7349)^(Z*9151));for(let q=0;q<2&&b<NL;q++){const ax=X+(r()-.5)*22,az=Z+(r()-.5)*22,s=4+r()*4.5;if(r()>.62+min(.3,bo*.4)||limpio(ax,az))continue;M4.makeScale(s,s*.8,s).setPosition(ax,v+s*.3-1,az);lejB.setMatrixAt(b,M4);lejB.setColorAt(b,PAL[clamp(floor(noise(ax/75,az/75+40)*5+3+r()*2.6),0,7)]);b++}}}
 lejB.count=b;lejB.instanceMatrix.needsUpdate=lejB.instanceColor.needsUpdate=true;for(const a of[fP,fNo,fF])0;for(const k of['position','normal','f'])gF.attributes[k].needsUpdate=true;gFA.attributes.position.needsUpdate=gFA.attributes.d.needsUpdate=true}
/* hierba: una alfombra de matas que se recoloca alrededor del coche */
const HN=movil?72:148,HD=movil?.62:.42,hP=new Float32Array(HN*HN*4),hZ=new Float32Array(HN*HN),hI=new Int32Array(HN*HN*2).fill(1e8),gHi=new T.InstancedBufferGeometry();{const p=[],r=dado(17);for(let i=0;i<9;i++){const a=r()*7,d=r()*.24,x=cos(a)*d,z=sin(a)*d,h=.16+r()*.15,b=r()*7,w=.013,l=.05+r()*.10;p.push(x-cos(b)*w,0,z-sin(b)*w,x+cos(b)*w,0,z+sin(b)*w,x-sin(b)*l,h,z+cos(b)*l)}gHi.setAttribute('position',new T.Float32BufferAttribute(p,3));gHi.setAttribute('pt',new T.InstancedBufferAttribute(hP,4).setUsage(T.DynamicDrawUsage));gHi.setAttribute('tn',new T.InstancedBufferAttribute(new Float32Array(HN*HN).map(()=>r()),1));gHi.setAttribute('tz',new T.InstancedBufferAttribute(hZ,1).setUsage(T.DynamicDrawUsage));gHi.instanceCount=HN*HN}
const mHi=mat(VHie,'void main(){discard;}',{re:RHie,side:T.DoubleSide}),hie=new T.Mesh(gHi,mHi);hie.frustumCulled=false;hie.visible=false;esc.add(hie);let hcx=1e9,hcz=1e9;
function hierba(x,z){const a=floor(x/HD),b=floor(z/HD);if(abs(a-hcx)<2&&abs(b-hcz)<2)return;hcx=a;hcz=b;let ca=false;const h=HN/2;for(let j=0;j<HN;j++)for(let i=0;i<HN;i++){const k=j*HN+i,u=a-h+(((i-a+h)%HN)+HN)%HN,v=b-h+(((j-b+h)%HN)+HN)%HN;if(hI[k*2]===u&&hI[k*2+1]===v)continue;hI[k*2]=u;hI[k*2+1]=v;ca=true;const s1=((u*7349)^(v*9151))>>>0,r1=(s1%997)/997,r2=(s1%613)/613,X=(u+r1)*HD,Z=(v+r2)*HD,y=suelo(X,Z),pe=abs(suelo(X+1.5,Z)-y)+abs(suelo(X,Z+1.5)-y),fo=bosque(X,Z);let e=(.55+(s1%389)/389*.85)*(1-.6*ss(-.05,.25,fo))*ss(-.95,-.35,noise(X/9,Z/9));if(y<2.2||y>95||pe>1.8||enVia(X,Z).m<1.6||zona(X,Z))e=0;hP[k*4]=X;hP[k*4+1]=y-.02;hP[k*4+2]=Z;hP[k*4+3]=e;hZ[k]=ss(-.35,.45,noise(X/23,Z/23+60))}if(ca)gHi.attributes.tz.needsUpdate=true;if(ca)gHi.attributes.pt.needsUpdate=true}
/* calzada */
for(const v of VIAS){if(v.tipo===2)continue;const p=[],n=[],u=[],I=[],an=v.tipo?[-3.4,-2.2,-1,1,2.2,3.4]:[-5.5,-4.2,-2.8,-1.4,0,1.4,2.8,4.2,5.5],m=an.length,N=v.cer?v.n+1:v.n;for(let i=0;i<N;i++){const k=i%v.n,q=v.p[k],t=v.t[k];for(const a of an){const x=q.x+t.z*a,z=q.z-t.x*a,e=1.5,nx=suelo(x-e,z)-suelo(x+e,z),nz=suelo(x,z-e)-suelo(x,z+e),l=hypot(nx,2*e,nz);p.push(x,suelo(x,z)+(v.tipo?.03:.05),z);n.push(nx/l,2*e/l,nz/l);u.push(a,i*4+(v.cer?0:20),0)}}
 for(let i=0;i<N-1;i++)for(let j=0;j<m-1;j++){const a=i*m+j;I.push(a,a+1,a+m,a+1,a+m+1,a+m)}const g=teje(p,n);g.setAttribute('uv2',new T.Float32BufferAttribute(u,3));g.setIndex(I);const mm=mVia.clone();MATS.push(mm);Object.assign(mm.uniforms,U);mm.uniforms.tp={value:v.tipo};mm.side=T.DoubleSide;const o=new T.Mesh(g,mm);esc.add(o)}
/* ---------- Obstáculos y edificios ---------- */
const OBS=[],CAJ=[],CR=[],CP=[];const px=(l,x,z)=>[l.x+x*cos(l.a)+z*sin(l.a),l.z-x*sin(l.a)+z*cos(l.a)],loc=(o,x,z)=>{const dx=x-o.x,dz=z-o.z;return[dx*o.c-dz*o.s,dx*o.s+dz*o.c]};
const pon=g=>{const o=new T.Mesh(g,mObj);o.layers.enable(1);esc.add(o);return o};
function tronco(l,x,z,r,an,sub,col){const[X,Z]=px(l,x,z),y=suelo(X,Z)+sub,b=pieza();b.mete(new T.CylinderGeometry(r,r,an,12).rotateZ(PI/2),col);b.mete(new T.CylinderGeometry(r*.7,r*.7,an+.02,10).rotateZ(PI/2),'#f0d9a8');const o=pon(b.geo());o.position.set(X,y,Z);o.rotation.y=l.a;OBS.push({x:X,z:Z,c:cos(l.a),s:sin(l.a),r:an/2+r,h:(a,b)=>abs(a)<an/2&&abs(b)<r?y+sqrt(r*r-b*b):-99})}
function roca(l,x,z,a,b,c){const[X,Z]=px(l,x,z),y=suelo(X,Z)-.05,q=pieza();q.mete(new T.IcosahedronGeometry(1,2).scale(a,b,c),['#8d7f92','#a08a90','#756880'][floor(abs(X*7))%3]);const o=pon(q.geo());o.position.set(X,y,Z);OBS.push({x:X,z:Z,c:1,s:0,r:max(a,c),h:(u,v)=>{const k=1-(u/a)**2-(v/c)**2;return k>0?y+b*sqrt(k):-99}})}
function rampa(l,x,z,an,la,h0,h1,col,yb){const[X,Z]=px(l,x,z),y=yb??suelo(X,Z),w=an/2,q=la/2,v=[[-w,-1.5,-q],[w,-1.5,-q],[w,h0,-q],[-w,h0,-q],[-w,-1.5,q],[w,-1.5,q],[w,h1,q],[-w,h1,q]],P=[],C=[],c1=new T.Color(col),c2=new T.Color('#fff1d6');for(const f of[[0,3,2,1],[4,5,6,7],[3,7,6,2],[0,4,7,3],[1,2,6,5]])for(const k of[0,1,2,0,2,3]){P.push(...v[f[k]]);const c=f[0]===3?c2:c1;C.push(c.r,c.g,c.b)}
 const o=pon(teje(P,null,C));o.position.set(X,y,Z);o.rotation.y=l.a;OBS.push({x:X,z:Z,c:cos(l.a),s:sin(l.a),r:hypot(w,q),h:(a,b)=>abs(a)<w&&abs(b)<q?y+h0+(h1-h0)*(b+q)/la:-99})}
{const l=PAR,r=dado(77);for(let i=0;i<9;i++)tronco(l,-16+(i%2?.95:-.95),-26+i*1.75,.62,1.5,-.32,i%2?'#e2472f':'#fff1d6');for(let i=0;i<5;i++)tronco(l,-16,-4+i*2.6,.34+.05*(i%3),6.4,-.1,'#8a5a42');for(let i=0;i<30;i++)roca(l,-16+(r()-.5)*7.5,14+r()*14,.6+r()*.75,.2+r()*.3,.6+r()*.75);
 const y=suelo(...px(l,6,0));rampa(l,6,-10,5,7,0,1.6,'#e2472f',y);rampa(l,6,6,6,7,1.3,0,'#e2472f',y);const y2=suelo(...px(l,22,0));for(let i=0;i<5;i++)rampa(l,22,-14+i*1.3,5,1.3,.27*(i+1),.27*(i+1),i%2?'#ffc04d':'#7f6a9a',y2);rampa(l,22,-3.65,5,8,1.35,0,'#ffc04d',y2)}
const casaR=(w,d,h,s)=>{const b=pieza(),V1='#1c2a40',M=['#d9ccb4','#cbb799','#c9bdb0'][floor(s*2.99)],ma='#5b4433',te=['#8a4a35','#6e4a3c','#94563a'][floor(s*7)%3],pi='#8b8379';
 b.caja(0,h/2-.6,0,w,h+1.2,d,M);b.caja(0,-.05,0,w+.16,.9,d+.16,pi);for(const x of[-1,1])for(const z of[-1,1])for(let k=0;k<6;k++)b.caja(x*(w/2-.13),.62+k*.38,z*(d/2-.13),k%2?.44:.32,.34,k%2?.32:.44,pi);
 // tejado a dos aguas con hiladas de teja y aleros
 const H=1.75,al=.55,L=hypot(w/2+al,H*(1+al/(w/2))),an=atan2(H,w/2),n=12;for(const x of[-1,1])for(let k=0;k<n;k++){const t=(k+.5)/n,g=new T.BoxGeometry(L/n*1.18,.09,d+al*2);g.rotateZ(-x*(an-.07));g.translate(x*(w/2+al)*t,h+H*(1-t*(1+al/(w/2)))+.10,0);const c=new T.Color(te).multiplyScalar(.86+.24*((k*37%11)/11));b.mete(g,c)}
 b.caja(0,h+H+.12,0,.30,.16,d+al*2+.04,te);for(const z of[-1,1]){const g=teje([-w/2,h,z*d/2,w/2,h,z*d/2,0,h+H,z*d/2]);b.mete(g,M);for(const x of[-1,1]){const q=new T.BoxGeometry(L,.16,.07);q.rotateZ(-x*an);q.translate(x*(w/2+al)/2,h+H*(1-(1+al/(w/2))/2)-.02,z*(d/2+al-.03));b.mete(q,ma)}}
 b.caja(w*.22,h+1.45,d*.2,.62,1.9,.62,pi);b.caja(w*.22,h+2.42,d*.2,.78,.12,.78,te);
 const ven=(x,y,z,ry)=>{const p=(ox,oy,oz,a1,b1,c1,co)=>{const g=new T.BoxGeometry(a1,b1,c1);g.translate(ox,oy,oz);g.rotateY(ry);g.translate(x,y,z);b.mete(g,co)};p(0,0,.01,.86,1.1,.05,V1);for(const s1 of[-1,1]){p(s1*.45,0,.05,.08,1.22,.10,ma);p(0,s1*.58,.05,.98,.08,.10,ma);p(s1*.72,0,.05,.44,1.18,.05,s>.5?'#4d6256':'#5a4638')}p(0,0,.05,.05,1.1,.07,ma);p(0,.1,.05,.86,.05,.07,ma);p(0,-.66,.10,1.1,.08,.22,pi)};
 for(const x of[-1,1]){ven(x*w*.31,1.6,d/2,0);ven(x*w*.31,1.6,-d/2,PI);ven(w/2,1.6,x*d*.25,PI/2);ven(-w/2,1.6,x*d*.25,-PI/2)}
 b.caja(0,1.02,d/2+.03,1,2.05,.08,'#4a3326');for(const x of[-1,1])b.caja(x*.56,1.06,d/2+.05,.12,2.2,.14,ma);b.caja(0,2.16,d/2+.05,1.24,.14,.14,ma);for(const x of[-.25,0,.25])b.caja(x,1.02,d/2+.075,.03,1.95,.02,'#33231a');b.caja(0,.02,d/2+.45,1.5,.24,.8,pi);b.caja(.36,1.05,d/2+.11,.06,.12,.06,'#b9b2a4');return b.geo()};
const casa=(X,Z,a,s)=>{const b=pieza(),y=suelo(X,Z),w=5+s*2,d=6+s*3,h=2.7,M=['#f0d9b8','#e6c39a','#d8b7b0'][floor(s*2.99)],Te=['#a8323f','#7a4a6a','#c9502c'][floor(s*7)%3];b.caja(0,h/2-.6,0,w,h+1.2,d,M);b.caja(0,.05,0,w+.3,.5,d+.3,'#756880');const f=new T.CylinderGeometry(.01,w*.74,2.1,4,1).rotateY(PI/4).scale(1,1,(d+1)/(w*1.0466));f.translate(0,h+1,0);b.mete(f,Te);b.caja(w*.22,h+1.5,d*.2,.6,1.6,.6,'#756880');b.caja(0,.95,d/2+.03,1,1.95,.08,'#5a3b4a');for(const x of[-1,1]){b.caja(x*w*.32,1.55,d/2+.03,.9,.9,.08,'#ffc04d');b.caja(w/2+.03,1.55,x*d*.25,.08,.9,1,'#ffc04d');b.caja(-w/2-.03,1.55,x*d*.25,.08,.9,1,'#5b6f9a')}
 const o=pon(b.geo());o.position.set(X,y,Z);o.rotation.y=a;CP.push(o);{const o=pon(casaR(w,d,h,s));o.position.set(X,y,Z);o.rotation.y=a;CR.push(o)}CAJ.push({x:X,z:Z,c:cos(a),s:sin(a),hx:w/2,hz:d/2,y:y+h})};
LLA.slice(1).forEach((l,k)=>{const r=dado(311+k*97);for(let i=0;i<6;i++){const a=i/6*2*PI+.4;casa(l.x+cos(a)*l.r*.62,l.z+sin(a)*l.r*.62,-a+PI/2+PI,r())}const b=pieza();b.mete(new T.CylinderGeometry(1.6,1.8,.9,12).translate(0,.45,0),'#8d7f92');b.mete(new T.CylinderGeometry(1.35,1.35,.1,12).translate(0,.86,0),'#2f9aa3');b.caja(0,1.6,0,.3,1.9,.3,'#8d7f92');const o=pon(b.geo());o.position.set(l.x,suelo(l.x,l.z),l.z);CAJ.push({x:l.x,z:l.z,c:1,s:0,hx:1.5,hz:1.5,y:99})});
{const N=anillo.n;for(const k of[.16,.33,.51,.66,.90]){const i=Math.round(N*k),t=anillo.t[i],a=atan2(t.x,t.z),[x,z]=cruce(i,9.5);rampa({x,z,a},0,0,4.5,8,0,1.7,'#e2472f',suelo(x,z)-.1)}
 const p=anillo.p[0],t=anillo.t[0],b=pieza();for(const s of[-1,1]){b.caja(s*7.2,2.8,0,.5,7,.5,'#fff1d6');b.caja(s*7.2,.3,0,1.1,1.4,1.1,'#e2472f')}for(let i=0;i<16;i++)for(let j=0;j<2;j++)b.caja(-6.9+i*.92,5.4+j*.6,0,.92,.6,.4,(i+j)%2?'#fff1d6':'#2a1d45');const o=pon(b.geo());o.position.set(p.x,suelo(p.x,p.z),p.z);o.rotation.y=atan2(t.x,t.z);for(const s of[-1,1]){const[x,z]=cruce(0,s*7.2);CAJ.push({x,z,c:1,s:0,hx:.35,hz:.35,y:99})}
 // balizas en curvas
 const L=[];for(let i=0;i<N;i+=5){const u=anillo.t[i],w=anillo.t[(i+9)%N],c=u.x*w.z-u.z*w.x;if(abs(c)>.20)L.push([...cruce(i,c>0?-7.2:7.2),atan2(u.x,u.z)])}const g=pieza();g.caja(0,.45,0,.16,1.1,.10,'#fff1d6');g.caja(0,.78,0,.18,.22,.12,'#e2472f');const im=new T.InstancedMesh(g.geo(),mObj,L.length);L.forEach((q,i)=>im.setMatrixAt(i,M4.makeRotationY(q[2]).setPosition(q[0],suelo(q[0],q[1]),q[1])));im.frustumCulled=false;im.layers.enable(1);esc.add(im)}
/*ESCENARIO*/
let OBSc=[],CAJc=[];const cerca=p=>{OBSc=OBS.filter(o=>hypot(o.x-p.x,o.z-p.z)<o.r+8);CAJc=CAJ.filter(o=>hypot(o.x-p.x,o.z-p.z)<20)};
function altura(x,z){let h=suelo(x,z);for(const o of OBSc){const a=(x-o.x)*o.c-(z-o.z)*o.s,b=(x-o.x)*o.s+(z-o.z)*o.c,y=o.h(a,b);if(y>h)h=y}return h}
/* ---------- Globos ---------- */
const GL=[];{const r=dado(4242),N=anillo.n;for(let i=0;i<40;i++){let x,z;if(i<16)[x,z]=cruce(Math.round(N*(i+.5)/16),(r()-.5)*7);else if(i<24){const v=VIAS[1+i%2],q=v.p[floor(r()*(v.n-30))+15];x=q.x;z=q.z}else for(let k=0;k<60;k++){const a=r()*2*PI,d=120+r()*620;x=cos(a)*d;z=sin(a)*d;const y=suelo(x,z);if(y>3&&y<70&&abs(suelo(x+4,z)-y)+abs(suelo(x,z+4)-y)<2.4&&bosque(x,z)<-.05)break}GL.push({x,z,y:suelo(x,z),i})}}
const gG=(()=>{const b=pieza();b.mete(new T.IcosahedronGeometry(.62,2).scale(1,1.15,1).translate(0,1.75,0),'#fff1d6');b.mete(new T.ConeGeometry(.12,.2,6).translate(0,1,0),'#fff1d6');b.caja(0,.45,0,.03,1,.03,'#2a1d45');return b.geo()})(),mG=new T.InstancedMesh(gG,mObj.clone(),40);Object.assign(mG.material.uniforms,U);MATS.push(mG.material);mG.frustumCulled=false;mG.layers.enable(1);GL.forEach((g,i)=>mG.setColorAt(i,new T.Color(['#e2472f','#ffc04d','#4fb6c9'][i%3])));esc.add(mG);
function globos(){GL.forEach((g,i)=>{const s=S.glo.includes(i)?0:1.25;M4.makeScale(s,s,s).setPosition(g.x,g.y+.12*sin(U.uT.value*1.6+i),g.z);mG.setMatrixAt(i,M4)});mG.instanceMatrix.needsUpdate=true}

/* ---------- Física ---------- */
const CAR={on:false,fase:0,cd:0,t:0,riv:[],s:0,o:0,k:0,pos:1,vu:1}; // carrera: ver carrera.js
let Rr,MASA,Iv,CG,K,C,REC,BAJ,CHOQ,WH;
function datos(){Rr=CO.R;MASA=CO.masa;Iv=V(...CO.I);CG=V(...CO.cg);K=CO.K;C=CO.C;REC=CO.rec;BAJ=CO.baj;CHOQ=CO.choq.flatMap(a=>a[0]?[V(...a),V(-a[0],a[1],a[2])]:[V(...a)]);WH=[['FL',1,0],['FR',-1,0],['RL',1,1],['RR',-1,1]].map(([n,s,t])=>({n,x:s*CO.W[t][0],z:CO.W[t][1],c:0,cv:0,w:0,g:0,des:0,a:0,as:0}))}datos();
const B={p:V(),q:new T.Quaternion(),v:V(),w:V()},ent={gas:0,fre:0,gir:0,man:0},est={dir:0};
const t1=V(),t2=V(),t3=V(),F=V(),TQ=V(),up=V(0,1,0),ade=V(0,0,1),izq=V(1,0,0),r=V(),pc=V(),vc=V(),fz=V(),fd=V(),ld=V(),t4=new T.Quaternion();
const punto=(l,o)=>o.copy(l).sub(CG).applyQuaternion(B.q).add(B.p),velEn=(r,o)=>o.copy(B.w).cross(r).add(B.v);function aplica(f,r){F.add(f);TQ.add(t3.copy(r).cross(f))}
function coloca(x,z,yaw=0){B.q.setFromAxisAngle(EY,yaw);cerca({x,z});const c=cos(yaw)*1.4,s=sin(yaw)*1.4;B.p.set(x,max(altura(x,z),altura(x+s,z+c),altura(x-s,z-c),.3)+CG.y+.12,z);B.v.set(0,0,0);B.w.set(0,0,0);for(const w of WH)w.w=0}
const yaw=()=>{t1.set(0,0,1).applyQuaternion(B.q);return atan2(t1.x,t1.z)};
function salida(){const i=anillo.n-3,p=anillo.p[i],t=anillo.t[i];coloca(p.x-t.z*2.4,p.z+t.x*2.4,atan2(t.x,t.z))}
function recoloca(){let bi=0,bv=anillo,m=1e9;if(CAR.on){const e=enRuta(CAR.k*TR.D,CAR.riv.some(r=>abs(r.s-CAR.s)<9&&r.o>0)?-2.6:2.6);coloca(e.x,e.z,atan2(e.tx,e.tz));return}for(const v of VIAS)v.p.forEach((q,i)=>{const d=hypot(q.x-B.p.x,q.z-B.p.z);if(d<m){m=d;bi=i;bv=v}});const p=bv.p[bi],t=bv.t[bi];let a=atan2(t.x,t.z);if(cos(a-yaw())<0)a+=PI;coloca(p.x,p.z,a)}
/*AYUDA*/
let volc=0,agua=0,golpe=0;
function paso(dt){
 F.set(0,-9.81*MASA,0);TQ.set(0,0,0);up.set(0,1,0).applyQuaternion(B.q);ade.set(0,0,1).applyQuaternion(B.q);izq.set(1,0,0).applyQuaternion(B.q);
 const va=B.v.dot(ade),lim=CO.dir/(1+abs(va)*CO.dirV);est.dir+=clamp((S.con?dirFacil(va,lim):ent.gir*lim)-est.dir,-dt*2.4,dt*2.4);if(hay('e'))estable(va);const atras=ent.fre>0&&va<1.2,trac=atras?-ent.fre*.6:ent.gas*clamp(1-(max(0,va)/CO.vmax)**2,0,1),fren=atras?0:ent.fre;
 WH.forEach((w,wi)=>{const del=wi<2,s=del?est.dir:0;fd.copy(ade).multiplyScalar(cos(s)).addScaledVector(izq,sin(s));ld.copy(izq).multiplyScalar(cos(s)).addScaledVector(ade,-sin(s));t1.set(w.x,Rr-BAJ,w.z);punto(t1,pc);let pen=-9,kd=0;const uy=max(.25,up.y);
  for(let i=-3;i<=3;i++){const d=i*Rr*.31,al=sqrt(Rr*Rr-d*d);for(const l of[-CO.anr,CO.anr]){const q=altura(pc.x+fd.x*d+ld.x*l,pc.z+fd.z*d+ld.z*l)-(pc.y+fd.y*d+ld.y*l-al*uy);if(q>pen){pen=q;kd=d}}}
  const asf=w.as;if(w.pi)pen+=.022*sin((pc.x+pc.z)*3.);if(w.gr&&B.v.lengthSq()>4)pen+=.03*noise(pc.x*2.7,pc.z*2.7);if(!asf&&B.v.lengthSq()>4)pen+=.035*noise(pc.x*1.3,pc.z*1.3)*(CO.R>.4?1.4:.55);
  const c0=w.c;let c=up.y<.25?-1:pen/uy;w.g=c>0;if(!w.g){w.c+=clamp(-w.c,-dt*2.5,dt*2.5);w.cv=0;w.w+=(trac*CO.vmax*1.2/Rr-w.w)*dt*(abs(trac)>.05?4:.6);w.des=0;if(ent.man&&!del)w.w=0;return}
  const topa=max(0,c-REC);c=min(c,REC);w.cv=clamp((c-c0)/dt,-4,4);w.c=c;const X=pc.x+fd.x*kd,Z=pc.z+fd.z*kd,e=.22;t2.set(altura(X-e,Z)-altura(X+e,Z),2*e,altura(X,Z-e)-altura(X,Z+e)).normalize();const cu=max(.35,t2.dot(up));
  let Nn=min(60000,max(0,K*c+C*w.cv+topa*190000+(c>REC*.78?(c-REC*.78)*60000:0)));r.copy(pc).addScaledVector(up,c).addScaledVector(fd,kd).addScaledVector(up,-sqrt(Rr*Rr-kd*kd)).sub(B.p);velEn(r,vc);if(topa>0){const vn=vc.dot(up);if(vn<0)Nn+=min(24000,-vn*9000)}
  aplica(fz.copy(up).multiplyScalar(Nn*.72).addScaledVector(t2,Nn*.28*cu),r);fd.addScaledVector(t2,-fd.dot(t2)).normalize();ld.addScaledVector(t2,-ld.dot(t2)).normalize();
  const vl=vc.dot(fd),vt=vc.dot(ld),mx=(asf?CO.mu[0]:CO.mu[1])*Nn*(ent.man&&!del?.72:1),mk=MASA/4,p0=trac*CO.par[del?0:1],par=hay('e')&&!ent.man?clamp(p0,-mx*(.99-.44*abs(AY.gi)),mx*(.99-.44*abs(AY.gi))):p0;let fl=par;const bl=fren*9000+(ent.man&&!del?14000:0)+(abs(trac)<.02?110+(abs(va)<1.2?2600:0):0)+(w.gr?1700:asf?0:60);fl-=clamp(vl*mk/dt*.35,-bl,bl);/* elipse de fricción: más agarre de lado que a lo largo, para que gire sin acelerar ni frenar más. Con freno de mano se pierde, para derrapar */const gl=ent.man?1:CO.giro[asf?0:1]*(del?1.06:1);let ft=-vt*mk/dt*.28;const m=hypot(fl,ft/gl);let pat=0;if(m>mx){pat=min(1,(m-mx)/mx);fl*=mx/m;ft*=mx/m}
  const obj=vl/Rr+(abs(par)>mx?Math.sign(trac)*14*min(1,(abs(par)-mx)/mx+.25):0);w.w+=(((ent.man&&!del)||fren>.8&&pat>.3?0:obj)-w.w)*min(1,dt*18);w.des=min(1,abs(w.w*Rr-vl)*.22+abs(vt)*.16);aplica(fz.copy(fd).multiplyScalar(fl),r);/* la fuerza lateral actúa más cerca del centro de gravedad: así el agarre extra no vuelca */r.addScaledVector(up,-r.dot(up)*.55);aplica(fz.copy(ld).multiplyScalar(ft),r)});
 for(const l of CHOQ){punto(l,pc);const h=altura(pc.x,pc.z)-pc.y;if(h>0){r.copy(pc).sub(B.p);velEn(r,vc);const n=min(70000,h*130000+max(0,-vc.y)*6500);fz.set(clamp(-vc.x*2600,-n*.55,n*.55),n,clamp(-vc.z*2600,-n*.55,n*.55));aplica(fz,r)}}
 // árboles y edificios: muelles horizontales contra cuatro discos del coche
 for(const k of[-.8,-.27,.27,.8]){t1.set(0,CG.y,k*(CO.largo-CO.rc+.11));punto(t1,pc);const rc=CO.rc,toca=(nx,nz,pe)=>{r.copy(pc).sub(B.p);velEn(r,vc);const vn=vc.x*nx+vc.z*nz,f=min(90000,max(0,pe*120000-vn*7000));fz.set(nx*f,0,nz*f);aplica(fz,r);if(vn<-3)golpe=max(golpe,min(1,-vn/14))};
  const a=floor(pc.x/16),b=floor(pc.z/16);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const l=ARB.get((a+i)*8192+b+j);if(l)for(const q of l){const dx=pc.x-q.x,dz=pc.z-q.z,d=hypot(dx,dz);if(d<rc+q.r&&d>.01&&pc.y<q.y+4)toca(dx/d,dz/d,rc+q.r-d)}}
  for(const q of CAJc){const u=(pc.x-q.x)*q.c-(pc.z-q.z)*q.s,v=(pc.x-q.x)*q.s+(pc.z-q.z)*q.c;if(pc.y>q.y)continue;if(q.b){/* valla: empuja siempre hacia el lado del centro del coche y frena el golpe en pocos pasos, así no se atraviesa a ninguna velocidad */if(abs(v)>q.hz)continue;const la=(B.p.x-q.x)*q.c-(B.p.z-q.z)*q.s>0?1:-1,pe=rc+q.hx-la*u;if(pe<=0||pe>3.5)continue;const nx=la*q.c,nz=-la*q.s;r.copy(pc).sub(B.p);velEn(r,vc);const vn=vc.x*nx+vc.z*nz;r.y*=.2;aplica(fz.set(nx,0,nz).multiplyScalar(min(pe,.5)*110000+max(0,-vn)*MASA/dt*.13),r);if(vn<-3)golpe=max(golpe,min(1,-vn/14));continue}const cx=clamp(u,-q.hx,q.hx),cz=clamp(v,-q.hz,q.hz);let dx=u-cx,dz=v-cz,d=hypot(dx,dz);if(d>=rc)continue;let pe=rc-d;if(d<.01){const ex=q.hx-abs(u),ez=q.hz-abs(v);if(ex<ez){dx=Math.sign(u);dz=0;pe=rc+ex}else{dx=0;dz=Math.sign(v);pe=rc+ez}}else{dx/=d;dz/=d}toca(dx*q.c+dz*q.s,-dx*q.s+dz*q.c,min(pe,.6))}
  for(const o of CAR.riv)if(o.cer)for(const j of[-.8,-.27,.27,.8]){const e=j*(o.C.largo-o.C.rc+.11),dx=pc.x-o.x-o.dx*e,dz=pc.z-o.z-o.dz*e,d=hypot(dx,dz),D2=(rc+o.C.rc)*.98;if(d>=D2||d<.01||abs(pc.y-o.y-1)>1.9)continue;const nx=dx/d,nz=dz/d;r.copy(pc).sub(B.p);velEn(r,vc);const ve=(vc.x-o.dx*o.v+o.dz*o.pu)*nx+(vc.z-o.dz*o.v-o.dx*o.pu)*nz,f=clamp(min(.35,D2-d)*70000-ve*3800,0,42000);r.y*=.25;aplica(fz.set(nx*f,0,nz*f),r);chocaR(o,nx,nz,f,dt);if(ve<-2)golpe=max(golpe,min(.8,-ve/14))}}
 const hun=max(0,.35-(B.p.y-CG.y));if(hun>0){F.addScaledVector(B.v,-hun*2600);F.y+=min(1.2,hun)*MASA*6.5;TQ.addScaledVector(B.w,-hun*2500)}agua=hun;
 F.addScaledVector(B.v,-(18+B.v.length()*1.05));B.v.addScaledVector(F,dt/MASA);B.p.addScaledVector(B.v,dt);t1.copy(TQ).applyQuaternion(t4.copy(B.q).invert());t1.set(t1.x/Iv.x,t1.y/Iv.y,t1.z/Iv.z).applyQuaternion(B.q);const su=WH.filter(w=>w.g).length;B.w.addScaledVector(t1,dt).multiplyScalar(1-dt*(su>2?.6:1.5));if(su<3&&up.y>-.3){t2.copy(up).cross(EY);B.w.addScaledVector(t2,dt*(su?2.6:4.2))}
 if(up.y<.35&&B.v.length()<1.5){volc+=dt;if(volc>1.6){volc=0;coloca(B.p.x,B.p.z,atan2(ade.x,ade.z))}}else volc=0;const wl=B.w.length();if(wl>7)B.w.multiplyScalar(7/wl);if(wl>1e-5){t4.setFromAxisAngle(t1.copy(B.w).normalize(),wl*dt);B.q.premultiply(t4).normalize()}}

/* ---------- Rig: huesos en espacio del modelo ---------- */
const COC={},coche=new T.Group();esc.add(coche);const abre={v:0,o:0},M=()=>new T.Matrix4(),I4=M(),tm=M(),tq=new T.Quaternion(),uno=V(1,1,1);
const sobre=(p,e,a)=>M().makeRotationAxis(e,a).premultiply(tm.makeTranslation(p.x,p.y,p.z)).multiply(M().makeTranslation(-p.x,-p.y,-p.z));
function prepara(n,g){const c={H:{},ORD:[],esc:g.scene,car:[],cri:[],luz:null,tra:null},H=c.H;g.scene.updateMatrixWorld(true);const hu=[],mts={};
 g.scene.traverse(o=>{if(o.isBone)hu.push(o);if(o.isMesh){o.frustumCulled=false;const N=o.material.name,gl=/CRISTAL/.test(N),map=o.material.map;if(map){map.colorSpace=T.NoColorSpace;map.anisotropy=4;map.needsUpdate=true}const m=mts[N]??=mCar(map||null,{gl,rm:o.material.roughnessMap,em:/DEL/.test(N)?.55:/TRAS/.test(N)?.15:0});if(/DEL/.test(N))c.luz=m;if(/TRAS/.test(N))c.tra=m;o.material=m;if(!gl)o.layers.enable(1);if(gl)c.cri.push(o);if(/Carroceria/.test(o.name+o.parent.name))c.car.push(o)}});
 c.RAIZ=hu.find(b=>!b.parent.isBone).parent.matrixWorld.clone();for(const b of hu){const R=b.matrixWorld.clone(),e=R.elements;H[b.name]={b,r:R,m:M(),p:V().setFromMatrixPosition(R),d:V(e[4],e[5],e[6]).normalize(),eje:null}}
 for(const n in H){let q=H[n].b.parent;while(q&&q.isBone){if(/^(eje|buje|mangueta)_/.test(q.name)){H[n].eje=q.name;break}q=q.parent}}
 for(const n in H){let t=null;if(n.startsWith('link'))t='pt_'+n;else if(/^(amort|shaft).*_a$/.test(n))t='pt_'+n.slice(0,-1)+'b';else if(/^(amort|shaft).*_b$/.test(n))t='pt_'+n.slice(0,-1)+'a';if(t&&H[t]){H[n].t=t;H[n].te=H[t].eje;H[n].d.copy(H[t].p).sub(H[n].p).normalize()}}
 c.ORD=hu.map(b=>b.name);c.dl={};COC[n]=c}
const lat={x:0,z:0,vx:0,vz:0,v:V()};
function latigo(dt){if(dt<=0)return;t1.copy(B.v).sub(lat.v).divideScalar(dt);lat.v.copy(B.v);t1.applyQuaternion(t4.copy(B.q).invert());for(const[k,v,a]of[['x','vx',-t1.z],['z','vz',t1.x]]){lat[v]+=(clamp(a,-14,14)*.75-lat[k]*95-lat[v]*3.2)*dt;lat[k]=clamp(lat[k]+lat[v]*dt,-.4,.4)}}
/* giro del volante que se ve: sensible cerca del centro y con tope a 77°, para conducir sin soltar las manos */
const giroV=st=>1.35*Math.tanh(st*CO.vol/1.35);
function posa(){const c=COC[S.coche],H=c.H,dl=c.dl,y=WH.map(w=>w.c-BAJ),st=est.dir,pv=n=>H[n].p;for(const n in H)dl[n]=null;
 if(H.eje_F){const eje=(n,a,b)=>{dl[n]=sobre(pv(n),EZ,Math.atan((y[a]-y[b])/(2*CO.W[0][0]))).premultiply(M().makeTranslation(0,(y[a]+y[b])/2,0))};eje('eje_F',0,1);eje('eje_R',2,3)}else WH.forEach((w,i)=>{const n='buje_'+w.n;dl[n]=sobre(pv(n),EZ,(w.x>0?1:-1)*y[i]*.25).premultiply(M().makeTranslation(0,y[i],0))});
 const po=i=>H.eje_F?(i<2?'eje_F':'eje_R'):'buje_'+WH[i].n;['L','R'].forEach((L,i)=>dl['mangueta_'+L]=dl[po(i)].clone().multiply(sobre(pv('mangueta_'+L),EY,st)));WH.forEach((w,i)=>{const n='rueda_'+w.n;dl[n]=(i<2?dl['mangueta_'+w.n[1]]:dl[po(i)]).clone().multiply(sobre(pv(n),EX,w.a))});
 if(H.barra_dir)dl.barra_dir=dl.eje_F.clone().multiply(M().makeTranslation(-CO.barra*sin(st),0,0));const a=abre.v*abre.v*(3-2*abre.v);dl.capo=sobre(pv('capo'),EX,-a*CO.capo);dl.porton=sobre(pv('porton'),EX,a*CO.porton);dl.puerta_L=sobre(pv('puerta_L'),EY,-a*CO.puerta);dl.puerta_R=sobre(pv('puerta_R'),EY,a*CO.puerta);for(const n in H)if(n.startsWith('antena')){const q=H[n].b.parent.name;dl[n]=(dl[q]||I4).clone().multiply(sobre(pv(n),EX,lat.x)).multiply(sobre(pv(n),EZ,lat.z))}dl.volante=sobre(pv('volante'),H.volante.d,giroV(st));
 for(const n in H){const h=H[n];if(!h.t)continue;const A=h.p.clone().applyMatrix4(h.eje?dl[h.eje]:I4),b=H[h.t].p.clone().applyMatrix4(h.te?dl[h.te]:I4);tq.setFromUnitVectors(h.d,b.sub(A).normalize());dl[n]=M().compose(A,tq,uno).multiply(M().makeTranslation(-h.p.x,-h.p.y,-h.p.z))}
 for(const n of c.ORD){const h=H[n],m=h.m.copy(dl[n]||(h.eje?dl[h.eje]:I4)).multiply(h.r),q=h.b.parent;h.b.matrix.copy(tm.copy(q.isBone?H[q.name].m:c.RAIZ).invert().multiply(m));h.b.matrix.decompose(h.b.position,h.b.quaternion,h.b.scale)}}
function usa(n){if(CAR.on){if(n!==S.coche)aviso('Deja la carrera para cambiar de coche');return}S.coche=n;guarda();const x=B.p.x,z=B.p.z,a=yaw(),v=B.v.clone(),h=listo;CO=COCHES[n];datos();for(const k in COC)COC[k].esc.visible=k===n;coloca(x,z,a);if(h)B.v.copy(v);document.querySelectorAll('[data-coche]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.coche===n))}

/* ---------- Polvo ---------- */
const NP=movil?40:64,pol=new T.InstancedMesh(gB1,mPuf,NP);pol.frustumCulled=false;const pd=Array.from({length:NP},()=>({p:V(0,-99,0),v:V(),t:0,s:0}));let ip=0;const cPo=new T.Color('#c89a6a'),cHu=new T.Color('#b9aeba'),cAg=new T.Color('#e8f2f2');for(let i=0;i<NP;i++)pol.setColorAt(i,cPo);esc.add(pol);
function polvea(dt){for(const w of WH){const ag=agua>.05&&B.v.length()>2;if(w.g&&(w.des>.16||(!w.as&&B.v.length()>9)||ag)&&random()<dt*(ag?40:12+w.des*26)){t1.set(w.x,.05,w.z);punto(t1,pc);const q=pd[ip];q.p.set(pc.x+(random()-.5)*.4,max(altura(pc.x,pc.z),0)+.15,pc.z);q.v.copy(B.v).multiplyScalar(.10).add(t2.set((random()-.5)*1.3,.7+random()*(ag?3:1),(random()-.5)*1.3));q.t=1;q.s=.10+random()*.10;pol.setColorAt(ip,ag?cAg:w.as?cHu:cPo);pol.instanceColor.needsUpdate=true;ip=(ip+1)%NP}}
 pd.forEach((q,i)=>{if(q.t>0){q.t-=dt*1.25;q.v.multiplyScalar(1-dt*1.5);q.p.addScaledVector(q.v,dt);q.s+=dt*.34}const s=q.t>0?q.s*min(1,q.t*2.2):0;pol.setMatrixAt(i,M4.makeScale(s,s,s).setPosition(q.p))});pol.instanceMatrix.needsUpdate=true}

/* ---------- Cámara ---------- */
const libre=o=>{const dx=o.x-B.p.x,dy=o.y-B.p.y,dz=o.z-B.p.z;for(let i=3;i<=20;i++){const k=i/20,x=B.p.x+dx*k,y=B.p.y+dy*k,z=B.p.z+dz*k;for(const q of CAJc){if(q.b||y>q.y+1.6)continue;const u=(x-q.x)*q.c-(z-q.z)*q.s,v=(x-q.x)*q.s+(z-q.z)*q.c;if(abs(u)<q.hx+.45&&abs(v)<q.hz+.45){const m=(i-1.5)/20;o.set(B.p.x+dx*m,B.p.y+dy*m+(1-m)*1.6,B.p.z+dz*m);return}}}};
let fovB_=58,modo=0,oy=2.5,ox=-.06,quieto=0;const cp=V(),cl=V();let tem=0;
function camara(dt){quieto+=dt;const v=B.v.length();if(quieto>1.2&&v>1.5&&modo===0){oy=atan2(sin(oy),cos(oy))*(1-min(1,dt*2.2));ox*=1-min(1,dt*2.2)}const a0=yaw();tem=max(0,tem-dt*2.5,golpe);golpe=0;/* sensación de velocidad: el objetivo se abre, la cámara baja y se acerca lo justo para que el coche no encoja, y vibra a partir de 110 km/h */const ve=ss(6,52,v);fovB_+=(fovB+(modo===1?12:26)*ve-fovB_)*min(1,dt*4);if(abs(cam.fov-fovB_)>.05){cam.fov=fovB_;cam.updateProjectionMatrix()}const zo=Math.tan(fovB*PI/360)/Math.tan(fovB_*PI/360);
 if(modo!==1){const d=modo?max(4.4,CO.largo+2.8+v*.012):max(CO.largo+3.3,(CO.dist+v*.035)*(.5+.5*zo)),a=a0+PI+oy,e=clamp((modo?.12+.11*ss(1,2,CO.cab[1]):.26-.07*ve)+ox,-.05,1.4);t2.copy(B.p).add(t1.set(sin(a)*cos(e)*d,sin(e)*d+.5,cos(a)*cos(e)*d));libre(t2);t2.y=max(t2.y,suelo(t2.x,t2.z)+.5,.6);/* la cámara viaja con el coche; el suavizado solo actúa sobre lo demás. Si no, a 190 km/h se queda 9 m atrás y todo parece lento */cp.addScaledVector(B.v,dt*.9);cl.addScaledVector(B.v,dt);cp.lerp(t2,1-exp(-dt*(quieto<1?14:5.5)));libre(cp);cp.y=max(cp.y,suelo(cp.x,cp.z)+.4,.5);cl.lerp(t1.copy(B.p).addScaledVector(EY,modo?-.1:.55),1-exp(-dt*12));cam.position.copy(cp);cam.up.set(0,1,0);cam.lookAt(cl)}
 else{const L=[V(...CO.cab),V(CO.mira[0]-oy*3,CO.mira[1]-ox*3,CO.mira[2])];cam.position.copy(punto(L[0],t1));cam.position.y=max(cam.position.y,altura(cam.position.x,cam.position.z)+.2);cam.up.set(0,1,0).applyQuaternion(B.q);cam.lookAt(punto(L[1],t2))}
 const vi=modo===1?0:ss(30,62,v)*.035;if(vi>0){const q=U.uT.value;cam.position.x+=sin(q*47)*vi;cam.position.y+=sin(q*61+1)*vi}if(tem>.02){cam.position.x+=(random()-.5)*tem*.3;cam.position.y+=(random()-.5)*tem*.3}for(const o of COC[S.coche].cri)o.visible=modo!==1&&!mec}
const camAqui=()=>{const a=yaw()+PI+oy;cp.copy(B.p).add(V(sin(a)*CO.dist,2.4,cos(a)*CO.dist));cl.copy(B.p)};
{let id=null,x,y;const c=$('c');c.addEventListener('pointerdown',e=>{if(id!=null)return;id=e.pointerId;x=pulX(e);y=pulY(e);try{c.setPointerCapture(id)}catch{}});c.addEventListener('pointermove',e=>{if(e.pointerId!==id)return;oy-=(pulX(e)-x)*.006;ox=clamp(ox+(pulY(e)-y)*.005,-.4,1.1);x=pulX(e);y=pulY(e);quieto=0});for(const n of['pointerup','pointercancel'])c.addEventListener(n,()=>id=null)}

/* ---------- Controles: teclado, táctil y mando ---------- */
let finGiro=()=>{};const tec={},tac={G:0,F:0,M:0,x:0};const suelta=()=>{for(const k in tec)tec[k]=0;tac.G=tac.F=tac.M=tac.x=0;finGiro();document.querySelectorAll('#tac .on').forEach(b=>b.classList.remove('on'))};
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey)return;const k=e.key.toLowerCase();if(/^arrow| /.test(k))e.preventDefault();if(e.repeat)return;tec[k]=1;if(k==='p'&&listo)estilo(1-S.est);const b={c:'bCam',v:'bMec',o:'bAbrir',r:'bRec',l:'bLuz',f:'bFull',h:'bHud',x:'bOtro'}[k];if(b&&jugando)$(b).click();if((k==='m'||k==='escape'||k==='tab')&&jugando){e.preventDefault();menu()}if(k==='enter'&&listo&&document.activeElement===document.body){if(!$('carr').hidden||!$('resu').hidden)corre();else if(!jugando)empieza()}});addEventListener('keyup',e=>tec[e.key.toLowerCase()]=0);addEventListener('blur',suelta);
for(const k of['G','F','M']){const b=$('t'+k);b.addEventListener('pointerdown',e=>{e.preventDefault();try{b.setPointerCapture(e.pointerId)}catch{}tac[k]=1;b.classList.add('on')});for(const n of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(n,()=>{tac[k]=0;b.classList.remove('on')})}
/* giro táctil: el centro es donde apoyas el pulgar, en cualquier punto de la mitad izquierda. Curva suave cerca del centro */
{const f=$('franja'),z=$('volante');let id=null,cx=0;const REC=66,mv=e=>{let d=pulX(e)-cx;if(abs(d)>REC){cx=pulX(e)-Math.sign(d)*REC;d=Math.sign(d)*REC}const v=d/REC,a=abs(v);tac.x=a<.05?0:Math.sign(v)*((a-.05)/.95)**1.25;f.style.left=max(cx,100)+'px';$('pom').style.transform=`translateX(${d}px)`;$('niv').style.transform=`scaleX(${v})`;f.classList.toggle('iz',v<-.05);f.classList.toggle('de',v>.05)};
 const fin=e=>{if(id===null||e&&e.pointerId!==id)return;id=null;tac.x=0;f.removeAttribute('style');f.classList.remove('on','iz','de');$('pom').style.transform=$('niv').style.transform=''};finGiro=fin;
 z.addEventListener('pointerdown',e=>{if(id!==null)return;e.preventDefault();id=e.pointerId;try{z.setPointerCapture(id)}catch{}cx=pulX(e);f.style.top=clamp(pulY(e),60,VH()-40)+'px';f.classList.add('on');mv(e)});z.addEventListener('pointermove',e=>{if(e.pointerId===id)mv(e)});for(const n of['pointerup','pointercancel','lostpointercapture'])z.addEventListener(n,fin)}
addEventListener('contextmenu',e=>e.preventDefault());let gpA={};
function mando(){const g=[...(navigator.getGamepads?.()||[])].find(Boolean);if(!g)return[0,0,0,0];const b=i=>g.buttons[i]?.value||0,una=(i,f)=>{const p=b(i)>.5;if(p&&!gpA[i])f();gpA[i]=p};una(3,()=>$('bCam').click());una(9,()=>jugando?menu():empieza());una(2,()=>$('bOtro').click());una(1,()=>$('bRec').click());const x=g.axes[0]||0;return[max(b(7),0),max(b(6),0),abs(x)<.12?0:-x,b(0)>.5?1:0]}

/* ---------- Estilo gráfico ---------- */
const texB=()=>{$('bPx').textContent=S.est?'Calidad '+['baja','media','alta'][S.cal]:'Píxel '+['gordo','medio','fino'][S.px];document.querySelectorAll('[data-est]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.est===S.est))};
function estilo(v){S.est=v;guarda();for(const m of MATS){if(v)m.defines.REAL=1;else delete m.defines.REAL;m.needsUpdate=true}mPuf.transparent=!!v;mPuf.depthWrite=!v;hie.visible=!!v;for(const o of CR)o.visible=!!v;for(const o of CP)o.visible=!v;lejB.geometry=LOD[v][2];const n=v?(movil?1536:2048):1024;if(shRT.width!==n){shRT.depthTexture.dispose();shRT.setSize(n,n);shRT.depthTexture.image.width=shRT.depthTexture.image.height=n}const e=v?38:26;shC.left=shC.bottom=-e;shC.right=shC.top=e;shC.updateProjectionMatrix();document.body.classList.toggle('real',!!v);tam();texB()}
document.querySelectorAll('[data-est]').forEach(b=>b.addEventListener('click',()=>{estilo(+b.dataset.est);b.blur()}));
/* ---------- Pantalla completa y menú ---------- */
let listo=false,jugando=false,mec=false,luz=false;const raiz=document.documentElement;
const llena=()=>document.fullscreenElement||document.webkitFullscreenElement;
async function pantalla(v=!llena()){try{if(v){await(raiz.requestFullscreen?.({navigationUI:'hide'})??raiz.webkitRequestFullscreen?.());try{await screen.orientation?.lock?.('landscape')}catch{}}else await(document.exitFullscreen?.()??document.webkitExitFullscreen?.())}catch{}}
const puedeLlena=!!(raiz.requestFullscreen||raiz.webkitRequestFullscreen)&&!matchMedia('(display-mode:fullscreen),(display-mode:standalone)').matches;if(!puedeLlena)$('bFull').hidden=true;
function menu(v=$('menu').hidden){$('menu').hidden=!v;$('bMenu').setAttribute('aria-expanded',v);if(v)suelta()}
function empieza(){if(!listo)return;jugando=true;$('ini').hidden=true;document.body.classList.add('jug');if(movil)pantalla(true);if(S.son)sonido(true)}
const alt=(id,f,v0=false)=>{const b=$(id);b.setAttribute('aria-pressed',v0);b.addEventListener('click',()=>{const v=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',v);f(v);b.blur()})};
$('bMenu').addEventListener('click',()=>{menu();$('bMenu').blur()});$('bCerrar').addEventListener('click',()=>menu(false));$('go').addEventListener('click',empieza);
$('bCam').addEventListener('click',()=>{modo=(modo+1)%3;oy=ox=0;$('bCam').blur();if(jugando)aviso('Cámara '+['exterior','interior','cercana'][modo])});$('bVista').addEventListener('click',()=>{$('bCam').click();$('bVista').blur()});$('bFull').addEventListener('click',()=>{pantalla();$('bFull').blur()});$('bRec').addEventListener('click',()=>{recoloca();$('bRec').blur()});$('bOtro').addEventListener('click',()=>{{const l=Object.keys(COCHES);usa(l[(l.indexOf(S.coche)+1)%l.length])};$('bOtro').blur()});
document.querySelectorAll('[data-coche]').forEach(b=>b.addEventListener('click',()=>{usa(b.dataset.coche);b.blur();if(!jugando){location.hash=b.dataset.coche.toLowerCase()}}));
alt('bMec',v=>{mec=v;for(const k in COC)COC[k].car.forEach(o=>o.visible=!v)});alt('bAbrir',v=>abre.o=+v);alt('bLuz',v=>luz=v);const hudv=v=>{document.body.classList.toggle('sinhud',!v);S.hud=v;guarda()};alt('bHud',hudv,S.hud);hudv(S.hud);
$('bPx').addEventListener('click',()=>{if(S.est)S.cal=(S.cal+1)%3;else S.px=(S.px+1)%3;texB();tam();guarda();$('bPx').blur()});$('bGlo').addEventListener('click',()=>{S.glo=[];guarda();$('bGlo').blur()});
let au=null;function sonido(v){S.son=v;guarda();if(v&&!au){try{const c=new(window.AudioContext||webkitAudioContext)(),g=c.createGain(),f=c.createBiquadFilter(),a=c.createOscillator(),b=c.createOscillator();a.type='sawtooth';b.type='square';f.type='lowpass';g.gain.value=0;a.connect(f);b.connect(f);f.connect(g);g.connect(c.destination);a.start();b.start();au={c,g,f,a,b}}catch{}}if(au)v?au.c.resume():au.c.suspend()}
const NAY={f:'Frenar en curvas',g:'Guía de carretera',e:'Antiderrape',d:'Giro limitado'};S.ay=Object.fromEntries(Object.keys(NAY).map(k=>[k,S.ay?.[k]===0?0:1]));
/* los interruptores sueltos: en experta, encender uno pasa a deportiva solo con ese; apagar el último pasa a experta */
const pinAy=()=>document.querySelectorAll('[data-ay]').forEach(b=>{const k=b.dataset.ay,o=hay(k);b.textContent=NAY[k]+': '+(o?'sí':'no');b.setAttribute('aria-pressed',o)});
document.querySelectorAll('[data-ay]').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.ay,a={...S.ay};if(!S.con)for(const q in a)a[q]=0;a[k]=hay(k)?0:1;const n=Object.values(a).some(x=>x);S.ay=a;conduce(n?S.con||2:0,true);b.blur()}));
const conduce=(v,sueltas)=>{S.con=v;if(!sueltas)for(const q in S.ay)S.ay[q]=1;guarda();AY.gi=AY.guia=0;pinAy();document.querySelectorAll('[data-fac]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.fac===v))};document.querySelectorAll('[data-fac]').forEach(b=>b.addEventListener('click',()=>{conduce(+b.dataset.fac);b.blur();if(jugando)aviso(['Conducción experta: sin ayudas','Conducción fácil: tranquila, frena sola','Conducción deportiva: a fondo'][S.con])}));conduce([0,1,2].includes(S.con)?S.con:2,true);
alt('bSon',sonido,S.son);const pip=(f0,f1,t,vo=.12)=>{if(!au||!S.son)return;const o=au.c.createOscillator(),g=au.c.createGain(),n=au.c.currentTime;o.type='square';o.frequency.setValueAtTime(f0,n);o.frequency.exponentialRampToValueAtTime(f1,n+t);g.gain.setValueAtTime(vo,n);g.gain.exponentialRampToValueAtTime(.001,n+t);o.connect(g);g.connect(au.c.destination);o.start();o.stop(n+t)};
document.addEventListener('visibilitychange',()=>{suelta();if(au)document.hidden||!S.son?au.c.suspend():au.c.resume()});
let avT;const aviso=t=>{const a=$('aviso');a.textContent=t;a.hidden=false;clearTimeout(avT);avT=setTimeout(()=>a.hidden=true,2600)};

/* ---------- Vueltas, globos y mapa ---------- */
const vta={t:0,k:0,mitad:false,on:false},tf=t=>floor(t/60)+':'+(t%60).toFixed(2).padStart(5,'0');
function marcas(dt){const v=enVia(B.p.x,B.p.z);const pv=v.v===pista?pista:anillo,cl=pv===pista?'mejorC':'mejor';if(v.v===pv&&v.m<4){if(vta.v!==pv){vta.v=pv;vta.on=vta.mitad=false;vta.k=v.i}const k=v.i,N=pv.n;if(k>N*.4&&k<N*.6)vta.mitad=true;if(vta.k>N*.9&&k<N*.1){if(vta.on&&vta.mitad){const m=!S[cl]||vta.t<S[cl];if(m){S[cl]=vta.t;guarda()}aviso((m?'Récord de vuelta ':'Vuelta ')+tf(vta.t));pip(500,1200,.3)}vta.on=true;vta.t=0;vta.mitad=false}vta.k=k}if(vta.on)vta.t+=dt;
 for(const g of GL)if(!S.glo.includes(g.i)&&hypot(g.x-B.p.x,g.z-B.p.z)<2.1&&abs(g.y+1.6-B.p.y)<3){S.glo.push(g.i);guarda();pip(900,300,.12,.2);for(let i=0;i<8;i++){const q=pd[ip];q.p.set(g.x,g.y+2,g.z);q.v.set((random()-.5)*7,random()*5,(random()-.5)*7);q.t=.8;q.s=.15;pol.setColorAt(ip,mG.instanceColor?new T.Color().fromArray(mG.instanceColor.array,g.i*3):cPo);ip=(ip+1)%NP}pol.instanceColor.needsUpdate=true;aviso(S.glo.length===40?'¡Los 40 globos!':'Globo '+S.glo.length+' de 40')}}
/* el mapa gira con el coche: lo de delante queda siempre arriba y el coche, algo bajo para ver más camino */
const mc=$('mapa').getContext('2d'),MW=192,ESC=4.4,MY=MW*.66;function mapa(){mc.clearRect(0,0,MW,MW);const bx=B.p.x,bz=B.p.z,a=yaw(),co=cos(a),se=sin(a),q=(x,z)=>{const u=(bx-x)/ESC,v=(bz-z)/ESC;return[MW/2+u*co-v*se,MY+u*se+v*co]};mc.lineJoin='round';
 for(const t of[1,0])for(const v of VIAS){if((v.tipo===1)!=!!t)continue;mc.strokeStyle=t?'#c98a55':'#fff1d6';mc.lineWidth=t?2.5:v.tipo?7:5;mc.beginPath();let pa=0;for(let i=0;i<=v.n;i+=4){const k=v.cer?i%v.n:min(i,v.n-1),[x,y]=q(v.p[k].x,v.p[k].z),f=x>-60&&x<MW+60&&y>-60&&y<MW+60;f||pa?pa?mc.lineTo(x,y):mc.moveTo(x,y):0;pa=f}mc.stroke()}
 mc.fillStyle='#ffc04d';for(const g of GL)if(!S.glo.includes(g.i)){const[x,y]=q(g.x,g.z);mc.fillRect(x-3,y-3,6,6)}
 for(const o of CAR.riv){const[x,y]=q(o.x,o.z);mc.beginPath();mc.arc(clamp(x,8,MW-8),clamp(y,8,MW-8),8,0,7);mc.fillStyle=TIN[o.n];mc.strokeStyle='#1d1430';mc.lineWidth=3;mc.fill();mc.stroke()}
 mc.fillStyle='#e2472f';mc.strokeStyle='#1d1430';mc.lineWidth=3;mc.beginPath();mc.moveTo(MW/2,MY-13);mc.lineTo(MW/2+10,MY+10);mc.lineTo(MW/2,MY+4);mc.lineTo(MW/2-10,MY+10);mc.closePath();mc.stroke();mc.fill()}

/*PILOTO*/
/*CARRERA*/
/* ---------- Bucle ---------- */
let ult=0,acu=0,nm=0,len=1/60,nl=0;
function avanza(dt){U.uT.value+=dt;const g=mando(),e=(a,b)=>tec[a]||tec[b]?1:0,j=jugando;ent.gas=j?max(e('arrowup','w'),tac.G,g[0]):0;ent.fre=j?max(e('arrowdown','s'),tac.F,g[1]):0;ent.gir=j?clamp(e('arrowleft','a')-e('arrowright','d')-tac.x+g[2],-1,1):0;ent.man=j&&(tec[' ']||tac.M||g[3])?1:0;
 if(CAR.on){if(CAR.fase!==1){ent.gas=ent.gir=0;ent.fre=CAR.fase>1&&B.v.dot(ade)>1.5?.55:0;ent.man=1;if(!CAR.fase){B.v.x=B.v.z=0;B.w.y=0}}carrera(dt)}
 cerca(B.p);if(S.con)ayuda(dt);for(const w of WH){t1.set(w.x,0,w.z);punto(t1,pc);const m=enVia(pc.x,pc.z).m,k=viaR.v?.tipo,c2=k===2,zo=m<60?zona(pc.x,pc.z):0;w.pi=c2&&m>-.3&&m<1.25&&zo!==2&&abs(CUP[viaR.i])>1/190;w.gr=zo===1;w.as=zo===2||(c2?m<1.3:m<0&&k===0)?1:0}acu=min(acu+dt,.05);const h=1/240;while(acu>=h){paso(h);for(const w of WH)w.a=(w.a+w.w*h)%(2*PI);acu-=h}
 if(agua>1.5&&jugando){aviso('¡Al agua! De vuelta a la carretera');recoloca()}abre.v+=clamp(abre.o-abre.v,-dt*1.4,dt*1.4);latigo(dt);posa();piloto(dt);coche.quaternion.copy(B.q);coche.position.copy(t1.copy(CG).negate().applyQuaternion(B.q).add(B.p));const c=COC[S.coche];c.tra.uniforms.em.value=ent.fre?1:.15;c.luz.uniforms.em.value=luz?1:.55;U.uF.value=luz?.9:0;punto(t1.set(0,.8,CO.largo-.2),U.uFp.value);U.uFd.value.copy(ade).addScaledVector(up,-.10).normalize();polvea(dt);globos();if(jugando&&!CAR.on)marcas(dt);gCir.visible=hypot(B.p.x-CIX,B.p.z-CIZ)<1500}
function pinta(dt){if(S.est){hierba(B.p.x+ade.x*14,B.p.z+ade.z*14);U.uCa.value.set(B.p.x,B.p.y,B.p.z,CO.largo);U.uCy.value=yaw()}
 carga(B.p,2);fondo(B.p);camara(dt);t1.copy(B.p).addScaledVector(ade,4);const tx=52/MS;shC.position.copy(t1).addScaledVector(SUN,80);shC.lookAt(t1);shC.updateMatrixWorld();U.uSM.value.multiplyMatrices(shC.projectionMatrix,shC.matrixWorldInverse);
 esc.overrideMaterial=mSo;R.setRenderTarget(shRT);const vis=cielo.visible;cielo.visible=false;U.uHo.value??=null;U.uSh.value=null;R.render(esc,shC);U.uSh.value=shRT.depthTexture;cielo.visible=vis;esc.overrideMaterial=null;R.setRenderTarget(rt);R.render(esc,cam);if(S.est){brillo();pQ.material=mRe}else pQ.material=mPos;R.setRenderTarget(null);R.render(pE,pC);
 const v=abs(B.v.dot(ade))*3.6;if(++nm%4===0){$('vel').textContent=Math.round(v);$('glo').textContent=S.glo.length+'/40';$('vta').textContent=CAR.on?'Vuelta '+(CAR.vu||1)+'/'+S.carV+' · '+tf(CAR.t):vta.on?tf(vta.t):S[vta.v===pista?'mejorC':'mejor']?'Mejor '+tf(S[vta.v===pista?'mejorC':'mejor']):''}if(nm%2===0)mapa();if(CAR.on)$('glo').textContent=CAR.pos+'º de '+(CAR.riv.length+1);
 if(au&&S.son){const n=1+(v%28)/28*1.5+ent.gas*.7,t=au.c.currentTime,b={Tejon:1,Lince:1.35,Uro:.88,Orix:.7}[S.coche];au.a.frequency.setTargetAtTime(34*n*b,t,.06);au.b.frequency.setTargetAtTime(17.2*n*b,t,.06);au.f.frequency.setTargetAtTime(170+420*ent.gas+90*n,t,.08);au.g.gain.setTargetAtTime(.05+.05*ent.gas,t,.08)}}
const mSo=new T.MeshBasicMaterial({side:T.DoubleSide,colorWrite:false});mSo.onBeforeCompile=m=>{m.uniforms.uHo=U.uHo;m.vertexShader='varying vec2 vQ;\n'+m.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvQ=uv;');m.fragmentShader='varying vec2 vQ;uniform sampler2D uHo;\n'+m.fragmentShader.replace('void main() {','void main() {if(vQ.x>3.&&texture2D(uHo,vQ-4.).r<.5)discard;')};
function bucle(t){requestAnimationFrame(bucle);if(!listo||window.__para)return;const cr=(t-ult)/1000||0,dt=min(.05,cr);ult=t;if(S.est&&S.cal>0&&!document.hidden){len=lerp(len,min(cr,.25),.03);if(len>1/27&&(nl+=cr)>3){S.cal--;nl=0;len=1/60;tam();texB();aviso('Calidad '+['baja','media'][S.cal]+' para que vaya fluido')}else if(len<1/27)nl=0}if(!jugando)oy+=dt*.12,quieto=0;if(($('menu').hidden&&$('carr').hidden)||!jugando)avanza(dt);else{abre.v+=clamp(abre.o-abre.v,-dt*1.4,dt*1.4);posa();COC[S.coche].luz.uniforms.em.value=luz?1:.55;U.uF.value=luz?.9:0;globos()}pinta(dt)}
window.__t={AY,MOD,hay,nat,CAR,PIL,giroV:()=>giroV(est.dir),parrilla,finCarrera,perfil,PIS,pista,GRV,CUP,CRN,CAJ,zona,gCir,irA,get TR(){return TR},COCHES,B,get WH(){return WH},ent,tec,VIAS,anillo,LLA,PAR,GL,S,vta,OBS,avanza,pinta,coloca,salida,suelo,altura,enVia,usa,carga,fondo,camAqui,camara,R,cam,trozos,U,px,H:()=>COC[S.coche].H,estilo,modo:m=>{modo=m;oy=ox=0},ang:(a,b)=>{oy=a;ox=b;quieto=0}};
try{const L=(id)=>{const s=atob([...document.querySelectorAll(`[data-glb=${id}]`)].map(e=>e.textContent).join('')),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);return u.buffer},bar=v=>new Promise(r=>{$('barra').firstElementChild.style.width=70+v*.3+'%';setTimeout(r,30)}),cib=window.createImageBitmap;window.createImageBitmap=undefined;$('msg').textContent='Preparando el valle';
 const h=location.hash.slice(1).toLowerCase();for(const n in COCHES)if(h===n.toLowerCase())S.coche=n;if(!COCHES[S.coche])S.coche='Tejon';CO=COCHES[S.coche];datos();await bar(10);
 let nc=0;for(const n in COCHES){const g=await new GLTFLoader().parseAsync(L(n),'');coche.add(g.scene);coche.updateMatrixWorld(true);prepara(n,g);await bar(10+60*++nc/Object.keys(COCHES).length)}window.createImageBitmap=cib;PIL.hecho=haceMano();
 estilo(S.est?1:0);salida();usa(S.coche);salida();fondo(B.p,true);await bar(70);let k=0;while(carga(B.p,5)>5&&k++<40)if(k%4===0)await bar(70+k);camAqui();listo=true;$('carga').hidden=true;$('go').hidden=$('goC').hidden=false;requestAnimationFrame(bucle)}
catch(e){$('msg').textContent='No se ha podido cargar. Recarga la página.';console.error(e)}
