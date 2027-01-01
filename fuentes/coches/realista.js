// Sombreado realista: luz lineal, sombras suaves, reflejos del cielo y niebla con el mismo sol
const VY='varying vec3 vW,vN,vC;varying vec2 vU;';
export const CREAL=`uniform vec4 uCa;uniform float uCy;
const vec3 SOLC=vec3(3.5,2.55,1.62);
float fb3(vec2 p){return vn(p)*.55+vn(p*2.17+4.1)*.29+vn(p*4.7+9.3)*.16;}
vec3 cie(vec3 d){float s=max(dot(d,uSun),0.),y=max(d.y,0.);float h=max(dot(normalize(vec3(d.x,.0001,d.z)),normalize(vec3(uSun.x,0.,uSun.z))),0.);vec3 c=mix(mix(vec3(.50,.55,.64),vec3(1.10,.76,.47),h*h*h),vec3(.13,.24,.47),smoothstep(-.02,.55,y));return c+vec3(1.1,.70,.34)*(pow(s,24.)*.32+pow(s,260.)*.9);}
vec3 nie(vec3 c,vec3 w){vec3 d=w-cameraPosition;float l=length(d);d/=l;float f=1.-exp(-pow(l/1250.,1.35)*exp(-max(w.y,0.)*.004));return mix(c,cie(normalize(vec3(d.x,.03,d.z)))*.92,f);}
float som2(vec3 w,vec3 n){vec4 p=uSM*vec4(w+n*.06,1.);vec3 q=p.xyz*.5+.5;vec2 b=abs(q.xy-.5);float m=max(b.x,b.y);if(m>.5||q.z>1.)return 0.;float a=h21(gl_FragCoord.xy)*6.283,s=0.;mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a));vec2 o;
 for(int i=0;i<8;i++){float k=float(i);o=R*vec2(cos(k*2.4),sin(k*2.4))*sqrt((k+.5)/8.)*.0011;s+=step(texture2D(uSh,q.xy+o).r+.0009,q.z);}return s/8.*(1.-smoothstep(.40,.5,m));}
float nub(vec3 w){return 1.-.72*smoothstep(.50,.68,vn(w.xz/190.+uT*.012)*.65+vn(w.xz/70.)*.35);}
/* sombra de contacto bajo el coche */
float con(vec3 w){vec3 d=w-uCa.xyz;float c=cos(uCy),s=sin(uCy);vec2 q=vec2(d.x*c-d.z*s,d.x*s+d.z*c)/vec2(1.15,uCa.w+.25);return 1.-.72*(1.-smoothstep(.45,1.25,length(q)))*(1.-smoothstep(.0,1.6,abs(d.y+.4)));}
vec3 amb(vec3 n){return mix(vec3(.30,.235,.17),vec3(.46,.56,.76),n.y*.5+.5)*.80;}
vec3 far(vec3 w,vec3 n){if(uF<=0.)return vec3(0.);vec3 e=w-uFp;float l=length(e);e/=l;return vec3(1.,.86,.62)*uF*5.*smoothstep(.80,.97,dot(e,uFd))*max(dot(n,-e)+.15,0.)*max(0.,1.-l/45.)/(1.+l*.12);}
/* a en sRGB; t = luz que atraviesa (hojas, hierba) */
vec3 luz(vec3 a,vec3 n,vec3 w,float ao,float t){a*=a;float o=1.-som2(w,n),d=dot(n,uSun);vec3 v=normalize(cameraPosition-w);float L=max(d,0.)+t*(.30*max(0.,.6-d)+.75*pow(max(dot(-v,uSun),0.),3.));return a*(SOLC*L*o*nub(w)+amb(n)*ao+far(w,n));}
vec3 rug(vec3 n,vec2 p,float s,float k){float e=.12,a=vn(p*s),b=vn(p*s+vec2(e,0.)),c=vn(p*s+vec2(0.,e));return normalize(n+vec3(a-b,0.,a-c)*k);}
`;
export const RTer=VY+`void main(){vec3 n=normalize(vN);float d=distance(cameraPosition,vW),ce=1.-smoothstep(25.,120.,d);vec2 p=vW.xz;
 float g=vn(p*.8),g2=mix(.5,vn(p*4.1),ce),g3=mix(.5,vn(p*15.),1.-smoothstep(8.,45.,d)),m=fb3(p/46.),h=g*.45+g2*.33+g3*.22,y=vW.y+(m-.5)*22.;
 vec3 hi=mix(vec3(.345,.365,.205),vec3(.535,.475,.305),smoothstep(.30,.72,m+(g-.5)*.35));hi*=.70+.60*h;hi=mix(hi,vec3(.47,.37,.25)*(.7+.6*h),smoothstep(.62,.82,g*.6+g2*.4)*.55);
 vec3 ho=mix(vec3(.42,.27,.16),vec3(.66,.42,.20),smoothstep(.35,.75,g2*.6+g3*.4))*(.75+.5*h);vec3 c=mix(hi,ho,smoothstep(-.10,.25,vU.x+(g-.5)*.3)*.85);
 float es=vn(vec2(p.x+p.y,vW.y*3.2)/6.)*.5+vn(vec2(p.x-p.y,vW.y*2.)/2.3)*.3+g2*.2;vec3 r=mix(vec3(.38,.355,.335),vec3(.62,.58,.54),es);float ro=max(smoothstep(.87,.74,n.y+(h-.5)*.14),smoothstep(84.,116.,y));c=mix(c,r,ro);
 float ni=smoothstep(116.,134.,y)*smoothstep(.55,.72,n.y+(h-.5)*.1);c=mix(c,vec3(.93,.95,.98),ni);
 vec3 ar=vec3(.76,.68,.53)*(.82+.32*h);ar*=mix(.62,1.,smoothstep(.05,.9,vW.y));float pl=1.-smoothstep(1.0,2.4,vW.y+(g-.5)*1.2);c=mix(c,ar,pl);
 vec3 gr=mix(vec3(.40,.34,.27),vec3(.60,.54,.46),g3*.6+g2*.4);float bo=1.-smoothstep(.2,2.9,vU.y+(h-.5)*2.6);c=mix(c,gr,bo);
 n=rug(n,p,4.1,.55*ce*(1.-ni)*(.6+ro));n=rug(n,p,15.,.45*(1.-smoothstep(6.,30.,d)));n=rug(n,p,.35,.35*(1.-pl)*(1.-bo));
 gl_FragColor=vec4(nie(luz(c,n,vW,(.72+.4*h)*con(vW),0.),vW),1.);}`;
