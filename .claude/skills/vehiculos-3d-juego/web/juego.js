import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
const $=i=>document.getElementById(i),V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),{sin,cos,abs,min,max,PI,exp,hypot,sqrt}=Math,clamp=(x,a,b)=>min(b,max(a,x));
const movil=matchMedia('(pointer:coarse)').matches;

const EX=V(1,0,0),EY=V(0,1,0),EZ=V(0,0,1);
// ===== Datos de cada coche (unir.py fija window.COCHE) =====
const COCHES={
 Tejon:{titulo:'Tejón 4x4',R:.52,W:[[.9,1.42],[.9,-1.42]],masa:1850,I:[2900,3100,1500],cg:[0,.62,.05],K:23500,C:2900,rec:.36,baj:.205,mu:1.15,par:[3900,3900],vmax:27,dir:.56,dirV:.055,vol:7,porton:-1.5,puerta:1.1,capo:.95,pista:'tierra',ini:[0,-52,0],
  cab:[.36,1.78,-.12],mira:[.30,1.62,4],rueda:[2.05,.80,2.75],ruedaM:[.35,.72,.75],dist:7.4,faro:[1.3,2.2],
  choq:[[.8,.88,2.28],[.8,.9,-2.2],[.62,2.12,.4],[.62,2.1,-.62],[.8,1.5,2.0],[.82,1.52,-2.05],[.85,.88,0]]},
 Lince:{titulo:'Lince GT',R:.335,W:[[.785,1.36],[.775,-1.36]],masa:1420,I:[2100,2400,620],cg:[0,.40,.04],K:39000,C:3700,rec:.165,baj:.09,mu:1.35,par:[0,5200],vmax:62,dir:.60,dirV:.050,vol:7,porton:.85,puerta:1.05,capo:.9,pista:'asfalto',ini:null,
  cab:[.36,1.045,-.22],mira:[.34,.93,4],rueda:[1.75,.42,2.75],ruedaM:[.45,.42,1.1],dist:5.9,faro:[.62,2.3],
  choq:[[.72,.24,2.2],[.75,.26,-2.2],[.55,1.2,.1],[.6,1.17,-.5],[.78,.76,2.0],[.8,.93,-2.0],[.85,.2,0]]}};
const CO=COCHES[window.COCHE]||COCHES.Tejon,ASF=CO.pista==='asfalto';
// ===== Escena =====
const ren=new THREE.WebGLRenderer({canvas:$('c'),antialias:true});ren.setPixelRatio(min(devicePixelRatio,movil?1.5:2));ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.08;
const esc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(52,1,.08,700);esc.fog=new THREE.Fog(0xe9c9a0,70,330);
const SOL=V(-.55,.62,-.42).normalize(),sol=new THREE.DirectionalLight(0xffe2b8,3.3);sol.castShadow=true;sol.shadow.mapSize.set(movil?1024:2048,movil?1024:2048);Object.assign(sol.shadow.camera,{left:-11,right:11,top:11,bottom:-11,near:1,far:90});sol.shadow.bias=-.0006;sol.shadow.normalBias=.03;
esc.add(sol,sol.target,new THREE.HemisphereLight(0xbfd8e6,0xa8764a,1.9));
const cielo=new THREE.Mesh(new THREE.SphereGeometry(500,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{s:{value:SOL}},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'varying vec3 d;uniform vec3 s;void main(){vec3 n=normalize(d);float h=max(n.y,0.);vec3 c=mix(vec3(.86,.60,.36),vec3(.42,.62,.68),smoothstep(0.,.28,h));c=mix(c,vec3(.10,.30,.40),smoothstep(.2,.9,h));float a=max(dot(n,s),0.);c+=vec3(1.,.75,.4)*(pow(a,500.)*4.+pow(a,14.)*.25);gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}'}));esc.add(cielo);
{const e=new THREE.Scene();e.add(cielo.clone());const s=new THREE.Mesh(new THREE.CircleGeometry(400,24),new THREE.MeshBasicMaterial({color:0x7a5130}));s.rotation.x=-PI/2;s.position.y=-4;e.add(s);const p=new THREE.PMREMGenerator(ren);esc.environment=p.fromScene(e,.03).texture;esc.environmentIntensity=.95}

