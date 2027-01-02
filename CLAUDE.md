# Banco de pruebas: Vuelo Ámbar y Ruta Ámbar

Juegos web en 3D (three.js) con dos estilos a elegir: **pixel art** y **realista**. Se publican con GitHub Pages desde `main` en https://heiviel.github.io/topgun/. Todo lo que llega a `main` sale en la web en uno o dos minutos.

## Mapa
| Ruta | Qué es | ¿Se edita a mano? |
|---|---|---|
| `index.html` | Menú de juegos | Sí |
| `aviones/index.html` | Vuelo Ámbar entero, en un archivo | Sí, salvo las líneas `nave-…`, que las pone `npm run naves` |
| `fuentes/naves/` | Código de Blender de las naves (Vencejo) | Sí |
| `coches/index.html` | Ruta Ámbar montado (22,7 MB) | **No**: lo genera `npm run coches` |
| `fuentes/coches/juego.js` | Mundo, física, rig, cámaras, controles, estilo pixel art | Sí |
| `fuentes/coches/piloto.js` | Brazos y manos del piloto en la vista interior. Se pega en `/*PILOTO*/` | Sí |
| `fuentes/coches/ayuda.js` | Modos de conducción fácil y deportiva. Se pega en `/*AYUDA*/` | Sí |
| `fuentes/coches/carrera.js` | Modo carrera. No es un módulo: se pega en `juego.js` donde pone `/*CARRERA*/` | Sí |
| `fuentes/coches/circuito.js` | Circuito de carreras. Se pega en dos huecos: `/*CIRCUITO*/` (trazado y terreno) y `/*ESCENARIO*/` (decorado) | Sí |
| `fuentes/coches/realista.js` | Sombreadores del estilo realista | Sí |
| `fuentes/coches/pagina.html` | HTML, CSS y menús | Sí |
| `fuentes/coches/modelos/*.glb` | Coches aligerados que van dentro del juego | No: `npm run modelos` |
| `fuentes/coches/orix/` | Código de Blender del Órix (modelo, pintura, horneado, comprobaciones) | Sí |
| `android/` | App de Android (APK) con los dos juegos dentro | Sí |
| `version.json`, `archivos.txt` | Versión y huellas de lo publicado; los lee la web y la APK | No: `npm run version` |
| `fuentes/herramientas/` | Montar, aligerar, probar y servir | Sí |
| `modelos/` | `.blend` y `.glb` completos. Solo en local, fuera de git | Se regeneran con la skill |
| `.claude/skills/vehiculos-3d-juego/` | Método y scripts para modelar coches en Blender | Sí |
| `tejon/`, `lince/` | Redirecciones de los enlaces antiguos: no borrar | No |
| `trabajo/` | Pruebas y capturas, fuera de git | Desechable |

## Órdenes
```
npm install          # una vez (Node 20 o más)
npm run coches       # monta coches/index.html
npm run probar       # abre los juegos sin conexión, conduce una vuelta con cada coche y deja capturas
npm run version      # pone la versión nueva en el menú y los juegos
npm run apk          # monta trabajo/apk/Juegos-Ambar.apk (herramientas en android/montar.sh)
npm run ver          # http://localhost:8080 y la IP para el móvil en la misma wifi
npm run naves        # modelos/naves/*.glb -> aligera e incrusta en aviones/index.html
npm run modelos -- Uro   # modelos/Uro.glb -> versión ligera para el juego
```
`npm run probar` usa Google Chrome instalado. Con Edge: variable `NAVEGADOR=msedge`.

