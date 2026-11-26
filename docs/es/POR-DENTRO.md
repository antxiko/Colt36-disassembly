# Por dentro

## Por dónde empezar

Esto es el desensamblado comentado de *Colt 36* (Topo Soft, MSX, 1987), una
galería de tiro de cuatro niveles —EL ALMACÉN, EL CAÑÓN, LA MINA y EL SALOON—
publicada en cinta de casete. Explica, byte a byte, qué hay grabado en ella.

![La pantalla de título de Colt 36](../imagenes/portada.png)

Conviene saber desde el principio lo que condiciona todo lo demás: **Colt 36 no
está escrito en ensamblador**. El juego es un programa MSX-BASIC de 63 líneas,
tokenizado (el intérprete no guarda el texto del programa, sino una forma
comprimida donde cada palabra clave ocupa un byte). De código Z80 hay 309 bytes
—dos rutinas de copia —una a la memoria de vídeo, la otra de RAM a RAM— y un reproductor de música— más los 45
que ponen el intérprete en marcha.

### Qué hay aquí

`src/` son los listados publicados; `tools/` las herramientas que extraen la
cinta, desensamblan, dibujan y verifican; `tests/` las pruebas que contrastan la
documentación con el binario; `docs/` esta documentación y sus imágenes. El
`Makefile` es el punto de entrada. `extracted/`, `work/`, `dump/` y `build/` los
genera `make` y no van versionados.

### La cinta no está aquí

La imagen de cinta **no se distribuye**: hay que poner la propia, con el nombre
`colt36.tsx` y en la raíz del proyecto. El TSX es un formato de imagen de casete:
guarda los bloques tal como se leen del audio. La copia con la que se hizo este
trabajo son 34 722 bytes y este sha256:

    4f3090407ff22826a0ce1281908c497396cda972fe10dd0af694330cd62ebe13

Si falta, `make` se para y lo explica; si el sha256 no cuadra, avisa y sigue,
porque los listados podrían no corresponder. Dentro hay 34 239 bytes de contenido
en cinco bloques.

Sin ella se puede hacer bastante. Los listados de `src/` van en el repositorio y
se leen sin más. Y de los 66 tests, **25 pasan en un clon recién
bajado**: los que contrastan el listado del juego con lo que dice la
documentación —que a la línea 730 no salta nadie, o que las direcciones
publicadas de las rutinas en código máquina son las que el juego declara con
`DEFUSR`—. Los otros 40 se saltan solos indicando por qué.

### Qué hace `make`

`make` extrae los bloques, regenera los listados que salen de las herramientas,
pasa el control de presupuesto, ejecuta los tests y termina con tres
comprobaciones de reproducibilidad. Necesita Python 3 y `pasmo`, un ensamblador
de Z80 de línea de órdenes.

El **presupuesto** contabiliza cada byte de la cinta contra lo que la
documentación dice que es: hoy, 34 239 explicados de 34 239. Va aparte porque
detecta un fallo que la reproducibilidad no ve: si el trazador tomase gráficos
por código, los bytes seguirían siendo los mismos y el binario saldría idéntico,
pero el listado estaría mintiendo.

Las **tres comprobaciones de reproducibilidad** deciden si todo esto vale algo.
Primera: `src/colt36.bas`, retokenizado, tiene que dar los 3935 bytes del
programa original. Segunda: los cuatro listados en ensamblador tienen que dar sus
binarios exactos —`colt36_arranque.asm` 342 bytes, `colt36_topo.asm` 4254,
`colt36_scr.asm` 7100 y `colt36_cm2.asm` 18 352—. Tercera: las dos mitades del
bloque del juego, concatenadas, sus 4277 bytes.

Mientras eso esté en verde, cualquier afirmación de la documentación se puede
contrastar con el binario, y cualquier cambio de comportamiento al tocar el juego
se puede atribuir a lo que se ha tocado y no a un error de lectura. Sin esa
comprobación, todo esto sería una opinión sobre un montón de bytes.

Sueltos: `make extract`, `make test`, `make clean` y `make ram`, que arranca
openMSX con la cinta de verdad y vuelca su RAM al empezar el juego, para
compararla con la imagen de memoria que el proyecto reconstruye.

### Retokenizar en vez de reensamblar, y el papel de `#`

