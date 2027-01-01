package com.heiviel.juegosambar;
import android.app.*;import android.content.*;import android.graphics.Color;import android.net.*;import android.os.*;import android.view.*;import android.webkit.*;import android.widget.Toast;import java.io.*;import java.util.*;
/** Los dos juegos dentro de la app. Se sirven desde dentro con una dirección https propia, así guardan los récords y no hay caché del navegador.
 *  Cada vez que se abre mira la web publicada. Si hay versión nueva, con wifi la baja sola y con datos espera a que se pida en el menú; la comprueba y la pone al volver al menú. */
public class Main extends Activity {
 static final String CASA="appassets.androidplatform.net",MENU="https://"+CASA+"/index.html",WEB="https://heiviel.github.io/topgun/";
 private WebView w;private volatile File dir,lista;private volatile Copia.Lista mia;private volatile boolean mirando;private volatile String estado="dia|";private long atras,ultima;
 private File raiz(){File r=new File(getFilesDir(),"web");r.mkdirs();return r;}
 private InputStream abre(File d,String p)throws IOException{return d!=null?new FileInputStream(new File(d,p)):getAssets().open("web/"+p);}
 @Override protected void onCreate(Bundle b){super.onCreate(b);getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);setVolumeControlStream(android.media.AudioManager.STREAM_MUSIC);
  try{mia=Copia.lee(abre(null,"archivos.txt"));File d=Copia.mejor(raiz(),mia.n);if(d!=null)try{mia=Copia.lee(abre(d,"archivos.txt"));dir=d;}catch(IOException e){Copia.borra(d);}}catch(IOException e){throw new RuntimeException(e);}
  w=new WebView(this);w.setBackgroundColor(Color.rgb(0x14,0x10,0x0f));w.setOverScrollMode(View.OVER_SCROLL_NEVER);w.setLongClickable(false);w.setOnLongClickListener(new View.OnLongClickListener(){public boolean onLongClick(View v){return true;}});w.setHapticFeedbackEnabled(false);
  WebSettings s=w.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setMediaPlaybackRequiresUserGesture(false);s.setUseWideViewPort(true);s.setTextZoom(100);s.setSupportZoom(false);s.setAllowFileAccess(false);s.setAllowContentAccess(false);s.setCacheMode(WebSettings.LOAD_NO_CACHE);
  w.addJavascriptInterface(new Puente(),"App");w.setWebChromeClient(new WebChromeClient());w.setWebViewClient(new WebViewClient(){
   @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){Uri u=r.getUrl();if(!CASA.equals(u.getHost()))return null;String p=u.getPath();p=p==null||p.length()<2?"index.html":p.substring(1);if(p.endsWith("/"))p+="index.html";
    if(p.equals("index.html")&&lista!=null)estrena();Map<String,String> h=new HashMap<>();h.put("Cache-Control","no-store");
    if(p.contains(".."))return new WebResourceResponse("text/plain","UTF-8",404,"No",h,new ByteArrayInputStream(new byte[0]));try{return new WebResourceResponse(tipo(p),p.matches(".*\\.(html|json|txt|js|css|webmanifest)")?"UTF-8":null,200,"OK",h,abre(dir,p));}catch(IOException e){return new WebResourceResponse("text/plain","UTF-8",404,"No",h,new ByteArrayInputStream(new byte[0]));}}
   /* de Android 7 en adelante; sin @Override porque se compila con la biblioteca de Android 6 */ public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){Uri u=r.getUrl();if(CASA.equals(u.getHost()))return false;if(r.isForMainFrame()&&("https".equals(u.getScheme())||"http".equals(u.getScheme())))try{startActivity(new Intent(Intent.ACTION_VIEW,u));}catch(ActivityNotFoundException e){}return true;}});
  setContentView(w);entera();if(b==null||w.restoreState(b)==null)w.loadUrl(MENU);}
 private static String tipo(String p){return p.endsWith(".html")?"text/html":p.endsWith(".json")?"application/json":p.endsWith(".webmanifest")?"application/manifest+json":p.endsWith(".js")?"text/javascript":p.endsWith(".jpg")?"image/jpeg":p.endsWith(".png")?"image/png":p.endsWith(".woff2")?"font/woff2":"application/octet-stream";}
 private synchronized void estrena(){File d=lista;if(d==null)return;try{Copia.Lista l=Copia.lee(abre(d,"archivos.txt"));mia=l;dir=d;}catch(IOException e){}lista=null;estado="dia|";}
 private boolean enMenu(){String u=w.getUrl();return u==null||(Uri.parse(u).getPath()+"").matches("/?|/index\\.html");}
 /** Mira si hay versión nueva. Lo que pasa se cuenta en `estado`, que el menú enseña. pide = lo ha pedido el usuario: entonces baja también con datos móviles. */
 private synchronized void mira(final boolean pide){if(mirando||lista!=null||!pide&&System.currentTimeMillis()-ultima<15000)return;final ConnectivityManager c=(ConnectivityManager)getSystemService(CONNECTIVITY_SERVICE);mirando=true;ultima=System.currentTimeMillis();estado="busca|";final File d=dir;final Copia.Lista m=mia;
  new Thread(){public void run(){File f=null;try{Copia.Lista p=Copia.publicada(WEB);if(p.n<=m.n)estado="dia|";else if(!pide&&c!=null&&c.isActiveNetworkMetered())estado="hay|"+p.v;else{estado="baja|0";f=Copia.actualiza(WEB,raiz(),p,m,new Copia.Base(){public InputStream abre(String q)throws IOException{return Main.this.abre(d,q);}},new Copia.Avance(){public void va(long b){estado="baja|"+b/1000000;}});estado="lista|"+p.v;}}
   catch(java.net.UnknownHostException e){estado="red|";}catch(Exception e){estado="fallo|"+e.getClass().getSimpleName()+" "+e.getMessage();android.util.Log.w("Juegos","Sin actualizar: "+e);}mirando=false;if(f==null)return;lista=f;runOnUiThread(new Runnable(){public void run(){if(isFinishing())return;if(enMenu()){aviso("Versión nueva instalada");w.loadUrl(MENU);}else aviso("Hay versión nueva: la tendrás al volver al menú de juegos");}});}}.start();}
 /** Lo que el menú puede pedir a la app (window.App). Solo se cargan páginas propias. */
 public final class Puente{@JavascriptInterface public String estado(){return estado;}@JavascriptInterface public void busca(){mira(true);}}
 private void aviso(String t){Toast.makeText(this,t,Toast.LENGTH_LONG).show();}
 private void entera(){getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);}
 @Override public void onWindowFocusChanged(boolean f){super.onWindowFocusChanged(f);if(f)entera();}
 @Override protected void onResume(){super.onResume();w.onResume();w.resumeTimers();w.requestFocus();entera();mira(false);}
 @Override protected void onPause(){w.onPause();w.pauseTimers();super.onPause();}
 @Override protected void onSaveInstanceState(Bundle b){super.onSaveInstanceState(b);w.saveState(b);}
 @Override protected void onDestroy(){w.resumeTimers();w.destroy();super.onDestroy();}
 @Override public void onBackPressed(){if(enMenu()){super.onBackPressed();return;}long t=SystemClock.uptimeMillis();if(t-atras<2500){atras=0;w.loadUrl(MENU);}else{atras=t;aviso("Pulsa atrás otra vez para salir al menú de juegos");}}
}