## Cómo trabajar aquí
- Responder en español y conciso. Primero la solución de base, aunque sea drástica; nada de parches si hay una limpia. Avisar si el enfoque no es el adecuado.
- **Subir siempre los cambios a `main` sin preguntar** (lo pidió el usuario el 1-1-2027), en una sola subida al acabar el trabajo y solo con `npm run probar` en verde: `main` es público.
- Pocos repositorios: lo nuevo va como carpeta de este y una línea en el menú.
- Cada juego es **un solo HTML que se abre con doble clic y sin conexión**: nada de `fetch`, módulos sueltos ni CDN (`file://` los bloquea).
- Interfaz oscura, a pantalla completa y con el menú ocultable. Debe ir en PC (teclado y mando), móvil y tablet.
- Cambios de los dos estilos: mirar siempre capturas de ambos. El pixel art no debe cambiar al tocar el realista.
- **Pantalla (`fuentes/pantalla.js`, común a los dos juegos):** el `body` se ajusta a `visualViewport` y se gira 90° si el móvil está en vertical. Nada de `innerWidth`, `clientX`, `vw`/`vh`, `(pointer:coarse)` ni `(orientation)`: usar `VW()`/`VH()`, `pulX(e)`/`pulY(e)`, `--vw`/`--vm`, `PAN.tac`/`PAN.gir` y las clases de `<html>` (`tac`, `gir`, `baja`, `chata`, `mini`, `alta`). Motivo: con «Versión para ordenador» el móvil maqueta a 980 px y dice no ser táctil. `npm run coches` también la copia en los aviones.
- **Versión (`fuentes/version.js`):** el menú y los juegos llevan la misma versión, que también está en `version.json`. Al abrir con conexión la comparan y, si hay otra, saltan solos a `?v=…`. Es el único `fetch` permitido, y con `file://` no se usa. Tras tocar `index.html` o `aviones/index.html` a mano: `npm run version` (`npm run coches` ya lo hace).
- **APK (`android/`, `com.heiviel.juegosambar`):** un WebView que sirve los juegos desde dentro. Cada vez que se abre compara `archivos.txt` con el publicado; con wifi baja lo que cambie (con datos móviles espera a que se pulse en el menú), comprueba las huellas y lo estrena al volver al menú. El menú enseña el estado y un botón para buscar a mano (`window.App`, `#act`): **para cambiar los juegos basta con subir a `main`**, sin APK nueva. Solo hace falta otra APK si se toca `android/` (subir `versionCode`). La clave `android/clave.jks` no está en git porque el repositorio es público: la guarda el usuario, y sin ella no se puede actualizar la app instalada.
- **Mapas:** giran con el vehículo, lo de delante queda arriba. En los coches, `mapa()`; en los aviones, `map()` y `relieve()` (alturas por casillas de 50 m).
- Vehículos: vistosos y con rig, detalle óptimo sin superdetalle, nada low poly, sin superficies superpuestas ni piezas que falten. Diseños originales: ni marcas ni copias de modelos firmados.
- Decir qué no se ha probado (casi siempre, un móvil real).

## Ruta Ámbar por dentro (`juego.js`)
- **Mundo:** `nat()` es el relieve natural; `alt0()` talla encima las carreteras (`VIAS`) y las explanadas (`LLA`). La malla y la física comparten la rejilla de 4 m (`gh`, `suelo`), así lo que se ve es lo que se pisa. Trozos de 96 m (`crea`, `tira`, `carga`) y fondo lejano basto (`fondo`).
- **Coches:** una entrada en `COCHES` por coche: radio, ruedas `W`, masa, inercia, centro de gravedad, muelle `K`/`C`, agarre `mu` [asfalto, tierra], fuerza `par` [delante, detrás], cámaras y puntos de choque. Opcionales: `barra` (brazo de dirección), `anr` (semiancho de apoyo de la rueda) y `rc` (radio de choque). Los huesos `antena_*` se balancean solos (`latigo`).
- **Física:** `paso(dt)` a 240 Hz, cuatro muelles y elipse de fricción. `giro` [asfalto, tierra] en `COCHES` es el agarre lateral extra (1,6 y 1,7 por defecto): si un coche gira poco a velocidad, subir eso y no `dir`, que solo cuenta despacio. Con freno de mano se anula, para derrapar.
- **Conducción (`ayuda.js`, `S.con`, valores en `MOD`):** 2 deportiva (de serie), 1 fácil, 0 experta (sin ayudas). Al usuario le costaba conducir la experta y la fácil le pareció «pasear a Miss Daisy»: la deportiva tiene que correr. Cada ayuda se enciende y apaga suelta en el menú (`S.ay`, botones `data-ay`, `hay('f'|'g'|'e'|'d')`: frenada, guía, estabilidad, giro); los tres modos son atajos. Fácil y deportiva limitan el giro a lo que aguantan las ruedas y a 55°/s, guían hacia la carretera y frenan en las curvas; cambia cuánto y cuándo. Soltar la cola con gas y giro acaba en zigzag: derrapar, con freno de mano. Ajustar midiendo con el «novato» de `probar.mjs` (fuera y velocidad media), no con un piloto perfecto.
- **Sensación de velocidad (`camara`):** el objetivo se abre hasta 26° más y la cámara viaja con el coche (`B.v`); sin eso se quedaba 9 m atrás y todo parecía lento.
- **Perfil de las carreteras (`via`):** pendiente máxima 22 % en asfalto y 28 % en tierra, y cada vía se pone a la altura de las que cruza. Las pistas nuevas se declaran después de la carretera que cruzan.
- **Giro táctil:** franja horizontal flotante; el centro es donde se apoya el pulgar en la mitad izquierda (`#volante`), con recorrido de 66 px. Sin recuadros: al usuario no le gustan.
- **Rig:** `posa()` calcula cada hueso en espacio del modelo y luego lo pasa a local. Detecta ejes rígidos (`eje_F/R`) o independientes (`buje_FL`…). Frente en +Z, izquierda en +X.
- **Cámaras y piloto:** tres vistas, `modo` 0 exterior, 1 interior y 2 cercana (la de rueda se quitó: al usuario no le gustaba). `piloto.js` crea las manos como volumen fundido, mide el aro del volante de cada coche (`aro`) y mueve los brazos con codo; ropa en `ROPA`. Las manos **nunca se sueltan del aro** (lo pidió el usuario): el volante se ve girar 77° como mucho (`giroV`), la mano rueda sobre el tubo y la muñeca se dobla hacia el codo. Un coche nuevo solo necesita el hueso `volante`, `cab`/`mira` y su entrada en `ROPA`.
- **Carrera (`carrera.js`):** los rivales son los otros modelos de `COCHES`, sin duplicar. Van por raíles blandos sobre la pista activa `TR` (`PIS.cir` o `PIS.val`: nodos, paso `D`, trazada `lin` y su curvatura `c`), con `s` a lo largo y `o` hacia la derecha, chocan con el jugador y se posan con `posa()` a través de `como()`. El ritmo sale de `perfil()` del coche del jugador; dificultad en `NIV`. De lejos usan una malla ligera hecha al vuelo (`aligera`).
- **Circuito (`circuito.js`):** puntos del trazado en `TRZ`, relativos a `CIX,CIZ`; `nat()` allana ahí una vega. Grava (`GRV`), vallas, pianos, gradas y avisos de frenada se colocan solos según la curvatura. `zona()` dice si se pisa grava (frena) o boxes. Tipo de vía 2; sombreador `tp` 2 pista, 3 grava, 4 boxes.
- **Estilos:** `mat(vs, fs, {re})` guarda las dos versiones del sombreador; `estilo(0|1)` activa el `#define REAL`. Pixel art: baja resolución, contornos, 13 niveles y tramado Bayer. Realista: luz lineal en HalfFloat, sombras suaves, brillo y ACES. La calidad baja sola si va por debajo de 27 fps.
- **Guardado:** `localStorage` `ruta-ambar` (Vuelo Ámbar usa `vuelo-ambar`). No cambiar las claves: se perderían los récords.
- **Pruebas:** `window.__para=true` detiene el bucle y `window.__t` da acceso a todo.