export const RArb=VY+`uniform sampler2D uHo;void main(){vec3 n=normalize(vN);float d=distance(cameraPosition,vW);float l=dot(vC,vec3(.35,.5,.15));vec3 a=mix(vec3(l),vC,.70)*.86;
 if(vU.x>3.){vec4 t=texture2D(uHo,vU-4.);if(t.r<mix(.5,.28,smoothstep(40.,200.,d)))discard;a*=.62+.62*t.g;a*=.86+.28*vn(vW.xz*.9+vW.y);float ao=mix(.34,1.05,smoothstep(-.75,.75,n.y));gl_FragColor=vec4(nie(luz(a,n,vW,ao,.75),vW),1.);return;}
 float g=vn(vW.xz*3.+vW.y*2.)*.5+vn(vec2(vW.x+vW.z,vW.y*.35)*13.)*.5;a*=.66+.62*g;n=normalize(n+(vec3(vn(vW.yz*5.),vn(vW.xz*5.),vn(vW.xy*5.))-.5)*.7);gl_FragColor=vec4(nie(luz(a,n,vW,.55+.35*n.y+.2*g,0.),vW),1.);}`;
export const RObj=VY+`void main(){vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;float l=dot(vC,vec3(.35,.5,.15)),g=vn((vW.xz+vW.y)*2.2)*.5+vn(vec2(vW.x-vW.z,vW.y)*9.)*.5,z=vn(vec2(vW.x+vW.z,vW.y*.3)*1.4);vec3 a=mix(vec3(l),vC,.80)*.92;if(vC.b>.245&&vC.b<.255&&vC.r<.13){vec3 v=normalize(cameraPosition-vW),R=reflect(-v,n);gl_FragColor=vec4(nie(vec3(.012,.016,.02)+cie(normalize(vec3(R.x,abs(R.y),R.z)))*(.10+.9*pow(1.-max(dot(n,v),0.),5.)),vW),1.);return;}a*=.80+.26*g;a*=1.-.22*smoothstep(.55,.8,z);n=normalize(n+(vec3(vn(vW.yz*11.),vn(vW.xz*11.),vn(vW.xy*11.))-.5)*.16);
 gl_FragColor=vec4(nie(luz(a,n,vW,.62+.3*n.y+.1,0.),vW),1.);}`;