// ===== Terreno: una malla de alturas y obstáculos con altura exacta =====
let sem=7;const rnd=()=>(sem=(sem*16807)%2147483647)/2147483647;
const ha=(x,z)=>{const s=sin(x*127.1+z*311.7)*43758.5453;return s-Math.floor(s)},ru=(x,z)=>{const i=Math.floor(x),j=Math.floor(z),u=x-i,v=z-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return(ha(i,j)*(1-a)+ha(i+1,j)*a)*(1-b)+(ha(i,j+1)*(1-a)+ha(i+1,j+1)*a)*b};
const ss=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
// circuito cerrado de asfalto
const CUR=ASF?new THREE.CatmullRomCurve3([[-58,-52],[-60,-10],[-54,38],[-30,62],[-4,48],[6,22],[30,14],[52,34],[70,22],[68,-14],[44,-34],[34,-62],[4,-80],[-36,-78]].map(p=>V(p[0],0,p[1])),true,'centripetal'):null,NC=520,CP=[],CT=[];
const nat=(x,z)=>(ru(x*.03+4,z*.03)-.5)*5+(ru(x*.12,z*.12)-.5)*.7;let CH=[];
if(ASF){for(let i=0;i<NC;i++){CP.push(CUR.getPointAt(i/NC));CT.push(CUR.getTangentAt(i/NC))}CH=CP.map(p=>(ru(p.x*.028+4,p.z*.028)-.5)*6);for(let k=0;k<60;k++)CH=CH.map((h,i)=>(CH[(i+NC-1)%NC]+2*h+CH[(i+1)%NC])/4)}
function pistaEn(x,z){let m=1e9,k=0;for(let i=0;i<NC;i++){const d=(CP[i].x-x)**2+(CP[i].z-z)**2;if(d<m){m=d;k=i}}return[sqrt(m),k]}
function base(x,z){
  if(ASF){const[d,k]=pistaEn(x,z),b=ss(84,128,hypot(x-4,z+10));return CH[k]*(1-ss(7,17,d))+nat(x,z)*ss(7,17,d)+b*(14+11*ru(x*.05,z*.05))}
  const pista=1-ss(5,11,abs(x-6*sin(z*.0)));let h=(ru(x*.07+9,z*.07)-.5)*3.2*(1-pista)+(ru(x*.35,z*.35)-.5)*.28*(1-pista*.75);
  h+=9.5*exp(-((x*x)/420+((z-82)**2)/330));                       // colina
  const b=ss(78,125,hypot(x*1.05,(z-15)*.82));h+=b*(16+12*ru(x*.05,z*.05));   // borde del valle
  h+=.42*(sin(z*1.55)*.5+.5)*ss(47,50,z)*(1-ss(60,62,z))*pista;    // ondulado
  return h;
}
const N=movil?200:260,L=280,D=L/N,OX=-L/2,OZ=-L/2+(ASF?-10:15),Hg=new Float32Array((N+1)*(N+1));for(let j=0;j<=N;j++)for(let i=0;i<=N;i++)Hg[j*(N+1)+i]=base(OX+i*D,OZ+j*D);
function suelo(x,z){const a=clamp((x-OX)/D,0,N-.001),b=clamp((z-OZ)/D,0,N-.001),i=a|0,j=b|0,u=a-i,v=b-j,k=j*(N+1)+i,h00=Hg[k],h10=Hg[k+1],h01=Hg[k+N+1],h11=Hg[k+N+2];return u+v<1?h00+(h10-h00)*u+(h01-h00)*v:h11+(h01-h11)*(1-u)+(h10-h11)*(1-v)}
{const g=new THREE.BufferGeometry(),p=[],c=[],ix=[],q=new THREE.Color();for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const x=OX+i*D,z=OZ+j*D,h=Hg[j*(N+1)+i];p.push(x,h,z);const pen=hypot(base(x+.5,z)-h,base(x,z+.5)-h)*2,n=ru(x*.25,z*.25),t=ASF?1-ss(6,9,pistaEn(x,z)[0]+n*2):1-ss(3.5,6.5,abs(x)+n*2-1);
  q.setRGB(.56,.33,.17).lerp(new THREE.Color(.70,.47,.27),n);q.lerp(new THREE.Color(.43,.23,.12),ss(.45,1.1,pen));q.lerp(new THREE.Color(.36,.36,.17),.55*ss(.55,.75,ru(x*.11+30,z*.11))*(1-t)*(1-ss(.3,.7,pen)));q.lerp(new THREE.Color(.47,.27,.15),t*.9);if(!ASF&&abs(x)<3.2)q.multiplyScalar(1-.22*ss(.45,.8,ru(x*2.2,z*.12)));q.multiplyScalar(.80+.28*ha(i,j));c.push(q.r,q.g,q.b)}
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*(N+1)+i;ix.push(k,k+N+1,k+1,k+1,k+N+1,k+N+2)}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setIndex(ix);g.computeVertexNormals();
 const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d'),im=x.createImageData(256,256);for(let i=0;i<65536;i++){const n=205+rnd()*50-(rnd()<.03?60:0);im.data.set([n,n,n,255],i*4)}x.putImageData(im,0,0);const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(1/2.4,1/2.4);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const uv=[];for(let i=0;i<p.length;i+=3)uv.push(p[i],p[i+2]);g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,map:t,roughness:1,envMapIntensity:.4}));m.receiveShadow=true;esc.add(m)}