### Añadir un coche
1. Modelarlo con la skill `vehiculos-3d-juego` en `trabajo/<nombre>/` y copiar `out/N.blend` y `out/N.glb` a `modelos/`.
2. `npm run modelos -- N`. Si pasa de unos 130.000 triángulos, sacar antes una malla reducida a `modelos/juego/N.glb` (ver `fuentes/coches/orix/ligero.py`): tiene preferencia sobre `modelos/N.glb`.
3. Entrada `N:{titulo:…}` en `COCHES` y su tono de motor (buscar `Uro:.88`).
4. Botón `data-coche="N"` en `pagina.html`, dos veces: inicio y menú.
5. `npm run coches`, `npm run probar` y mirar las capturas.

Cada coche suma unos 5 MB al HTML. Con más de tres conviene sacar los modelos aparte o bajar su textura.

## Vuelo Ámbar por dentro (`aviones/index.html`)
- three.js va incrustado en líneas enormes: buscar por texto, no leer el archivo entero.
- Aviones y paleta de camuflaje en `PLANES`; geometría por código con `loft`; música sintetizada, tres pistas.
- **Cañón:** cada pared es una superficie `d = cyB_(s, altura, lado)` tabulada una vez (`cyTab`); de ahí salen la malla, las sombras y los choques. `cyLib(p)` da la holgura hasta la roca y la usan avión, balas y cámara. Ritmo en `CIR` (tramos anchos) y `ANG` (estrechos); puentes en `ARCH`, agujas en `AGU`, repisas en `REP`. Material `mCan`. Al cambiar anchos o curvas, volarlo entero con todos los aviones: el Cometa es el que peor gira. Las rocas sueltas y los árboles no chocan.
- **Carrera:** `trazado()` elige un circuito cerrado de 12 anillos por terreno suave; rivales en `rivalStep`, avance y meta en `raceStep`. Vueltas y dificultad: `S.rv`, `S.rn`. Saltarse un anillo vacía el turbo.
- **Naves con textura** (Vencejo VX, distinta del Vencejo por código): entrada con `nave:'N'` en `PLANES`, siempre al final (los enemigos y la partida guardada usan el índice), y su escala y huesos móviles en `NAVES` de `montar-naves.mjs`. `leeNave`, `haceNave` y `mueveNave` la cargan y mueven alerones, timones, toberas y aerofreno; material `mNav`. Cada una suma unos 3 MB.
- Estilo realista: bloque «Estilo realista: segundo juego de sombreadores», mismas ideas que en los coches. `RAD` es la distancia de dibujado.
- Pruebas: `window.__hold=true` antes de cargar y `window.game` (`start`, `step`, `render`, `estilo`).

## Tropiezos conocidos
- `GLTFLoader` usa `fetch(blob:)`: se anula `createImageBitmap` durante la carga.
- Un comentario `//` en una línea compactada se come la llave de cierre.
- Normales del avión: la orientación de las caras no es fiable; no usar `gl_FrontFacing`.
- Safari en iPhone no tiene pantalla completa en la web: «Añadir a pantalla de inicio» usa `manifest.webmanifest`.
- Navegador sin WebGL: el juego se queda en «Preparando el valle».

## Ideas pendientes (sin empezar)
- Llevar las tres pistas de música de Vuelo Ámbar a Ruta Ámbar como radio del coche.
- Medir la fluidez en móvil y tablet reales.