export const RPuf=VY+`void main(){vec3 n=normalize(vN),v=normalize(cameraPosition-vW);float f=max(dot(n,v),0.);gl_FragColor=vec4(nie(vC*vC*(SOLC*.42*nub(vW)+amb(n)),vW),pow(f,2.2)*.30*smoothstep(.3,2.5,distance(cameraPosition,vW)));}`;
export const RVia=`varying vec3 vW,vN;varying vec3 q;uniform float tp,uL;void main(){vec3 n=normalize(vN);float d=distance(cameraPosition,vW),ce=1.-smoothstep(12.,70.,d),a=abs(q.x),aa=max(fwidth(q.x),.012);vec2 p=vW.xz;float g=mix(.5,vn(p*28.),ce)*.5+mix(.5,vn(p*61.),ce)*.5,m=fb3(p*.22),e=vn(p*1.7)*.6+vn(p*5.3)*.4;vec3 c;float br=0.;
 if(tp<.5){c=vec3(.335,.325,.32)*(.80+.40*g)*(.84+.32*m);c*=1.-.16*(1.-smoothstep(.25,.75,abs(a-1.75)));c*=1.-.20*smoothstep(.60,.66,vn(p*.31+7.))*smoothstep(.45,.55,vn(p*.9));
  float us=smoothstep(.24,.48,e+g*.2);float bl=(1.-smoothstep(.08,.08+aa,abs(a-4.75)))*us,am=(1.-smoothstep(.07,.07+aa,a))*step(fract(q.y/9.),.5)*us;c=mix(c,vec3(.80,.79,.75),bl*.88);c=mix(c,vec3(.80,.60,.24),am*.88);
  if(q.y<4.){float k=mod(floor(q.x/1.1)+floor(q.y),2.);c=mix(c,mix(vec3(.13),vec3(.84),k),us*.9);}
  if(a>5.0&&e+.25*g<(a-5.0)*2.2)discard;br=.16;}
 else if(tp>1.5){if(tp<2.5){c=vec3(.235,.232,.238)*(.82+.36*g)*(.88+.24*m);float ru=(1.-smoothstep(.25,.95,abs(abs(q.x-q.z)-.85)))*(.55+.45*vn(vec2(q.x*3.,q.y*.05)));c*=1.-.42*ru;float ay=max(fwidth(q.y),.02),l=1.-smoothstep(.13,.13+aa,abs(a-7.12));
   for(int k=0;k<4;k++){float y=q.y-(uL-9.-float(k)*8.+2.7),x=abs(q.x-(mod(float(k),2.)<.5?3.4:-3.4));l=max(l,(1.-smoothstep(1.4,1.4+aa,x))*(1.-smoothstep(.10,.10+ay,abs(y))));l=max(l,(1.-smoothstep(.10,.10+aa,abs(x-1.4)))*step(y,0.)*step(-1.4,y));}
   c=mix(c,vec3(.80,.79,.76),l*(.72+.28*smoothstep(.2,.5,e+g*.3)));if(q.y<1.9)c=mix(vec3(.10),vec3(.82),mod(floor(q.x/.95)+floor(q.y/.95),2.));br=.20;}
  else if(tp<3.5){float pi=vn(p*9.)*.5+vn(p*23.)*.5;c=mix(vec3(.50,.43,.34),vec3(.72,.65,.54),mix(.5,pi,ce))*(.72+.5*e);float su=sin(q.z*6.5+(e-.5)*3.);c*=.90+.12*su;n=normalize(n+vec3(0.,0.,.10*su*ce));n=rug(n,p,7.,.9*ce);if(e+.3*g<1.-q.z*1.6)discard;}
  else{c=vec3(.40,.395,.385)*(.82+.36*g)*(.86+.28*m);c*=1.-.25*smoothstep(.62,.74,vn(p*.5+3.));float l=(1.-smoothstep(.08,.08+aa,abs(q.x-.4)))+(1.-smoothstep(.06,.06+aa,abs(q.x-8.5)))*step(fract(q.y/4.),.5);c=mix(c,vec3(.80,.79,.75),clamp(l,0.,1.)*.85);br=.12;}}
 else{float r=1.-smoothstep(.2,.62,abs(a-1.05));c=mix(vec3(.55,.44,.32),vec3(.46,.355,.25),r)*(.74+.5*(g*.5+e*.5));c=mix(c,vec3(.42,.42,.22)*(.7+.6*g),(1.-smoothstep(.18,.55,a))*smoothstep(.35,.6,e));if(a>2.1&&e<(a-2.1)*.85)discard;n=rug(n,p,3.,.5*ce);}
 n=rug(n,p,28.,.30*ce);vec3 v=normalize(cameraPosition-vW);vec3 L=luz(c,n,vW,(.80+.2*g)*con(vW),0.);float fr=pow(1.-max(dot(n,v),0.),5.);vec3 r=reflect(-v,n);r.y=abs(r.y);L+=br*(cie(r)*fr*1.4+SOLC*pow(max(dot(normalize(v+uSun),n),0.),38.)*.55*(1.-som2(vW,n))*nub(vW));gl_FragColor=vec4(nie(L,vW),1.);}`;