const OBS=[],mt=(c,r=.9)=>new THREE.MeshStandardMaterial({color:c,roughness:r,flatShading:true,envMapIntensity:.5}),mMad=mt(0x8a5a36),mRoc=mt(0x9a7a62),mHor=mt(0xd9cbb0),mAcc=mt(0xf0692a),mTe=mt(0x17585c);
const pon=(m,x,y,z)=>{m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;esc.add(m);return m};
// tronco/badén: cilindro a lo largo de X
function tronco(x,z,r,an,sub,m){const y=suelo(x,z)+sub,o=pon(new THREE.Mesh(new THREE.CylinderGeometry(r,r,an,14),m),x,y,z);o.rotation.z=PI/2;OBS.push({x0:x-an/2,x1:x+an/2,z0:z-r,z1:z+r,h:(a,b)=>y+sqrt(max(0,r*r-(b-z)**2))})}
function roca(x,z,a,b,c){const y=suelo(x,z)-.05,g=new THREE.IcosahedronGeometry(1,2),o=pon(new THREE.Mesh(g,mRoc),x,y,z);o.scale.set(a,b,c);OBS.push({x0:x-a,x1:x+a,z0:z-c,z1:z+c,h:(u,v)=>{const q=1-((u-x)/a)**2-((v-z)/c)**2;return q>0?y+b*sqrt(q):-99}})}
function rampa(x,z0,z1,an,h0,h1,m){const y=suelo(x,(z0+z1)/2),w=an/2,v=[[-w,-.6,z0],[w,-.6,z0],[w,h0,z0],[-w,h0,z0],[-w,-.6,z1],[w,-.6,z1],[w,h1,z1],[-w,h1,z1]].map(p=>[p[0]+x,p[1]+y,p[2]]),f=[[0,3,2,1],[4,5,6,7],[3,7,6,2],[0,4,7,3],[1,2,6,5]],P=[];for(const q of f)for(const k of[0,1,2,0,2,3])P.push(...v[q[k]]);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();const mm=m.clone();mm.side=THREE.DoubleSide;pon(new THREE.Mesh(g,mm),0,0,0);OBS.push({x0:x-w,x1:x+w,z0,z1,h:(a,b)=>y+h0+(h1-h0)*(b-z0)/(z1-z0)})}
if(!ASF){for(let i=0;i<9;i++)tronco(i%2?.95:-.95,-44+i*1.75,.62,1.5,-.32,i%2?mHor:mTe);      // badenes alternos: cruzan los ejes
for(let i=0;i<5;i++)tronco(0,-19+i*2.6,.34+.05*(i%3),6.4,-.10,mMad);                     // troncos
for(let i=0;i<34;i++)roca((rnd()-.5)*7.5,1+rnd()*15,.6+rnd()*.75,.20+rnd()*.30,.6+rnd()*.75);  // rocas
rampa(0,28,35,5,0,1.55,mHor);rampa(0,40.5,46.5,6,1.35,0,mHor);for(const s of[-1,1])for(const z of[28.4,34.6]){pon(new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,2.2,8),mAcc),s*2.7,suelo(0,z)+1.1,z)}
for(let i=0;i<5;i++)rampa(-13,-30+i*1.3,-28.7+i*1.3,5,.27*(i+1),.27*(i+1),i%2?mHor:mTe);rampa(-13,-23.5,-16,5,1.35,0,mHor);        // escalera lateral
}
else{hazPista()}
function hazPista(){
  const P=[],C=[],I=[],an=[-6.1,-5.2,-5.2,-3.4,-1.7,-.09,-.09,.09,.09,1.7,3.4,5.2,5.2,6.1],q=new THREE.Color();
  for(let i=0;i<=NC;i++){const k=i%NC,p=CP[k],t=CT[k],nx=t.z,nz=-t.x;an.forEach((a,j)=>{const x=p.x+nx*a,z=p.z+nz*a,bor=j<2||j>11,cen=j>=6&&j<=7;P.push(x,suelo(x,z)+(bor?.05:.035),z);const g=.115+.03*ha(i,j)-(abs(abs(a)-1.7)<.1?.03:0);if(bor)(i>>2)%2?q.setRGB(.62,.06,.03):q.setRGB(.78,.74,.68);else if(cen&&(i>>2)%3<1)q.setRGB(.75,.70,.58);else q.setRGB(g,g,g*1.03);if(i<3&&!bor)((i+Math.floor((a+6)*1.2))%2)?q.setRGB(.85,.82,.76):q.setRGB(.03,.03,.03);C.push(q.r,q.g,q.b)})}
  const n=an.length;for(let i=0;i<NC;i++)for(let j=0;j<n-1;j++){const a=i*n+j;I.push(a,a+1,a+n,a+1,a+n+1,a+n)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.setIndex(I);g.computeVertexNormals();if(g.attributes.normal.getY(0)<0){for(let i=0;i<I.length;i+=3)[I[i],I[i+1]]=[I[i+1],I[i]];g.setIndex(I);g.computeVertexNormals()}
  const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.86,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));m.receiveShadow=true;esc.add(m);
  const neu=new THREE.TorusGeometry(.34,.15,8,16);neu.rotateX(PI/2);const mN=mt(0x1b1b1d),M=new THREE.Matrix4(),L=[];for(let i=0;i<NC;i+=4){const a=CT[i],b=CT[(i+12)%NC],cu=a.x*b.z-a.z*b.x;if(abs(cu)>.16){const s=Math.sign(cu)*8.2;for(let h=0;h<3;h++)L.push([CP[i].x+a.z*s,h*.3+.15,CP[i].z-a.x*s])}}
  const im=new THREE.InstancedMesh(neu,mN,L.length);L.forEach((l,i)=>im.setMatrixAt(i,M.makeTranslation(l[0],suelo(l[0],l[2])+l[1],l[2])));im.castShadow=true;im.frustumCulled=false;esc.add(im);
  const p=CP[0],t=CT[0],yaw=Math.atan2(t.x,t.z),g2=new THREE.Group();g2.position.set(p.x,suelo(p.x,p.z),p.z);g2.rotation.y=yaw;for(const s of[-1,1]){const o=new THREE.Mesh(new THREE.BoxGeometry(.35,5.4,.35),mHor);o.position.set(s*7,2.7,0);o.castShadow=true;g2.add(o)}const v=new THREE.Mesh(new THREE.BoxGeometry(14.4,1.1,.4),mAcc);v.position.y=5.2;v.castShadow=true;g2.add(v);esc.add(g2)}
