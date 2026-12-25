---
name: vehiculos-3d-juego
description: Modelar vehículos a motor en 3D (deportivos, coches de calle, todoterrenos, pickups) para videojuegos con Blender por código, con rig, textura horneada, GLB y prueba en three.js. Úsala al crear, mejorar o importar un vehículo, o al pasar una imagen o boceto a 3D.
---

# Vehículos 3D para juegos

Tres ejemplos completos y probados. Elige el más parecido y cambia las piezas; no hagas copias de ninguno.

| | **Lince GT** (`ejemplos/lince.jpg`) | **Tejón 4x4** (`ejemplos/tejon.jpg`) |
|---|---|---|
| Sirve de base para | Deportivos, muscle, coches de calle | Todoterrenos, pickups, buggies |
| Carrocería | Superficie maestra curva con paneles recortados | Paneles casi planos con curvatura global |
| Suspensión | Independiente en las cuatro ruedas | Ejes rígidos |
| Tracción y pista | Trasera, circuito de asfalto con vueltas | 4x4, pista de obstáculos |
| Triángulos | 97.000 | 85.300 |

**Uro R** (`ejemplos/uro.jpg`, `model_uro.py`): sale del Lince y añade lo de competición. Mira ahí cómo se hacen aletines remachados (`aletin`), toma de aire, alerón con derivas, deflectores, escapes laterales, persiana, jaula y asiento con arnés. 124.000 triángulos.

Camiones, motos, tanques o naves: vale el método, pero el rig y la física hay que diseñarlos. Dilo antes de empezar.

## Qué quiere el usuario
- Funcional pero con detalle óptimo: vistoso y rigeable, sin llegar al superdetalle.
- Formas curvas y definidas. La versión de 29.800 triángulos le pareció demasiado low poly.
- Nada de superficies pegadas unas sobre otras, ni piezas que falten, ni objetos sueltos sin nombre.
- Respuestas concisas, la solución de base antes que parches e interfaces en modo oscuro.
- Juegos en un solo HTML que se abra con doble clic, también en móvil y tablet.

## Orden de trabajo
1. **Referencia y medidas.** Fija distancia entre ejes, radio de rueda y alturas en metros. Con una vista lateral, mide sobre ella.
2. **Mecánica primero:** chasis, ejes, suspensión, dirección, transmisión, frenos, motor.
3. **Carrocería por piezas reales** con grosor: puertas, capó, portón, cristales, interior.
4. **Agrupar por hueso**, UV, hornear textura, montar el rig.
5. **Comprobar** el rig con números y con imágenes (lista de abajo).
6. **Exportar** GLB y probarlo conduciendo.
Enseña una imagen cuando haya algo que juzgar; no esperes al final.

## Cómo se ejecuta
Todo corre sin interfaz con el módulo `bpy` (`pip install bpy numpy scipy pillow`; probado con Blender 5.3). En este proyecto usa Python 3.13. Crea `trabajo/<nombre>/`, copia dentro `scripts/` (con `letras/`) y `web/`, y desde ella:

```
# V = lince, tejon o uro; N = Lince, Tejon o Uro
python3 livery_$V.py              # vinilos en PNG
python3 look.py model_$V.py       # p1-p4.png: forma sin textura, para corregir antes de hornear
python3 bake.py model_$V.py 2048  # modelo + UV + horneado + rig -> N_base.blend (4-7 min en CPU; 256 para pruebas rápidas)
python3 bake.py model_$V.py 2048 rig   # reutiliza texturas ya horneadas (solo si no cambió la malla)
python3 shots.py $N               # q1-q4.png: cerrado, de cerca y con todo abierto
python3 export.py $N              # out/N.blend y out/N.glb
python3 comprobar_rig.py $N       # sentido de puertas, capó, maletero, volante, ruedas y brazos
npm i three@0.170.0 esbuild @fontsource/barlow-condensed playwright-core
python3 unir.py $N "out/Juego.html"    # un solo HTML
```

En Windows es `python` en lugar de `python3`. Para meter el coche en Ruta Ámbar no hace falta `unir.py`: sigue «Añadir un coche» del `CLAUDE.md` del proyecto. `unir.py` y `web/` hacen el circuito de prueba suelto, y sirven para otros juegos.