export const RAgu=`varying float vD;varying vec3 vW;float ol(vec2 p){float t=uT;return vn(p*.35+vec2(t*.25,t*.1))*.9+vn(p*.9-vec2(t*.3,-t*.35))*.45+vn(p*2.3+vec2(t*.7,-t*.5))*.18+vn(p*5.1-t*.9)*.07;}
 void main(){vec2 p=vW.xz;vec3 v=cameraPosition-vW;float l=length(v);v/=l;float e=.08+l*.002,k=.42/(1.+l*.010),a=ol(p),b=ol(p+vec2(e,0.)),c=ol(p+vec2(0.,e));vec3 n=normalize(vec3((a-b)/e*k*.5,1.,(a-c)/e*k*.5));
 float f=.025+.975*pow(1.-max(dot(n,v),0.),5.);vec3 r=reflect(-v,n);r.y=abs(r.y);float s=1.-.8*(1.-nub(vW));vec3 fo=mix(vec3(.30,.27,.17),vec3(.035,.12,.125),smoothstep(.1,2.2,vD));fo=mix(fo,vec3(.012,.045,.075),smoothstep(2.,12.,vD))*1.25;
 vec3 x=mix(fo,cie(r),f)+SOLC*pow(max(dot(normalize(v+uSun),n),0.),420.)*7.*s;float es=smoothstep(.42,.05,vD+(vn(p*1.6+uT*.25)-.5)*.5)*smoothstep(.35,.7,vn(p*4.+uT*.2)*.6+vn(p*11.)*.4);x=mix(x,vec3(.95,.92,.86),es*.75);gl_FragColor=vec4(nie(x,vW),1.);}`;
export const RCie=`varying vec3 vP;float f5(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=vn(p)*a;p=p*2.03+vec2(1.7,9.2);a*=.5;}return s;}
 void main(){vec3 d=normalize(vP);vec3 c=cie(d);if(d.y>.0){vec2 p=d.xz/(d.y+.13)*.95+uT*.003;float q=f5(p),q2=f5(p+uSun.xz*.10),m=smoothstep(.47,.70,q)*smoothstep(.0,.14,d.y),s=max(dot(d,uSun),0.);float il=clamp(.55+(q-q2)*5.,0.,1.);vec3 k=mix(vec3(.36,.36,.44),vec3(1.32,1.05,.82),il);k=mix(k,k*.72,smoothstep(.62,.85,q));k+=vec3(1.4,.9,.5)*pow(s,10.)*(1.-m)*.7;c=mix(c,k,m*.90);float ci=smoothstep(.50,.80,f5(p*vec2(.35,1.3)+20.))*.28*smoothstep(.05,.3,d.y);c=mix(c,vec3(1.05,.95,.88),ci*(1.-m));}
 c+=vec3(22.,15.,8.)*smoothstep(.99955,.99985,dot(d,uSun));gl_FragColor=vec4(c,1.);}`;
export const RCar=`varying vec3 vW,vN;varying vec2 vU;uniform sampler2D tx,rm;uniform float em,gl;
 float D(float nh,float r){float a=r*r,q=nh*nh*(a*a-1.)+1.;return a*a/(3.1416*q*q);}
 vec3 ent(vec3 r,float ru){vec3 s=cie(normalize(vec3(r.x,max(r.y,.02),r.z)));float nb=smoothstep(.45,.68,vn(r.xz/(max(r.y,0.)+.25)*1.6)*.6+vn(r.xz/(max(r.y,0.)+.25)*4.)*.4)*(1.-ru);s=mix(s,vec3(1.05,.88,.74),nb*.55*step(0.,r.y));vec3 g=mix(vec3(.13,.115,.095),vec3(.20,.15,.10),r.y+1.);return mix(g,s,smoothstep(-.10-ru*.5,.06+ru*.5,r.y));}
 void main(){vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;vec3 v=normalize(cameraPosition-vW),r=reflect(-v,n),h=normalize(v+uSun);float nv=max(dot(n,v),.001),nl=max(dot(n,uSun),0.),nh=max(dot(n,h),0.),o=(1.-som2(vW,n))*nub(vW),fr=pow(1.-nv,5.);
 if(gl>.5){float f=.05+.95*fr;vec3 c=ent(r,0.)*f+SOLC*min(D(nh,.09),60.)*.05*nl*o;gl_FragColor=vec4(c/(max(.22+.7*f,.01)),.22+.7*f);return;}
 vec4 q=texture2D(rm,vU);vec3 a=texture2D(tx,vU).rgb;a*=a;float ru=clamp(q.g,.08,1.),me=q.b,ao=mix(.55,1.,q.r)*(.55+.45*smoothstep(-1.,.4,n.y+vW.y-uCa.y));vec3 F0=mix(vec3(.04),a,me);
 float sat=max(a.r,max(a.g,a.b))-min(a.r,min(a.g,a.b)),cc=smoothstep(.62,.34,ru)*(1.-me);
 vec3 L=a*(1.-me)*(SOLC*nl*o+amb(n)*ao+far(vW,n));vec3 F=F0+(max(vec3(1.-ru),F0)-F0)*fr;L+=ent(r,ru)*F*ao*(1.-ru*.55);L+=SOLC*nl*o*min(D(nh,max(ru,.18)),14.)*F0*.8;
 L+=cc*(ent(r,.05)*(.04+.75*fr)*ao+SOLC*nl*o*min(D(nh,.12),40.)*.045);L+=em*em*(a*5.+.10)*2.;gl_FragColor=vec4(nie(L,vW),1.);}`;
export const VHie=`attribute vec4 pt;attribute float tn,tz;varying vec3 vW;varying vec3 vK;varying float vH;uniform float uT;void main(){float d=distance(cameraPosition.xz,pt.xz),k=pt.w*(1.-smoothstep(19.,30.,d));float a=tn*6.283,c=cos(a),s=sin(a);vec3 p=position*k;p.xz=mat2(c,-s,s,c)*p.xz;vH=position.y/.34;float w=sin(uT*1.9+pt.x*.45+pt.z*.3)*.5+sin(uT*3.7+pt.x*1.1)*.25;p.x+=w*.07*vH*vH*k;p+=pt.xyz;vW=p;vK=mix(vec3(.43,.45,.25),vec3(.68,.59,.37),fract(tn*7.3)*.55+tz*.45);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
export const RHie=`varying vec3 vW;varying vec3 vK;varying float vH;void main(){gl_FragColor=vec4(nie(luz(vK*(.60+.45*vH),vec3(0.,1.,0.),vW,(.45+.6*vH)*con(vW),.8*vH),vW),1.);}`;
export const PREAL=`varying vec2 u;uniform sampler2D c,b;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 vec3 aces(vec3 x){return clamp(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec3 k=texture2D(c,u).rgb+texture2D(b,u).rgb*.55;vec2 q=u-.5;k*=1.-dot(q,q)*.45;k=aces(k*.70);k=pow(k,vec3(1./2.2));k=mix(vec3(dot(k,vec3(.3,.59,.11))),k,.97);gl_FragColor=vec4(k+(h(gl_FragCoord.xy)-.5)/200.,1.);}`;
export const BLO=`varying vec2 u;uniform sampler2D c;uniform vec2 d;uniform float um;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){float g=exp(-float(i*i)/14.);vec3 k=texture2D(c,u+d*float(i)).rgb;k=min(max(k-um,0.),vec3(6.));s+=k*g;w+=g;}gl_FragColor=vec4(s/w,1.);}`;