function altura(x,z){let h=suelo(x,z);for(const o of OBS)if(x>=o.x0&&x<=o.x1&&z>=o.z0&&z<=o.z1){const a=o.h(x,z);if(a>h)h=a}return h}
// vegetación y rocas de fondo
{const M=new THREE.Matrix4(),pone=(g,m,n,f)=>{const o=new THREE.InstancedMesh(g,m,n);let k=0;for(let t=0;t<n*12&&k<n;t++){const x=(rnd()-.5)*220,z=OZ+20+rnd()*230;if(ASF?pistaEn(x,z)[0]<10.5:abs(x)<11||hypot(x+13,z+23)<13||hypot(x,z-82)<24)continue;f(M,x,suelo(x,z),z);o.setMatrixAt(k++,M)}o.count=k;o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;esc.add(o)},Q=new THREE.Quaternion(),E=new THREE.Euler();
 const cz=(M,x,y,z,s,sy)=>M.compose(V(x,y,z),Q.setFromEuler(E.set((rnd()-.5)*.2,rnd()*6,(rnd()-.5)*.2)),V(s,sy||s,s));
 const cac=(()=>{const P=[],add=(g,x,y,z,r)=>{g=g.toNonIndexed();if(r)g.rotateZ(r);g.translate(x,y,z);P.push(...g.attributes.position.array)};add(new THREE.CapsuleGeometry(.24,2.6,3,8),0,1.4,0);add(new THREE.CapsuleGeometry(.15,.5,3,7),.42,1.45,0,PI/2);add(new THREE.CapsuleGeometry(.15,.8,3,7),.72,1.9,0);add(new THREE.CapsuleGeometry(.14,.4,3,7),-.38,1.05,0,PI/2);add(new THREE.CapsuleGeometry(.14,.6,3,7),-.62,1.4,0);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return g})();
 pone(cac,mt(0x4f6b3a),70,(M,x,y,z)=>cz(M,x,y-.1,z,.8+rnd()*.9));pone(new THREE.IcosahedronGeometry(.6,1),mt(0x7d7a3c),190,(M,x,y,z)=>cz(M,x,y+.08,z,.5+rnd()*.9,.35+rnd()*.4));pone(new THREE.DodecahedronGeometry(1,0),mRoc,110,(M,x,y,z)=>cz(M,x,y+.1,z,.3+rnd()**3*3.2));
 for(let i=0;i<15;i++){const a=i/15*2*PI+rnd()*.3,r=190+rnd()*45,h=34+rnd()*46,w=22+rnd()*26,o=new THREE.Mesh(new THREE.CylinderGeometry(w*.72,w,h,9,3),mt(0xb5683c));o.position.set(cos(a)*r,h/2-6,15+sin(a)*r);o.rotation.y=rnd()*6;esc.add(o)}}