En un desensamblado normal la prueba es reensamblar. Aquí, como el juego es
BASIC, la equivalente es **volver a tokenizar**. Y eso plantea un problema: un
programa BASIC no admite explicaciones sin cambiar los bytes, porque un `REM`
ocupa sitio en memoria. Harían falta dos ficheros —uno comentado para leer y otro
fiel para comprobar—, y el comentado acabaría desfasado. Se evita reservando el
carácter `#` a principio de línea para los comentarios del proyecto: no es
sintaxis de MSX-BASIC, el tokenizador lo ignora, y así **el fichero publicado es
exactamente el que se comprueba**. De las 460 líneas de `src/colt36.bas`, 357 son
comentarios nuestros; 40 están en blanco y las 63 restantes son el programa del juego, tal cual.

### Los ficheros de `src/`

- **`colt36.bas`** — el juego: el programa MSX-BASIC completo, línea a línea, con
  las explicaciones intercaladas. El documento principal del repositorio.
- **`colt36_arranque.asm`** — lo que va detrás del programa en el mismo bloque:
  297 bytes de área de variables y los 45 de código Z80 que copian el juego a
  0x8000, parchean su primera línea y ponen el intérprete en marcha.
- **`colt36_cm2.asm`** — el almacén: dibujos, decorados, música y las rutinas de
  apoyo que el BASIC llama con `USR`.
- **`colt36_topo.asm`** — el logo animado de la casa, lo primero que se ve al
  cargar. Byte a byte el mismo bloque que traen otras cintas de Topo Soft.
- **`colt36_scr.asm`** — la ilustración que se ve mientras carga.
- **`*.entries`, `*.notes`, `*.nocode`** — la entrada de las herramientas: puntos
  de entrada conocidos, comentarios que se inyectan al generar los listados y los
  rangos de datos por los que el trazador no debe pasar.

#### Como salen los bloques de datos

Cada rango de datos declarado en las notas sale como un bloque aparte: su
cabecera diciendo para que sirve, su etiqueta y el volcado alineado a su primer
byte. Una linea opcional le da al bloque la anchura de fila de su estructura
real, y eso es lo que hace legibles los cuatro niveles en el propio listado: 32
bytes por fila es una fila del tablero, asi que los muros, las puertas y los
objetos se ven en su sitio. Las formas de las 256 casillas y sus colores salen
de ocho en ocho -una casilla por fila-, los escondites de cuatro en cuatro -uno
por registro- y la tabla de notas sale en `defw`.

### Las herramientas que querrás usar

**`tools/basic_detok.py`** hace y deshace la tokenización de MSX-BASIC: `detok`
saca el texto de un binario, `tok` lo convierte de vuelta, `check` y `verify`
comprueban el viaje de ida y vuelta. Los punteros internos de un programa BASIC
son absolutos, así que hay que darle la dirección de carga; aquí, 0x8000.

**`tools/render_niveles.py`** reconstruye lo que el juego enseña desde los datos
de la cinta, siguiendo las líneas del programa que pintan cada pantalla. No son
capturas: es una comprobación. Si el reparto del bloque estuviese mal —si lo que
llamamos dibujos fuesen los colores— saldría ruido. Que salgan el título y los
cuatro decorados legibles es la prueba más fuerte de que las tablas están donde
decimos.

    python3 tools/render_niveles.py work/CM2.raw docs/imagenes

![El primer nivel, EL ALMACÉN, con su marcador](../imagenes/nivel1.png)

![El decorado entero del mismo nivel, más alto que la pantalla: por ahí se mueve](../imagenes/mapa1.png)

**`tools/omsx_juega.tcl`** carga la cinta en openMSX, deja el juego funcionando y
saca capturas. Cargarla lleva su tiempo —bloques a velocidad normal, sin carga
rápida—, así que en cuanto el juego arranca guarda un estado, `colt36_arranque`,
al que se vuelve en un segundo con `openmsx -savestate colt36_arranque`. Se le
indican la cinta y la salida en `COLT36_TSX` y `COLT36_OUT`.

## La cinta

`colt36.tsx` ocupa 34 722 bytes y su sha256 es `4f3090407ff22826a0ce1281908c497396cda972fe10dd0af694330cd62ebe13`. Dentro hay cinco bloques grabados con la codificación de cinta estándar del MSX: ningún cargador turbo, ninguna rutina propia de lectura de cinta, nada más rápido que lo que trae la máquina de fábrica. Es lenta de verdad: desde que empieza a sonar la cinta hasta que arranca la animación del logo de la casa pasan 69,7 segundos medidos en el emulador.

