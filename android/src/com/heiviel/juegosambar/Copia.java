package com.heiviel.juegosambar;
import java.io.*;import java.net.*;import java.security.MessageDigest;import java.util.*;
/** Copia de la web publicada. Sin nada de Android, para poder probarla en el ordenador (ver Prueba.java).
 *  archivos.txt: primera línea «número versión»; las demás, «sha256 ruta». Una copia solo vale entera y comprobada. */
final class Copia {
 static final class Lista{long n;String v="";final LinkedHashMap<String,String> f=new LinkedHashMap<>();String texto="";}
 interface Base{InputStream abre(String ruta)throws IOException;}
 interface Avance{void va(long bytes);}
 static Lista lee(InputStream i)throws IOException{Lista l=new Lista();l.texto=new String(todo(i,1<<20),"UTF-8");String[] r=l.texto.split("\n");String[] c=r[0].trim().split(" ",2);try{l.n=Long.parseLong(c[0]);}catch(NumberFormatException e){throw new IOException("lista no válida");}l.v=c.length>1?c[1]:"";
  for(int k=1;k<r.length;k++){String t=r[k].trim();if(t.isEmpty())continue;int e=t.indexOf(' ');String h=e==64?t.substring(0,64):"",p=e>0?t.substring(e+1):"";if(!h.matches("[0-9a-f]{64}")||!p.matches("[A-Za-z0-9_./-]+")||p.startsWith("/")||p.contains(".."))throw new IOException("lista no válida");l.f.put(p,h);}if(l.f.isEmpty())throw new IOException("lista vacía");return l;}
 private static byte[] todo(InputStream i,int max)throws IOException{try{ByteArrayOutputStream o=new ByteArrayOutputStream();byte[] b=new byte[16384];int n;while((n=i.read(b))>0){o.write(b,0,n);if(o.size()>max)throw new IOException("demasiado grande");}return o.toByteArray();}finally{i.close();}}
 static InputStream red(String u)throws IOException{HttpURLConnection c=(HttpURLConnection)new URL(u).openConnection();c.setConnectTimeout(15000);c.setReadTimeout(30000);c.setUseCaches(false);if(c.getResponseCode()!=200){c.disconnect();throw new IOException("respuesta "+c.getResponseCode());}return c.getInputStream();}
 /** La lista publicada ahora mismo; pesa 1 kB, así que se puede mirar siempre. */
 static Lista publicada(String web)throws IOException{return lee(red(web+"archivos.txt?t="+System.currentTimeMillis()));}
 /** Deja la versión publicada w en raiz/NÚMERO y devuelve esa carpeta; null si no es más nueva que la copia en uso. Lo que no ha cambiado se coge de la copia en uso. */
 static File actualiza(String web,File raiz,Lista w,Lista mia,Base uso,Avance av)throws Exception{String s="?t="+System.currentTimeMillis();if(w.n<=mia.n)return null;long[] van={0};File fin=new File(raiz,String.valueOf(w.n)),tmp=new File(raiz,"bajando");if(new File(fin,"archivos.txt").isFile())return fin;borra(tmp);borra(fin);
  for(Map.Entry<String,String> e:w.f.entrySet()){String p=e.getKey(),h=e.getValue();File d=new File(tmp,p);d.getParentFile().mkdirs();boolean igual=h.equals(mia.f.get(p));InputStream i=igual?uso.abre(p):red(web+p+s);String g=guarda(i,d,igual?null:av,van);if(!g.equals(h))throw new IOException("no coincide "+p);}
  try(OutputStream o=new FileOutputStream(new File(tmp,"archivos.txt"))){o.write(w.texto.getBytes("UTF-8"));}if(!tmp.renameTo(fin))throw new IOException("no se pudo guardar");return fin;}
 private static String guarda(InputStream i,File d,Avance av,long[] van)throws Exception{MessageDigest m=MessageDigest.getInstance("SHA-256");try(OutputStream o=new BufferedOutputStream(new FileOutputStream(d))){byte[] b=new byte[65536];int n;while((n=i.read(b))>0){m.update(b,0,n);o.write(b,0,n);if(av!=null)av.va(van[0]+=n);}}finally{i.close();}StringBuilder s=new StringBuilder();for(byte x:m.digest())s.append(String.format("%02x",x));return s.toString();}
 /** La copia bajada más nueva que la de dentro de la app; borra las demás. */
 static File mejor(File raiz,long dentro){File r=null;long n=dentro;File[] l=raiz.listFiles();if(l==null)return null;for(File f:l)try{long k=Long.parseLong(f.getName());if(k>n&&new File(f,"archivos.txt").isFile()){n=k;r=f;}}catch(NumberFormatException e){}for(File f:l)if(!f.equals(r))borra(f);return r;}
 static void borra(File f){File[] l=f.listFiles();if(l!=null)for(File x:l)borra(x);f.delete();}
}