// ===== Física del vehículo =====
const Rr=CO.R,MASA=CO.masa,Iv=V(...CO.I),CG=V(...CO.cg),K=CO.K,C=CO.C,REC=CO.rec,BAJ=CO.baj,MU=CO.mu;   // recorrido total y caída desde reposo
const W=[['FL',CO.W[0][0],CO.W[0][1]],['FR',-CO.W[0][0],CO.W[0][1]],['RL',CO.W[1][0],CO.W[1][1]],['RR',-CO.W[1][0],CO.W[1][1]]].map(([n,x,z])=>({n,x,z,c:0,cv:0,w:0,g:0,N:0,des:0}));
const B={p:V(0,0,-56),q:new THREE.Quaternion(),v:V(),w:V()},ent={gas:0,fre:0,gir:0,man:0},est={dir:0};
const t1=V(),t2=V(),t3=V(),F=V(),T=V(),up=V(),ade=V(),izq=V();
const punto=(l,o)=>o.copy(l).sub(CG).applyQuaternion(B.q).add(B.p),velEn=(r,o)=>o.copy(B.w).cross(r).add(B.v);   // B.p = centro de masas
function aplica(f,r){F.add(f);T.add(t3.copy(r).cross(f))}
const CHOQ=CO.choq.flatMap(a=>a[0]?[V(...a),V(-a[0],a[1],a[2])]:[V(...a)]);
function coloca(x,z,yaw=0){B.q.setFromAxisAngle(V(0,1,0),yaw);B.p.set(x,max(altura(x,z),altura(x,z+1.4),altura(x,z-1.4))+CG.y+.12,z);B.v.set(0,0,0);B.w.set(0,0,0);for(const w of W)w.w=0}
const fd=V(),ld=V(),r=V(),pc=V(),vc=V(),fz=V();
let volc=0;
function paso(dt){
  F.set(0,-9.81*MASA,0);T.set(0,0,0);up.set(0,1,0).applyQuaternion(B.q);ade.set(0,0,1).applyQuaternion(B.q);izq.set(1,0,0).applyQuaternion(B.q);
  const va=B.v.dot(ade),lim=CO.dir/(1+abs(va)*CO.dirV);est.dir+=clamp(ent.gir*lim-est.dir,-dt*2.2,dt*2.2);
  const atras=ent.fre>0&&va<1.2,trac=atras?-ent.fre*.6:ent.gas*clamp(1-va/CO.vmax,0,1),fren=atras?0:ent.fre;
  for(const w of W){
    const del=w.z>0,s=del?est.dir:0;fd.copy(ade).multiplyScalar(cos(s)).addScaledVector(izq,sin(s));ld.copy(izq).multiplyScalar(cos(s)).addScaledVector(ade,-sin(s));
    t1.set(w.x,Rr-BAJ,w.z);punto(t1,pc);                               // centro con la rueda descolgada
    let pen=-9,kd=0;const uy=max(.25,up.y);
    for(let i=-4;i<=4;i++){const d=i*Rr*.235,alt=sqrt(Rr*Rr-d*d);for(const l of[-.12,.12]){const h=altura(pc.x+fd.x*d+ld.x*l,pc.z+fd.z*d+ld.z*l),q=h-(pc.y+fd.y*d+ld.y*l-alt*uy);if(q>pen){pen=q;kd=d}}}
    const c0=w.c;let c=pen/uy;if(up.y<.25)c=-1;w.g=c>0;
    if(!w.g){w.c+=clamp(0-w.c,-dt*2.5,dt*2.5);w.cv=0;w.N=0;w.w+=(trac*CO.vmax*1.2/Rr-w.w)*dt*(abs(trac)>.05?4:.6);if(ent.man&&!del)w.w=0;continue}
    const topa=max(0,c-REC);c=min(c,REC);w.cv=clamp((c-c0)/dt,-4,4);w.c=c;
    // normal del terreno bajo el contacto
    const X=pc.x+fd.x*kd,Z=pc.z+fd.z*kd,e=.22;t2.set(altura(X-e,Z)-altura(X+e,Z),2*e,altura(X,Z-e)-altura(X,Z+e)).normalize();const cu=max(.35,t2.dot(up));
    let Nn=max(0,K*c+C*w.cv+topa*190000+(c>REC*.78?(c-REC*.78)*60000:0));Nn=min(Nn,60000);w.N=Nn;
    r.copy(pc).addScaledVector(up,c).addScaledVector(fd,kd).addScaledVector(up,-sqrt(Rr*Rr-kd*kd)).sub(B.p);velEn(r,vc);
    if(topa>0){const vn=vc.dot(up);if(vn<0)Nn+=min(24000,-vn*9000)}
    aplica(fz.copy(up).multiplyScalar(Nn*.72).addScaledVector(t2,Nn*.28*cu),r);
    // agarre: longitudinal con giro real de rueda, lateral amortiguado, círculo de fricción
    fd.addScaledVector(t2,-fd.dot(t2)).normalize();ld.addScaledVector(t2,-ld.dot(t2)).normalize();
    const vl=vc.dot(fd),vt=vc.dot(ld),mx=MU*Nn,mk=MASA/4,par=trac*CO.par[del?0:1];let fl=par;
    const bl=fren*9000+(ent.man&&!del?14000:0)+(abs(trac)<.02?110+(abs(va)<1.2?2600:0):0);fl-=clamp(vl*mk/dt*.35,-bl,bl);let ft=-vt*mk/dt*.28;const m=hypot(fl,ft);let pat=0;
    if(m>mx){pat=min(1,(m-mx)/mx);fl*=mx/m;ft*=mx/m}
    const obj=vl/Rr+(abs(par)>mx?Math.sign(trac)*14*min(1,(abs(par)-mx)/mx+.25):0);w.w+=(((ent.man&&!del)||fren>.8&&pat>.3?0:obj)-w.w)*min(1,dt*18);w.des=min(1,abs(w.w*Rr-vl)*.22+abs(vt)*.16);
    aplica(fz.copy(fd).multiplyScalar(fl).addScaledVector(ld,ft),r)}
  for(const l of CHOQ){punto(l,pc);const h=altura(pc.x,pc.z)-pc.y;if(h>0){r.copy(pc).sub(B.p);velEn(r,vc);const n=min(70000,h*130000+max(0,-vc.y)*6500);fz.set(clamp(-vc.x*2600,-n*.55,n*.55),n,clamp(-vc.z*2600,-n*.55,n*.55));aplica(fz,r)}}
  {const x=ASF?B.p.x-4:B.p.x*1.05,z=ASF?B.p.z+10:(B.p.z-15)*.82,d=hypot(x,z);if(d>92){const k=(d-92)*1500;F.x-=x/d*k;F.z-=z/d*k;const o=(B.v.x*x+B.v.z*z)/d;if(o>0){F.x-=x/d*o*2600;F.z-=z/d*o*2600}}}
  F.addScaledVector(B.v,-(18+B.v.length()*1.1));B.v.addScaledVector(F,dt/MASA);B.p.addScaledVector(B.v,dt);
  t1.copy(T).applyQuaternion(t4.copy(B.q).invert());t1.set(t1.x/Iv.x,t1.y/Iv.y,t1.z/Iv.z).applyQuaternion(B.q);const suel=W.filter(w=>w.g).length;B.w.addScaledVector(t1,dt).multiplyScalar(1-dt*(suel>2?.6:1.5));
  if(suel<3&&up.y>-.3){t2.copy(up).cross(EY);B.w.addScaledVector(t2,dt*(suel?2.6:4.2))}   // ayuda suave a caer sobre las ruedas
  if(up.y<.35&&B.v.length()<1.5){volc+=dt;if(volc>1.6){volc=0;coloca(B.p.x,B.p.z,Math.atan2(ade.x,ade.z))}}else volc=0;const wl=B.w.length();if(wl>7)B.w.multiplyScalar(7/wl);
  if(wl>1e-5){t4.setFromAxisAngle(t1.copy(B.w).normalize(),wl*dt);B.q.premultiply(t4).normalize()}
}
const t4=new THREE.Quaternion();