| bloque | tipo | carga | fin | arranque | tamaño |
|---|---|---|---|---|---|
| `COLT36` | ASCII | — | — | — | 256 B |
| `topo` | BIN | 0x9470 | 0xA50D | 0x9470 | 4254 B |
| `scr` | BIN | 0x9C40 | 0xB7FB | 0xB798 | 7100 B |
| `CM2` | BIN | 0x9B91 | 0xE340 | 0x9BBA | 18 352 B |
| `CM1` | BIN | 0x83E8 | 0x949C | 0x948F | 4277 B |

Son 34 239 bytes de contenido. El bloque de `CM1` arrastra además un byte de relleno `0xFF` detrás de los datos, y con él se acaba la cinta.

### Qué es un BIN en cinta

Cada bloque va precedido de una cabecera de dieciséis bytes: diez bytes iguales que dicen de qué tipo es y seis con el nombre. En `COLT36` esos diez bytes son `0xEA`, que significa «texto»; en los otros cuatro son `0xD0`, que significa «binario».

Un BIN de cinta no lleva nada parecido a una tabla de reubicación ni a una lista de símbolos. Lo único que trae de más son tres direcciones de dos bytes al principio del bloque de datos: **carga**, **fin** y **arranque**. `BLOAD"cas:"` vuelca los bytes entre la de carga y la de fin, tal cual, sin tocarlos; si se le añade `,R`, al terminar salta a la de arranque. Eso es todo. El bloque tiene que saber caer donde cae, y si la máquina tiene ocupada esa memoria, peor para la máquina.

El bloque ASCII funciona distinto: es un programa BASIC guardado como texto plano, y se carga con `RUN"cas:"`, que lo lee y lo ejecuta. Ocupa 256 bytes clavados porque los ficheros de texto en cinta se escriben en registros de ese tamaño, rellenos con `0x1A` hasta completarlo.

### El cargador

Los 256 bytes del primer bloque son 117 de texto, un `0x1A` de fin de fichero y 138 más de relleno. El texto es este:

    10 COLOR 1,1,1:SCREEN 2
    20 BLOAD"cas:",R
    30 BLOAD"cas:",R
    40 CLEAR200,39824!
    50 BLOAD"cas:",R
    60 BLOAD"cas:",R

La línea 10 pone tinta, fondo y borde del mismo color —el 1 es el negro— y pasa al modo gráfico de 256×192. La pantalla queda a oscuras. La 20 trae `topo`, el logo de la casa, que se ejecuta en su propia dirección de carga, hace su animación y devuelve el control al BASIC. La 30 trae `scr`, la pantalla de carga, cuyo arranque en 0xB798 la pinta en 0,27 segundos: aparece de golpe, no se ve dibujar.

![La pantalla de carga de Colt 36, firmada CANO](../imagenes/carga.png)

La 50 trae `CM2`, los 18 352 bytes de dibujos, decorados y música, y la 60 el juego propiamente dicho.

Falta la 40, que es la interesante. `CLEAR200,39824` reserva 200 bytes para cadenas y baja el techo de memoria del intérprete a 39824, o sea 0x9B90, justo un byte por debajo de donde va a caer `CM2`. Y no puede ir en cualquier sitio. Tiene que ir **después** de la línea 20, porque una vez hecho el `CLEAR` la pila y el buffer de fichero del intérprete pasan a vivir en 0x98A0..0x9B90, que está dentro del rango de `topo` (0x9470..0xA50D): el `BLOAD` de la línea 20 estaría escribiendo encima de su propia pila y del buffer con el que lee la cinta. Y tiene que ir **antes** de la 60, para que cuando el juego arranque el techo ya esté puesto y ni la pila ni las cadenas lleguen jamás a tocar los datos.

#### La prueba de que se grabó con `SAVE",A"`

En `39824!` hay un signo de admiración que nadie tecleó. En MSX-BASIC un entero llega hasta 32767; 39824 no cabe, así que el intérprete lo guarda como número de precisión simple, y cuando un `LIST` lo vuelve a escribir le añade el sufijo `!` que marca ese tipo. Es decir: el texto que hay en la cinta es literalmente la salida de un `LIST`, y el cargador se grabó con `SAVE"cas:",A` desde el propio intérprete, no se escribió a mano en un editor.

### Qué se pisa a qué

Los cuatro bloques binarios ocupan rangos que se solapan, porque van llegando y desalojándose por turnos:

- `scr` pisa 2254 bytes de `topo`.
- `CM2` pisa `scr` entero y otros 2429 bytes de `topo`.
- `CM1`, al caer en 0x83E8..0x949C, se lleva por delante 45 bytes más de `topo`.

