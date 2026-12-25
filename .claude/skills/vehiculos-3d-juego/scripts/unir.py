import base64,re,subprocess,sys;NOMBRE,SALIDA=sys.argv[1],sys.argv[2]
s=open('web/juego.js',encoding='utf-8').read()
i=s.index("try{const r=await fetch('tejon.glb')");j=s.index("const cib=window.createImageBitmap")
s=s[:i]+"try{await new Promise(r=>setTimeout(r,60));const b64=atob($('glb').textContent.trim()),u8=new Uint8Array(b64.length);for(let i=0;i<u8.length;i++)u8[i]=b64.charCodeAt(i);$('barra').firstChild.style.width='60%';\n  "+s[j:]
s=s.replace("const bu=await new Blob(tr).arrayBuffer();","const bu=u8.buffer;").replace("function PESO(){return 3.4e6}","")
assert "fetch('" not in s
s='window.COCHE='+repr(NOMBRE)+';\n'+s   # tras los import: esbuild los sube
open('src.js','w',encoding='utf-8',newline='\n').write(s)
subprocess.run("npx esbuild src.js --bundle --format=esm --minify --legal-comments=inline --charset=utf8 --outfile=b.js",shell=True,check=True)
js=open('b.js',encoding='utf-8').read().replace('</script','<\\/script')
h=open('web/index.html',encoding='utf-8').read()
f=''.join("@font-face{font-family:'Barlow Condensed';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,base64.b64encode(open(f'node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-{w}-normal.woff2','rb').read()).decode()) for w in(500,700))
h,n1=re.subn(r'<link rel="stylesheet"[^>]*>',lambda m:'<style>'+f+'</style>',h);h,n2=re.subn(r'<script type="importmap">.*?</script>\n','',h,flags=re.S)
a='<script type="module" src="juego.js"></script>';assert n1==1 and n2==1 and a in h
h=h.replace(a,'<script type="text/plain" id="glb">'+base64.b64encode(open('out/'+NOMBRE+'.glb','rb').read()).decode()+'</script>\n<script type="module">'+js+'</script>')
open(SALIDA,'w',encoding='utf-8',newline='\n').write(h);print(len(h)/1e6,'MB')