// ===== Rig: mueve los huesos en espacio del modelo =====
const coche=new THREE.Group();esc.add(coche);const cri=[];let H={},mallas={},listo=false;const abre={v:0,o:0};
const M4=()=>new THREE.Matrix4(),dl={},I4=M4(),tm=M4(),tq=new THREE.Quaternion(),uno=V(1,1,1);
const sobre=(p,eje,a,o=M4())=>o.makeRotationAxis(eje,a).premultiply(tm.makeTranslation(p.x,p.y,p.z)).multiply(M4().makeTranslation(-p.x,-p.y,-p.z));
function posa(){
  const y=W.map(w=>w.c-BAJ),st=est.dir;for(const n in H)dl[n]=null;const pv=n=>H[n].p;
  if(H.eje_F){const eje=(n,a,b)=>{const m=sobre(pv(n),EZ,Math.atan((y[a]-y[b])/(2*CO.W[0][0])));m.premultiply(M4().makeTranslation(0,(y[a]+y[b])/2,0));dl[n]=m};eje('eje_F',0,1);eje('eje_R',2,3)}      // eje rigido
  else W.forEach((w,i)=>{const n='buje_'+w.n;dl[n]=sobre(pv(n),EZ,(w.x>0?1:-1)*y[i]*.25).premultiply(M4().makeTranslation(0,y[i],0))});                     // independiente, con algo de caida
  const port=(i)=>H.eje_F?(i<2?'eje_F':'eje_R'):'buje_'+W[i].n;
  ['L','R'].forEach((L,i)=>dl['mangueta_'+L]=dl[port(i)].clone().multiply(sobre(pv('mangueta_'+L),EY,st)));
  W.forEach((w,i)=>{const n='rueda_'+w.n;dl[n]=(i<2?dl['mangueta_'+w.n[1]]:dl[port(i)]).clone().multiply(sobre(pv(n),EX,w.a||0))});
  if(H.barra_dir)dl.barra_dir=dl.eje_F.clone().multiply(M4().makeTranslation(-.225*sin(st),0,0));
  const a=abre.v*abre.v*(3-2*abre.v);dl.capo=sobre(pv('capo'),EX,-a*CO.capo);dl.porton=sobre(pv('porton'),EX,a*CO.porton);dl.puerta_L=sobre(pv('puerta_L'),EY,-a*CO.puerta);dl.puerta_R=sobre(pv('puerta_R'),EY,a*CO.puerta);dl.volante=sobre(pv('volante'),H.volante.d,st*CO.vol);
  for(const n in H){const h=H[n];if(!h.t)continue;const pa=h.eje?dl[h.eje]:I4,pb=h.te?dl[h.te]:I4,A=h.p.clone().applyMatrix4(pa),b=H[h.t].p.clone().applyMatrix4(pb);tq.setFromUnitVectors(h.d,b.sub(A).normalize());dl[n]=M4().compose(A,tq,uno).multiply(M4().makeTranslation(-h.p.x,-h.p.y,-h.p.z))}
  for(const n of ORD){const h=H[n],m=h.m.copy(dl[n]||(h.eje?dl[h.eje]:I4)).multiply(h.r);const pa=h.b.parent,pm=pa.isBone?H[pa.name].m:RAIZ;h.b.matrix.copy(tm.copy(pm).invert().multiply(m));h.b.matrix.decompose(h.b.position,h.b.quaternion,h.b.scale)}
}
let ORD=[],RAIZ=M4();
function prepara(g){
  coche.add(g.scene);g.scene.updateMatrixWorld(true);const hu=[];g.scene.traverse(o=>{if(o.isBone)hu.push(o);if(o.isMesh){o.castShadow=o.receiveShadow=true;o.frustumCulled=false;const k=/CRISTAL/.test(o.material.name);if(k){o.castShadow=false;o.material.transparent=true;o.material.depthWrite=false}(mallas[/Carroceria/.test(o.name+o.parent.name)?'car':'mec']??=[]).push(o);const m=o.material;if(m.map){m.map.anisotropy=8;m.color.setScalar(1.3)}if(k){m.opacity=.38;cri.push(o)}(mallas.mat??=new Set).add(m)}});
  RAIZ=hu.find(b=>!b.parent.isBone).parent.matrixWorld.clone();
  for(const b of hu){const r=b.matrixWorld.clone(),p=V().setFromMatrixPosition(r),n=b.name,e=r.elements;H[n]={b,r,m:M4(),p,d:V(e[4],e[5],e[6]).normalize(),eje:null}}
  for(const n in H){let q=H[n].b.parent;while(q&&q.isBone){if(/^(eje|buje|mangueta)_/.test(q.name)){H[n].eje=q.name;break}q=q.parent}}
  for(const n in H){let t=null;if(n.startsWith('link'))t='pt_'+n;else if(/^(amort|shaft).*_a$/.test(n))t='pt_'+n.slice(0,-1)+'b';else if(/^(amort|shaft).*_b$/.test(n))t='pt_'+n.slice(0,-1)+'a';if(t&&H[t]){H[n].t=t;H[n].te=H[t].eje;H[n].d.copy(H[t].p).sub(H[n].p).normalize()}}
  ORD=hu.map(b=>b.name);for(const m of mallas.mat){if(m.name==='LUZ_DEL')mLuz=m;if(m.name==='LUZ_TRAS')mTra=m}luces(false);listo=true;$('carga').remove();
}
let mLuz,mTra;const foco=new THREE.SpotLight(0xfff0d0,0,45,.62,.6,1.1);foco.position.set(0,...CO.faro);foco.target.position.set(0,.1,14);coche.add(foco,foco.target);
function luces(v){if(mLuz)mLuz.emissiveIntensity=v?3:.15;foco.intensity=v?160:0}