De los 4254 bytes del logo quedan sin pisar 1780, los de 0x949D a 0x9B90. Y 0x9B90 es exactamente el techo que fijó el `CLEAR`: lo que sobrevive del logo cae justo en la zona que el intérprete usa como pila y espacio de cadenas. El cadáver aguanta más de lo que uno diría, porque el juego gasta poca pila: medido a los 80 segundos de partida seguían intactos 1629 de esos bytes, y 893 de ellos seguidos, de 0x949D a 0x9819.

### Un `,R` que no arranca nada

Los cuatro `BLOAD` llevan `,R`, pero el de `CM2` no pone en marcha nada. Su dirección de arranque, 0x9BBA, contiene un único byte `0xC9`, que es la instrucción `RET` del Z80: el salto entra ahí y vuelve inmediatamente. Ese byte es el final de la rutina que empieza en 0x9B91, la que inicializa el reproductor de música.

Y tenía que ser así a propósito. `BSAVE` permite omitir la dirección de arranque, pero en ese caso toma la de carga, que aquí es 0x9B91: el `,R` habría arrancado el reproductor de música con el juego todavía sin cargar. Apuntar el arranque a un `RET` es la forma de que un bloque de datos puros conviva con un cargador que siempre usa `,R`.

### El recolocador de `CM1`

El último bloque se carga en 0x83E8 y su dirección de arranque es 0x948F. Ahí hay cinco instrucciones:

    LD HL,0x83E8
    LD DE,0x8000
    LD BC,0x10B5
    LDIR
    JP 0x9088

`LDIR` copia BC bytes de HL a DE: aquí, los 4277 del bloque entero, mil bytes más abajo. Como el destino queda por debajo del origen, la copia hacia adelante no se muerde la cola. La rutina se copia también a sí misma, y cuando termina salta a 0x9088, que ya está en su sitio.

La razón de todo el rodeo es que el juego es un programa MSX-BASIC, y en el MSX los programas BASIC viven a partir de 0x8001, que es exactamente donde tiene que acabar `CM1`. Pero mientras la cinta carga, el programa que manda es el cargador, que también es BASIC y también está en 0x8001, ejecutando el `BLOAD` de la línea 60. Cargar el juego directamente en su sitio sería escribir encima del programa que está leyendo la cinta. Así que el bloque aterriza mil bytes más arriba, en terreno libre, y solo baja a su casa cuando el cargador ya no hace falta.