`probar_juego.mjs` conduce los dos juegos con piloto automático (espera `out/Lince GT.html` y `out/Tejon 4x4.html`, y necesita google-chrome). Adáptalo a cada coche.

- `taller.py`: funciones de modelado (`add`, `box`, `tube`, `lathe`, `thick`, `aros`, `grid`, `glass`, `piel`, `vueltas`). `warp`, `cuts` y las medidas son de cada vehículo: redefínelos como hace `model_lince.py` (`taller.warp=...`).
- `model_*.py`: las piezas y, al final, los datos que usa `bake.py`: `LIV` (vinilos), `SUCIO`, `COLOR`, `RUEDAS`, `ESQUELETO()`, `PROPS`, `DRIVERS`, `LIMITES`, `AN` (enlaces) y `PADRE` (a qué hueso va cada enlace). `bake.py` no se toca.
- `web/juego.js`: física, rig en tiempo real, cámaras y controles. Cada coche es una entrada de `COCHES` (masa, muelles, tracción, dirección, cámaras, pista). Admite ejes rígidos (`eje_F/R`) e independiente (`buje_FL`...), y lo detecta por los huesos.

## Cómo conseguir formas que no parezcan low poly
Suavizar el sombreado no basta: hay que curvar la geometría.
- **Coche de calle o deportivo: superficie maestra.** Define funciones de curvas suaves: cintura, anchura, techo (`zb`, `w`, `zr`) y con ellas el costado `S(y,h)`, el capó `CAP`, el techo `FB` y la pared de cabina `G`. Cada panel es un recorte de esa superficie (`piel`), así aletas, puertas y capó casan solos. Los ensanches de rueda van dentro de `S`.
- **Frontal y trasera** nacen de la sección del propio cuerpo (`seccion`) y se cierran en anillos hasta la boca (`vueltas`, `boca`).
- **Todoterreno:** paneles con los puntos siguientes.
- **Costados abombados:** `XS(z)` da la anchura según la altura; corta el panel en unas 14 alturas.
- **Curvatura global:** `warp()` curva morro y parabrisas en planta y estrecha los extremos. Se aplica a toda la carrocería a la vez, así faros y marcos siguen encajando. Necesita cortes previos (`cuts`).
- **Arcos de rueda:** media elipse de 19 puntos, no un trapecio. Aletín con 9 puntos de sección y labio.
- **Marcos y ventanas:** varios contornos concéntricos con esquinas redondeadas (`aros`).
- **Biseles** de 2-3 tramos y después *Weighted Normal* con `keep_sharp`.
- **Tubos** con codos redondeados y 12 lados.
- **Rueda:** 52 segmentos, tacos reales que doblan el hombro, llanta con radios perfilados y tornillería. Se modela y hornea una y se copia a las cuatro.

Reparto orientativo: carrocería 34.000-54.000, mecánica 15.000-18.000, cada rueda 6.000-9.000. Para móvil, plantea una versión aparte.

## Textura
- Un solo atlas (color 2048 y rugosidad/metal 1024) más cristal y luces. Total: 4 materiales.
- **Vinilos dentro de la textura**, proyectados por coordenadas (laterales, superior, trasera). Nunca láminas encima.
- Suciedad por altura, ruido y oclusión; desgaste de cantos con el nodo Bevel; oclusión multiplicada en el color.
- Al proyectar el lateral, exige que la normal mire hacia fuera (`nx * sign(x) > .55`). Si no, el rótulo sale en espejo por dentro.