// ===== Polvo =====
const NP=movil?120:260,pp=new Float32Array(NP*3).fill(-99),pa=new Float32Array(NP),ps=new Float32Array(NP),pv=Array.from({length:NP},()=>V());let ip=0;const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('a',new THREE.BufferAttribute(pa,1));pg.setAttribute('s',new THREE.BufferAttribute(ps,1));
const polvo=new THREE.Points(pg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{h:{value:800},c0:{value:V(.80,.60,.40)}},vertexShader:'attribute float a,s;varying float v;uniform float h;void main(){v=a;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=min(420.,s*h/-p.z);gl_Position=projectionMatrix*p;}',fragmentShader:'varying float v;uniform vec3 c0;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c0,v*pow(max(0.,1.-d),1.5));}'}));polvo.frustumCulled=false;esc.add(polvo);
function polvea(dt){if(ASF)polvo.material.uniforms.c0.value.set(...(pistaEn(B.p.x,B.p.z)[0]<6?[.62,.62,.64]:[.80,.60,.40]));for(const w of W)if(w.g&&w.des>.12&&Math.random()<w.des*dt*70){t1.set(w.x,.05,w.z);punto(t1,pc);pp.set([pc.x+(Math.random()-.5)*.3,altura(pc.x,pc.z)+.12,pc.z],ip*3);pv[ip].copy(B.v).multiplyScalar(.25).add(V((Math.random()-.5)*1.2,.5+Math.random(),(Math.random()-.5)*1.2)).addScaledVector(ade,-w.des*1.5);pa[ip]=.42*w.des+.08;ps[ip]=.5;ip=(ip+1)%NP}
  for(let i=0;i<NP;i++)if(pa[i]>0){pa[i]=max(0,pa[i]-dt*.33);ps[i]+=dt*1.5;pv[i].multiplyScalar(1-dt*1.2);for(let k=0;k<3;k++)pp[i*3+k]+=pv[i].getComponent(k)*dt}pg.attributes.position.needsUpdate=pg.attributes.a.needsUpdate=pg.attributes.s.needsUpdate=true}

// ===== Cámara =====
let modo=0,oy=2.45,ox=-.02,quieto=0;const cp=V(5,2.5,-46),cl=V();
function camara(dt){quieto+=dt;const v=B.v.length();if(quieto>1.2&&v>1.5&&modo===0){oy=Math.atan2(sin(oy),cos(oy))*(1-min(1,dt*2.2));ox*=1-min(1,dt*2.2)}
  t1.set(0,0,1).applyQuaternion(B.q);const yaw=Math.atan2(t1.x,t1.z);for(const o of cri)o.visible=modo!==1&&$('bMec').getAttribute('aria-pressed')!=='true';
  if(modo===0||modo===3){const d=modo?4.6:CO.dist+v*.05,a=yaw+PI+oy,e=clamp((modo?.13:.30)+ox,-.05,1.4);t2.copy(B.p).add(t1.set(sin(a)*cos(e)*d,sin(e)*d+.5,cos(a)*cos(e)*d));t2.y=max(t2.y,altura(t2.x,t2.z)+.45);cp.lerp(t2,1-exp(-dt*(quieto<1?14:5.5)));cp.y=max(cp.y,suelo(cp.x,cp.z)+.35);cl.lerp(t1.copy(B.p).addScaledVector(EY,modo?-.1:.35),1-exp(-dt*12));cam.position.copy(cp);cam.up.set(0,1,0);cam.lookAt(cl)}
  else{const L=modo===1?[V(...CO.cab),V(CO.mira[0]-oy*3,CO.mira[1]-ox*3,CO.mira[2])]:[V(...CO.rueda),V(...CO.ruedaM)];cam.position.copy(punto(L[0],t1));cam.position.y=max(cam.position.y,altura(cam.position.x,cam.position.z)+.2);cam.up.set(0,1,0).applyQuaternion(B.q);cam.lookAt(punto(L[1],t2))}}
{let id=null,x,y;const c=$('c');c.addEventListener('pointerdown',e=>{id=e.pointerId;x=e.clientX;y=e.clientY;c.setPointerCapture(id)});c.addEventListener('pointermove',e=>{if(e.pointerId!==id)return;oy-=(e.clientX-x)*.006;ox=clamp(ox+(e.clientY-y)*.005,-.4,1.1);x=e.clientX;y=e.clientY;quieto=0});for(const n of['pointerup','pointercancel'])c.addEventListener(n,()=>id=null)}