De ahí en adelante ya no queda cinta: los 20 bytes de 0x9088 ponen VARTAB —el puntero donde el intérprete construye su tabla de variables— en 0x8F60 y saltan a la rutina que ejecuta programas. Antes de eso escriben cinco bytes sobre 0x8000 que renumeran la primera línea del juego, que en la cinta es la 65535: ver [Una línea numerada 65535](CURIOSIDADES.html#una-linea-numerada-65535).

![La pantalla de título de Colt 36](../imagenes/portada.png)

## Cómo está hecho Colt 36

Colt 36 está escrito en MSX-BASIC. No es un cargador en BASIC que arranca un juego en ensamblador: el juego entero —el bucle principal, la detección de impactos, el marcador, la lógica de los bandidos— son **63 líneas de MSX-BASIC**, 3935 bytes en forma tokenizada (la representación interna comprimida con la que el intérprete guarda un programa). Es un juego comercial de acción de 1987 y se juega perfectamente. Lo que sigue explica cómo es eso posible.

![La pantalla de título](../imagenes/portada.png)

### El reparto del trabajo

El bloque grande de la cinta, `CM2`, ocupa 18 352 bytes y es casi todo datos: los dibujos, los cuatro decorados, las melodías, los sprites. De código máquina hay **309 bytes**, el 1,7 % del bloque, en tres piezas:

- **USR1** (0xE300, 17 bytes) copia un bloque de RAM a la memoria de vídeo llamando a LDIRVM, la rutina de la BIOS —el sistema en ROM de la máquina— que está en 0x005C. Este es el motor gráfico entero del juego. La llaman trece líneas del BASIC.
- **USR2** (0xE313, 16 bytes) es la misma rutina hasta el último momento, donde en lugar de llamar a la BIOS hace un `LDIR`, la instrucción del Z80 que copia un bloque de memoria a memoria. Se la llama desde **un solo sitio** del programa: llevar el decorado del nivel al área de trabajo, al empezar cada nivel y otra vez al repetirlo tras perder una vida.
- **El reproductor de música** (0x9B91–0x9CA4, 276 bytes), del que se habla más abajo.

`USR3` y `USR4` no son rutinas del juego. La línea 500 las declara como `DEFUSR3=&H41` y `DEFUSR4=&H44`: son DISSCR y ENASCR, dos entradas de la BIOS para apagar y encender la pantalla mientras se dibuja.

A esos 309 bytes hay que sumar 45 más, que viven en el otro bloque y solo se ejecutan una vez, al arrancar.

### El truco: el juego no dibuja, escribe números de casilla

En este modo de pantalla el MSX divide la imagen en 32 × 24 casillas de 8 × 8 píxeles, y lo que hay en la memoria de vídeo no son píxeles sino una tabla de 768 números, uno por casilla, que dice qué dibujo va en cada sitio. Colt 36 mantiene **una copia de ese tablero en la RAM normal**, a partir de 0xDA00, y trabaja siempre sobre la copia.

Así, todo el juego se reduce a leer y escribir números:

- **Disparar es un solo `PEEK`.** La línea 305 hace `PI%=PEEK(HL+225+X%\8)`, que es la casilla bajo el centro de la mira: siete filas más abajo del origen de la ventana y una columna a la derecha. No hay geometría, ni cajas de colisión, ni recorrer una lista de enemigos.
- **Acertar es cambiar ese número.** Los dibujos 71 a 78 son objetos rompibles que valen de 1 a 8 puntos, y romperlos es escribir el número ocho posiciones más allá, que es su versión rota.
- **Los bandidos no son sprites.** Son bloques de 2 × 2 casillas que el BASIC va escribiendo con cuatro `POKE` sobre el tablero de memoria, según un contador de fase. Los únicos sprites de verdad —imágenes que el chip de vídeo mueve por su cuenta— son la mira, el fogonazo, la mosca de la portada y los ojos.

Cuando toca enseñar el resultado, USR1 vuelca de golpe los 512 bytes de la ventana visible (16 filas) a la memoria de vídeo. Escribir 512 bytes uno a uno desde BASIC sería inviable; en código máquina es instantáneo.

![Nivel 1, EL ALMACÉN, con su marcador](../imagenes/nivel1.png)

### Los parámetros en un sitio fijo, y el scroll que sale gratis

USR1 y USR2 no reciben argumentos. Leen sus tres parámetros de seis posiciones fijas de memoria, 0xD9E1–0xD9E6: cuántos bytes copiar, adónde y desde dónde, cada uno en dos bytes. Quien los deja ahí es la subrutina 20 del BASIC, que parte cada número de 16 bits en parte baja y parte alta a base de dividir entre 256, porque el intérprete no tiene operadores para hacerlo.

Lo interesante es que **ninguna de las dos rutinas actualiza esos parámetros al terminar**, y el programa lo aprovecha en los dos sitios donde importa.

El primero es el scroll vertical. No hay desplazamiento de ningún tipo: en cada vuelta del bucle se vuelca otra vez la ventana entera desde una dirección distinta. Mover el decorado una fila es sumarle 32 a la dirección de origen. Por eso la línea 620 solo reescribe dos bytes —los del origen— y llama a USR1: el cuánto y el adónde siguen puestos de la vuelta anterior. (La mira, por cierto, no sube ni baja: está clavada en la fila 7, y arriba y abajo mueven el decorado.)

El segundo es la panorámica de la línea 746: cuando el bandido que te dispara queda fuera de la ventana, el programa recorre el decorado hasta él reescribiendo también solo esos dos bytes del origen. Y hay un tercer sitio donde se reaprovecha el mismo origen, aunque ahí el BASIC sí vuelve a pasar por la subrutina 20: la carga de los dibujos. La pantalla se divide en tres bandas de 2048 bytes que pueden tener juegos de dibujos distintos, hasta 768 en total. Las líneas 520, 530 y 535 cambian **solo el destino** y llaman tres veces a USR1, así que suben el mismo juego de 256 dibujos a las tres bandas. Se renuncia a los 768 posibles y a cambio cualquier casilla vale en cualquier parte de la pantalla, que es justo lo que permite mover el decorado libremente.

![El decorado completo del nivel 3, LA MINA: 32 columnas por 64 filas](../imagenes/mapa3.png)

### El arranque, y por qué el programa no se puede listar

El bloque `CM1` de la cinta son 4277 bytes que se cargan en 0x83E8. Su dirección de arranque, 0x948F, cae en un recolocador de cinco instrucciones que se copia a sí mismo y a todo lo demás 1000 bytes más abajo:

    LD HL,0x83E8 / LD DE,0x8000 / LD BC,0x10B5 / LDIR / JP 0x9088

Carga en 0x83E8 y no directamente en 0x8000 porque mientras el juego se está cargando quien manda es el cargador de la cinta, que es a su vez un programa BASIC y vive precisamente a partir de 0x8001: cargar encima sería pisar el programa que está ejecutando el `BLOAD`.

Ya en su sitio, el arranque de 0x9088 hace tres cosas: copia cinco bytes sobre el principio del programa, apunta VARTAB (0xF6C2, el puntero donde el intérprete construye su tabla de variables) a 0x8F60, y salta a 0x73AC, la rutina del intérprete que empieza a ejecutar.

Esos cinco bytes son la protección: renumeran la primera línea del programa, que en la cinta es la 65535. Ver [Una línea numerada 65535](CURIOSIDADES.html#una-linea-numerada-65535).

Y lo primero que hace esa línea recién numerada remata la idea: `POKE &HFBB1,1`. Esa posición es BASROM, con la que el sistema decide si CTRL+STOP puede interrumpir. Puesta a 1, el juego ya no se puede parar; y si no se puede parar, no se puede listar.

### La música, y por qué solo suena en la portada

El reproductor es mínimo: un byte por canal y por paso, sin duraciones ni envolventes. `0xFE` significa volver al principio, `0xFF` silencio, y cualquier otro valor es un número de nota que se dobla y sirve de índice en una tabla de 96 periodos de 16 bits. USR5 inicializa; **USR6 toca un solo paso** y vuelve. Escribe en el chip de sonido por sus puertos, 0xA0 y 0xA1, en seis bytes, sin pasar por la rutina del sistema.

Como no hay ningún enganche a la interrupción del vídeo, la música solo avanza si alguien llama a USR6 continuamente, y el único sitio del programa que lo hace es la línea 582, dentro del bucle de la portada. Todo el control de tempo de la canción es el `FOR H%=1TO35` que va justo detrás. En cuanto empieza la partida nadie vuelve a llamar, y a partir de ahí el sonido sale de los `PLAY` y `SOUND` del propio BASIC.

Un detalle de la tabla de periodos: la primera entrada es un DO1 clavado (32,71 Hz), pero el reproductor no arranca por ahí. Su base está en la séptima entrada, así que la nota 0 de las melodías es un FA#1 y las seis primeras no se alcanzan nunca.

### Los textos raros del listado

Leyendo el programa uno se encuentra cosas como `DATA "0000EL0CA[ON"` o `A$="00MUSICA^GOMINOLAS"`. No son erratas. El juego usa su propio juego de caracteres, y el dibujo de una letra es **su código ASCII más 60**. De ahí que el `'0'` (48 + 60 = 108) sea el hueco en blanco y haga de espacio, el `'['` sea la eñe, el `'^'` los dos puntos y el `'_'` la admiración. Las letras `j`, `k` y `l` de la línea 2010 tampoco son letras: son los dibujos de la bala y las dos mitades del icono de bandido con que se repone el marcador. Los dígitos van por su cuenta, con el dibujo 156 más la cifra.

## Cómo se hizo

<div class="n"><p>Aquí no hay carga turbo: la cinta son bloques estándar, así que los bytes salen directamente del fichero y no hace falta ningún emulador para decodificarlos. Para lo que <i>sí</i> se usa el emulador es para demostrar. La imagen de memoria del juego se reconstruye a mano —uno de los bloques se recoloca solo al arrancar— y después openMSX carga la cinta de verdad y se vuelca su RAM en el instante exacto en que el juego arranca. Las dos coinciden byte a byte.</p><p>A partir de ahí, el código se traza siguiendo el flujo desde los puntos de entrada conocidos, nunca desensamblando en línea recta: 18 KB de gráficos leídos como instrucciones desalinearían todo lo demás. Las zonas que se sabe que son datos se declaran prohibidas, porque una sola semilla mala mete al trazador en los dibujos e infla la cobertura con basura.</p><p>Dos comprobaciones distintas guardan el resultado. <b>Reproducibilidad</b>: cada listado tiene que devolver el binario original —reensamblando, en el código máquina; volviendo a tokenizar, en el BASIC—. Y un <b>presupuesto</b>: cada byte tiene que ser o código trazado, o un rango de datos con nombre en las notas. La segunda existe porque la primera no ve los errores de interpretación: si unos gráficos se marcan como código, los bytes siguen saliendo idénticos y el único que miente es el listado.</p></div>