## Rig
- Esqueleto común: `CTRL > chasis`, con las ruedas según la suspensión, más `capo`, `porton`, `puerta_L/R`, `volante`, `barra_dir`, enlaces, amortiguadores y transmisiones.
- **Independiente:** `chasis > buje_XX > mangueta (delante) > rueda`; trapecios, bieletas, palieres y amortiguadores son enlaces que apuntan a la rueda. **Eje rígido:** `chasis > eje_F/R > ...`.
- La cintura y el junquillo de la ventanilla van con la puerta, no con el cuerpo.
- Pieza rígida = un grupo de vértices a peso 1. **Muelle:** peso degradado entre el hueso superior e inferior del amortiguador, y se comprime de verdad.
- Enlaces, amortiguadores y transmisiones usan *Damped Track* hacia huesos auxiliares `pt_*` colgados de la otra pieza. Si dos huesos se apuntan entre sí, hay ciclo de dependencias.
- Propiedades en `CTRL`: `direccion`, `giro_ruedas`, `capo`, `puerta_L`, `puerta_R`, `porton`. La suspensión se mueve con `eje_*` o `buje_*`.
- **En three.js** no uses los ejes locales de los huesos. Calcula cada transformación en espacio del modelo sobre el pivote y conviértela a local con la inversa del padre (`posa()` en `juego.js`).
- Conversión de ejes: Blender (x, y, z) pasa a glTF (x, z, -y). El frente queda en +Z y la izquierda en +X.

## Errores ya cometidos, para no repetirlos
| Error | Causa | Solución |
|---|---|---|
| Puertas que abrían hacia dentro | Signo del giro, y no mirar bien la imagen | Comprobar con números que el borde de la puerta se aleja del centro |
| Volante al revés que las ruedas | Signo y columna mal inclinada | La parte alta del volante va hacia el lado del giro |
| Manchas de color en los bordes | El margen de horneado de un objeto pisa a otro | Hornear con margen 0 y rellenar después por vecino más cercano |
| 424.000 triángulos y 203 objetos sueltos | Panel denso y vinilos como láminas | Piezas por hueso y todo pintado en la textura |
| El coche no cargaba al abrir el HTML del disco | `file://` bloquea módulos y `fetch` | Un solo HTML con todo dentro (`unir.py`) |
| Texturas del GLB que pueden fallar en páginas con seguridad estricta | GLTFLoader usa `fetch(blob:)` | Anular `createImageBitmap` durante la carga |
| Volcaba con nada | Centro de masas alto | CG a 0,62 m, ayuda en el aire y enderezado automático |
| Faldón de ventanilla flotando al abrir la puerta | Colgaba del cuerpo | Asignarlo al hueso de la puerta |
| Rendijas en las puntas de los paneles | Contorno muestreado por ángulo que se salta los picos | Añadir los ángulos exactos de las esquinas |
| Se ve el motor desde la cabina, o el suelo por el maletero | Faltan repisa y suelos | Mirar siempre desde dentro y con todo abierto |
| Rendija entre techo y marco | Techo curvo sobre marco recto | Tira de cierre que siga la curva |

## Comprobar antes de entregar
1. Todo lo que se mueve, con números (`comprobar_rig.py`, cero fallos) y con imagen: puertas, capó, maletero, volante, dirección y suspensión a tope.
2. Imágenes de cerca, por delante, por detrás y con todo abierto. Mirarlas buscando fallos, no confirmando.
3. Conducir la pista a varias velocidades de forma automática.
4. Abrir el HTML final desde el disco y sin conexión.
5. Decir qué no se ha probado (por ejemplo, un móvil real) y qué sigue flojo.

## De una imagen o boceto a 3D
1. Con dos lados simétricos visibles, marca parejas de puntos (izquierda/derecha) y ajusta cámara y puntos 3D por mínimos cuadrados.
2. Con poca perspectiva hay ambigüedad de profundidad: fija la focal y que el eje principal sea horizontal, o el resultado sale inclinado.
3. Lanza rayos desde esa cámara por cada píxel del dibujo para calcar paneles, franjas y ventanas sobre la superficie.
4. Renderiza desde la misma cámara, superpón y mide la coincidencia de la silueta. Con un boceto se llegó al 91 %.
5. Lo que no se ve es inventado: dilo y pide una vista trasera o lateral.

`ejemplos/boceto/` tiene el código de aquel caso. Es solo para consultar: los puntos y las rutas son de ese dibujo.

No copies vehículos firmados por otros autores ni logos de marcas: propón un diseño original o trabaja con los del usuario.

## Límites conocidos
- Sin GPU los renders son lentos. Con el Blender del usuario conectado se puede renderizar allí.
- El vehículo tiene mejor acabado que el escenario de prueba, que sigue siendo low poly.
- Las ruedas pueden rozar los aletines con la suspensión a tope.
- La fluidez en móvil no está medida.
