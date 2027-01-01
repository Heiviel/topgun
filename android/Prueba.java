package com.heiviel.juegosambar;
import java.io.*;import java.nio.file.*;
/** Prueba en el ordenador de las actualizaciones. Uso: Prueba http://servidor/ carpetaVieja carpetaTemporal */
public class Prueba{public static void main(String[] a)throws Exception{final Path v=Paths.get(a[1]);File r=new File(a[2]);r.mkdirs();final int[] loc={0};Copia.Base b=new Copia.Base(){public InputStream abre(String p)throws IOException{loc[0]++;return Files.newInputStream(v.resolve(p));}};Copia.Lista m=Copia.lee(b.abre("archivos.txt"));loc[0]=0;try{File f=Copia.actualiza(a[0],r,m,b);System.out.println((f==null?"nada nuevo":"nueva "+f.getName())+" · de dentro "+loc[0]+" · mejor "+(Copia.mejor(r,m.n)));}catch(IOException e){System.out.println("rechazada: "+e.getMessage()+" · mejor "+Copia.mejor(r,m.n));}}}
