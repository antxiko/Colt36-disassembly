#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Colt 36'
EDITOR = ''
ANIO = 1987
REPOSITORIO = 'https://github.com/antxiko/Colt36-disassembly'

ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,640px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n'
REPO = 'https://github.com/antxiko/Colt36-disassembly'

PIE_LEGAL = {'es': 'Trabajo de documentación y preservación sobre un juego de 1987. El código y los gráficos son de sus autores y de Topo Soft. La imagen de cinta no se distribuye.', 'en': 'Documentation and preservation work on a 1987 game. The code and artwork belong to their authors and to Topo Soft. The tape image is not distributed.'}

PORTADA = {
    'es': dict(
        titulo='Colt 36 (1987) — desensamblado comentado',
        claim='Una cinta de cassette de 1987, desmontada línea a línea. <b>Los 34.239 bytes que trae están explicados</b>, y el juego resultó estar escrito en BASIC.',
        ficha=['Topo Soft · <b>1987</b>', 'Gráficos <b>LuigiLopez</b>', 'Música <b>Gominolas</b>', 'MSX1 · <b>64K</b>'],
        h_num='El juego en cifras',
        cifras=[("100%", "del binario explicado"),
                ("65", "rutinas y tablas bautizadas"),
                ("4", "mapas de nivel"),
                ("4.932", "bytes de código"),
                ("29.307", "bytes de datos"),
                ("1.566", "bytes sin identificar")],
        pie_leg='Trabajo de documentación y preservación sobre un juego de 1987. El código y los gráficos son de sus autores y de Topo Soft. La imagen de cinta no se distribuye.',
        nota_num="Esos bytes de código no son lo que uno espera. Solo <b style='color:var(--tinta);font-weight:400'>997 son código máquina</b>; los otros 3.935 son un programa MSX-BASIC tokenizado, que es el juego. Y los 1.566 sin identificar no son un hueco en el mapa: todos los bytes de la cinta tienen asignado su papel. Son aquellos cuyo <i>contenido</i> no hemos sabido nombrar, y está demostrado que el juego no los enseña nunca. <a href='BYTES-MUERTOS.html#se-busca'>Se buscan, vivos o muertos</a>: lo descartado, con qué medida, y cómo intentarlo.",
    ),
    'en': dict(
        titulo='Colt 36 (1987) — a commented disassembly',
        claim='A 1987 cassette tape, taken apart line by line. <b>All 34,239 bytes on it are accounted for</b> — and the game turned out to be written in BASIC.',
        ficha=['Topo Soft · <b>1987</b>', 'Graphics <b>LuigiLopez</b>', 'Music <b>Gominolas</b>', 'MSX1 · <b>64K</b>'],
        h_num='The game in numbers',
        cifras=[("100%", "of the binary accounted for"),
                ("65", "routines and tables named"),
                ("4", "level maps"),
                ("4,932", "bytes of code"),
                ("29,307", "bytes of data"),
                ("1,566", "bytes unidentified")],
        pie_leg='Documentation and preservation work on a 1987 game. The code and artwork belong to their authors and to Topo Soft. The tape image is not distributed.',
        nota_num="Those bytes of code are not what you would expect. Only <b style='color:var(--tinta);font-weight:400'>997 of them are machine code</b>; the other 3,935 are a tokenised MSX-BASIC program — the game itself. And the 1,566 unidentified bytes are not a gap in the map: every byte on the tape has been assigned a role. Those are the ones whose <i>contents</i> we could not name, and it is proven that the game never displays them. They are <a href='DEAD-BYTES.html#wanted'>wanted, dead or alive</a>: what has been ruled out, with what measurement, and how to have a go.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'The four levels', 'Los cuatro niveles',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the tape and the code',
      'empezar, la cinta y el c&oacute;digo'),
     ('DEAD-BYTES.html', 'BYTES-MUERTOS.html', 'Dead bytes', 'Bytes muertos',
      "a disassembly isn't finished when the code makes sense",
      'un desensamblado no termina cuando el c&#243;digo se entiende')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
    'THE-TAPE.html': 'UNDER-THE-HOOD.html',
    'LA-CINTA.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = []
