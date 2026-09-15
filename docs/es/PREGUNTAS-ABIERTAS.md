# Preguntas abiertas

Los 34.239 bytes de la cinta están explicados y el programa BASIC se retokeniza
byte a byte. Queda una sola cosa abierta, y es grande.

## Qué son los 1.566 bytes sin identificar

Están en 0xA400, 0xAE00 y 0xE323: 1.536 bytes que sobran detrás de los mapas 1 y
2, y una cola de 30. **No son bytes que nadie toque**: la línea 33 del programa
se lleva cada decorado entero, 2.048 bytes, al área de trabajo, y con él se lleva
también esto.

Lo que se sabe es sobre todo lo que **no** son. Se ha descartado que sean mapa,
color, música o copia de cualquier otra parte de la cinta, y que sean sonido
digitalizado. Y tienen señas muy raras: solo 60 valores distintos en 1.566 bytes,
una plantilla de 256 bytes repetida seis veces, y sobre todo una pista que es lo
más lejos que se ha llegado: **el contenido parece dictado por la dirección de
memoria en la que está**, que por sí sola explica el 85,4 % de sus bits.

Hasta dónde llega esa pista, y todo lo medido, está en
[los bytes muertos](BYTES-MUERTOS.html), con un cartel de SE BUSCA. Para
probar suerte: `make misterio` los saca y los mide, y están sueltos en
`datos/misterio.bin`.