// ===== Controles =====
const tec={},tac={L:0,R:0,G:0,F:0};
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey)return;const k=e.key.toLowerCase();if(/^arrow| /.test(k))e.preventDefault();if(e.repeat)return;tec[k]=1;const b={c:'bCam',v:'bMec',m:'bMalla',r:'bRes',l:'bLuz',o:'bAbrir'}[k];if(b)$(b).click()});addEventListener('keyup',e=>tec[e.key.toLowerCase()]=0);
const suelta=()=>{for(const k in tec)tec[k]=0;for(const k in tac)tac[k]=0;document.querySelectorAll('#tac .on').forEach(b=>b.classList.remove('on'))};addEventListener('blur',suelta);
for(const k in tac){const b=$('t'+k);b.addEventListener('pointerdown',e=>{e.preventDefault();b.setPointerCapture(e.pointerId);tac[k]=1;b.classList.add('on')});for(const n of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(n,()=>{tac[k]=0;b.classList.remove('on')});b.addEventListener('contextmenu',e=>e.preventDefault())}
const alt=(id,f)=>$(id).addEventListener('click',()=>{const v=$(id).getAttribute('aria-pressed')!=='true';$(id).setAttribute('aria-pressed',v);f(v);if(document.activeElement===$(id))$(id).blur()});
let lento=1;$('bCam').addEventListener('click',()=>{modo=(modo+1)%4;oy=ox=0;$('bCam').blur()});
alt('bMec',v=>mallas.car?.forEach(m=>m.visible=!v));alt('bMalla',v=>mallas.mat?.forEach(m=>{m.wireframe=v}));alt('bAbrir',v=>abre.o=+v);alt('bLuz',luces);alt('bLento',v=>lento=v?.22:1);
$('bRes').addEventListener('click',()=>{t1.set(0,0,1).applyQuaternion(B.q);coloca(B.p.x,B.p.z,Math.atan2(t1.x,t1.z));$('bRes').blur()});
let au=null;alt('bSon',v=>{if(v&&!au){try{const c=new(window.AudioContext||webkitAudioContext)(),g=c.createGain(),f=c.createBiquadFilter(),a=c.createOscillator(),b=c.createOscillator();a.type='sawtooth';b.type='square';f.type='lowpass';g.gain.value=0;a.connect(f);b.connect(f);f.connect(g);g.connect(c.destination);a.start();b.start();au={c,g,f,a,b,on:true}}catch{au=null}}if(au){au.on=v;v?au.c.resume():au.c.suspend()}});
document.addEventListener('visibilitychange',()=>{suelta();if(au)document.hidden||!au.on?au.c.suspend():au.c.resume()});

// ===== Vueltas (solo circuito) =====
const vta={t:0,k:0,mitad:false,on:false,ult:0,mejor:0};if(ASF){try{vta.mejor=+localStorage.getItem('lince-mejor')||0}catch{}}
const tf=t=>Math.floor(t/60)+':'+(t%60).toFixed(2).padStart(5,'0');
function vueltas(dt){if(!ASF)return;const[d,k]=pistaEn(B.p.x,B.p.z);if(d<9){if(k>NC*.4&&k<NC*.6)vta.mitad=true;if(vta.k>NC*.9&&k<NC*.1){if(vta.on&&vta.mitad){vta.ult=vta.t;if(!vta.mejor||vta.t<vta.mejor){vta.mejor=vta.t;try{localStorage.setItem('lince-mejor',vta.t)}catch{}}}vta.on=true;vta.t=0;vta.mitad=false}vta.k=k}if(vta.on)vta.t+=dt;
  $('vta').textContent=(vta.on?tf(vta.t):'Cruza la meta')+(vta.mejor?'  Mejor '+tf(vta.mejor):'')}
// ===== Bucle =====
const tam=()=>{const w=innerWidth,h=innerHeight;ren.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h?68:52;cam.updateProjectionMatrix();polvo.material.uniforms.h.value=h*ren.getPixelRatio()};addEventListener('resize',tam);tam();
const barras=[...document.querySelectorAll('#sus i')];let ult=0,acu=0;
function avanza(dt){const e=(a,b)=>tec[a]||tec[b]?1:0;ent.gas=max(e('arrowup','w'),tac.G);ent.fre=max(e('arrowdown','s'),tac.F);ent.gir=e('arrowleft','a')-e('arrowright','d')+tac.L-tac.R;ent.man=tec[' ']?1:0;
  acu=min(acu+dt*lento,.06);const h=1/300;while(acu>=h){paso(h);for(const w of W)w.a=((w.a||0)+w.w*h)%(2*PI);acu-=h}
  abre.v+=clamp(abre.o-abre.v,-dt*1.4,dt*1.4);posa();coche.quaternion.copy(B.q);coche.position.copy(t1.copy(CG).negate().applyQuaternion(B.q).add(B.p));if(mTra)mTra.emissiveIntensity=ent.fre?2.2:.25;polvea(dt*lento);vueltas(dt*lento)}
function pinta(dt){camara(dt);sol.target.position.copy(B.p);sol.position.copy(B.p).addScaledVector(SOL,45);cielo.position.copy(cam.position);const v=abs(B.v.dot(ade))*3.6;$('vel').textContent=Math.round(v);W.forEach((w,i)=>barras[i].style.height=clamp(w.c/REC,0,1)*100+'%');
  if(au?.on){const n=1+(v%28)/28*1.5+ent.gas*.7,t=au.c.currentTime;au.a.frequency.setTargetAtTime(34*n,t,.06);au.b.frequency.setTargetAtTime(17.2*n,t,.06);au.f.frequency.setTargetAtTime(170+420*ent.gas+90*n,t,.08);au.g.gain.setTargetAtTime(.05+.05*ent.gas,t,.08)}ren.render(esc,cam)}
function bucle(t){requestAnimationFrame(bucle);if(!listo||window.__para)return;const dt=min(.05,(t-ult)/1000||0);ult=t;avanza(dt);pinta(dt)}
const salida=()=>ASF?coloca(CP[NC-9].x,CP[NC-9].z,Math.atan2(CT[NC-9].x,CT[NC-9].z)):coloca(...CO.ini);salida();document.querySelector('h1').textContent=document.title=CO.titulo;window.__t={salida,CP,CT,NC,pistaEn,vta,B,W,ent,tec,avanza,pinta,coloca,est,altura,cam,ren,H,modo:m=>modo=m};
const hot=window.claude?.hot,ini=d=>{if(d?.p){B.p.fromArray(d.p);B.q.fromArray(d.q);modo=d.m|0}};hot?.snapshot?.(()=>({p:B.p.toArray(),q:B.q.toArray(),m:modo}));hot?.ready?hot.ready(ini):ini(hot?.data);
requestAnimationFrame(bucle);
// carga con progreso real; las texturas del GLB van por <img> para no depender de fetch(blob:)
try{const r=await fetch('tejon.glb');if(!r.ok)throw Error(r.status);const tot=+r.headers.get('content-length')||PESO(),rd=r.body.getReader(),tr=[];let n=0;for(;;){const{done,value}=await rd.read();if(done)break;tr.push(value);n+=value.length;$('barra').firstChild.style.width=min(100,n/tot*100)+'%'}
  const cib=window.createImageBitmap;window.createImageBitmap=undefined;const bu=await new Blob(tr).arrayBuffer();const g=await new GLTFLoader().parseAsync(bu,'');window.createImageBitmap=cib;prepara(g)}
catch(e){$('msg').textContent='No se ha podido cargar el coche. Recarga la página.';console.error(e)}
function PESO(){return 3.4e6}
