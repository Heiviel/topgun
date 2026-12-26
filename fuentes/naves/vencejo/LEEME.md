# Vencejo: nave de ejemplo

Interceptor original. Sirve de base para **naves y aviones**; para coches, usar la skill `vehiculos-3d-juego`. Copiar esta carpeta a `trabajo/vencejo/` y, desde ella, con Python 3.13 y `bpy numpy scipy pillow`:

```
python livery_vencejo.py               # pintura: paneles, juntas, remaches, rótulos
python look.py model_vencejo.py        # forma sin textura
python bake.py model_vencejo.py 4096   # unos 14 min en CPU; 512 para probar
python bake.py model_vencejo.py 4096 color   # solo el color, si no cambió la malla
python comprobar_nave.py Vencejo       # rig, con números: cero fallos
python export_nave.py Vencejo          # out/Vencejo.glb y .blend
python shots_nave.py Vencejo           # imágenes
```

- **Superficies maestras:** fuselaje `F(y,u,s)`, góndola `N(y,t,s)`, cúpula `C(y,a)`, ala y deriva con `ala(...)`. Los paneles son recortes de ellas.
- **Rig:** propiedades en el hueso `CTRL`: `tren` (0 dentro, 1 fuera), `cabina`, `freno`, `alabeo`, `cabeceo`, `guinada`, `torreta_giro`, `torreta_alza`, `giro_ruedas`. Las compuertas abren antes de que baje el tren.
- **GLB:** cinco animaciones (`Tren`, `Cabina`, `Aerofreno`, `Mandos`, `Torreta`); cada una mueve solo sus huesos, así se pueden mezclar. En reposo, el tren está fuera y las compuertas cerradas: para volar, poner `Tren` en el fotograma 0.
- **`bake.py` es una variante** del de la skill: escala de proyección (`ly`, `lx`), ruido (`esc`), pintura lateral según la normal y no según el lado, y límite `xmax`.
- **Error ya cometido:** con el morro en -Y, la vista superior sale en espejo si no se voltean los rótulos.
