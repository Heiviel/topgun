# Banco de pruebas

Juegos web de prueba en un solo sitio. `index.html` es el menú; cada juego vive en su carpeta y es un único HTML que también funciona sin conexión.

- `aviones/`: Vuelo Ámbar
- `coches/`: Ruta Ámbar, mundo abierto con el Tejón 4x4, el Lince GT, el Uro R y el Órix
- `tejon/` y `lince/`: solo redirigen a `coches/`, para que los enlaces antiguos sigan valiendo

Para añadir otro: crea su carpeta con `index.html`, pon una imagen en `img/` y copia una línea del menú.

## Desarrollo

`npm install` y luego `npm run coches` (monta Ruta Ámbar desde `fuentes/coches/`), `npm run probar` y `npm run ver`. El detalle está en `CLAUDE.md`.
