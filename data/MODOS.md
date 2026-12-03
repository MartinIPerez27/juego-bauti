# MODOS DE JUEGO DE CHOQUE DE HÉROES

Lista de todos los modos elegidos y sus reglas. Las constantes están en `balance_params` y se pueden cambiar sin tocar código.

| Modo | Jugadores | Estado |
|---|---|---|
| PARES Y BATALLA (modo principal) | 2 o más, o contra la máquina | Prototipo hecho; reglas en `PLAN.md` |
| BIBLIOTECA | 1 | Prototipo hecho |
| DRAFT | 2 o máquina | Prototipo hecho |
| PERSONAJE vs PERSONAJE | 2 o más, o contra la máquina | Reglas abajo |
| ELEGÍ UNO | 1 | Reglas abajo, TIER calibrados |
| PIEDRA, PAPEL Y TIJERA DE PODERES | — | Descartado por el usuario (19/11) |
| CARRERA DE HÉROES | — | Descartado (no gustó) |
| EQUIPO PERFECTO | — | Descartado por el usuario (19/11) |
| DESAFÍO DEL DÍA | — | Descartado por el usuario (19/11) |

## Regla general de la batalla por equipos
Competir en una arena favorable **no alcanza para ganar**. El puntaje de un equipo es la suma de lo que rinde cada integrante en esa arena. Las 2 estadísticas de la arena pesan 3 veces, pero las otras 4 siguen contando. Comprobado: el equipo de Hulk, Hombre Hormiga y Batman pierde en las 8 arenas contra Doom Emperador, Galactus y Fénix. En "Ciudad en ruinas", que favorece a Hulk, el resultado es 181,5 contra 281.

## PERSONAJE vs PERSONAJE
Cada jugador arma un héroe con 6 espacios vacíos: inteligencia, fuerza, velocidad, aguante, poder y combate.
1. Antes de empezar se define la cantidad de rondas y quiénes juegan (personas o máquina).
2. En cada turno, el jugador gira la ruleta y le toca una carta al azar del catálogo.
3. Ve las estadísticas de esa carta y elige **una** de ellas, entre las que todavía tiene vacías. Se queda con ese valor en ese espacio.
4. Se repite hasta completar los 6 espacios. Cada jugador gira su propia ruleta y le tocan cartas distintas.
5. Gana la ronda el héroe con mejor **poder general**, que es el promedio de sus 6 estadísticas.
6. Después de todas las rondas gana quien más rondas ganó.

Supuestos que tomé y se pueden cambiar:
- Cada espacio solo se llena con la misma estadística (la fuerza de una carta va al espacio de fuerza).
- Si hay empate en una ronda, los dos suman un punto.
- La máquina elige siempre la mejor opción disponible.

## ELEGÍ UNO (modo individual)
1. Hay 6 espacios vacíos.
2. En cada tirada, la ruleta ofrece **una carta distinta por cada espacio libre**, mostrando su valor en esa estadística.
3. El jugador se queda con **una sola opción**. Ese espacio queda fijo.
4. Se vuelve a girar solo para los espacios que siguen libres, hasta completar los 6.
5. Al final, el héroe formado recibe un TIER: D, C, B, A, S o S+.
6. **Solo se gana con S+.** Si no se logra, se pierde y se puede reintentar.

**TIER.** Se calcula con el percentil promedio de lo obtenido dentro del catálogo (el percentil dice qué tan arriba está un valor respecto de todas las cartas). Cortes calibrados con 100.000 partidas simuladas, eligiendo siempre la mejor opción:

| TIER | Percentil promedio mínimo | Aprox. de las partidas |
|---|---|---|
| D | menos de 0,665 | 20 % |
| C | 0,665 | 30 % |
| B | 0,736 | 25 % |
| A | 0,791 | 15 % |
| S | 0,838 | 8 % |
| S+ | 0,887 **y** las 6 estadísticas entre el 20 % mejor del catálogo | **unos 0,9 %** (1 de cada ~115) |

**Qué hace difícil al S+.** Hay que conseguir lo mejor de **cada** estadística. Con el catálogo actual, "entre lo mejor" significa, como mínimo, valores de inteligencia 90, fuerza 95, velocidad 80, aguante 95, poder 95 y combate 90. Ninguna estadística floja se compensa con otra.

Para que sea más fácil o más difícil se cambia el piso de S+ (`elegiuno_piso_splus`: 0,8 es "el 20 % mejor"; 0,9 lo deja en 1 de cada ~1.250). Los cortes se recalculan con `python3 tools/sim_elegi_uno.py --save` cuando crezca el catálogo.

## Preguntas abiertas
1. PERSONAJE vs PERSONAJE: ¿cada jugador gira su propia ruleta y le tocan cartas distintas? (Lo asumí así.)
2. PERSONAJE vs PERSONAJE: ¿el empate da un punto a cada uno?
3. ELEGÍ UNO: ¿el piso de S+ en "el 20 % mejor" (≈ 1 de cada 115) te parece bien de difícil?

## Modos nuevos del prototipo (reglas que tomé; se pueden cambiar)
- **DRAFT (estilo FUT):** 5 rondas. En cada turno el jugador ve 5 cartas nuevas (nunca repetidas), con su habilidad escrita, y elige 1. La voz dice "elegiste a XXX" y su habilidad. La máquina toma la de más poder. Al final, batalla de 5 contra 5 con arena al azar.

## Cambios de la devolución del 19/11
- Equipos de hasta 5 héroes. Se elige MARVEL, DC o LOS DOS antes de empezar. Al encontrar un par la voz dice "¡Bien, NOMBRE! ¡Conseguiste a XXX!".
- PERSONAJE vs PERSONAJE y ELEGÍ UNO narran lo elegido ("¡Elegiste la FUERZA de HULK!").
- Las 8 arenas tienen escenas de pantalla completa con animación.

## Cambios de la devolución del 03/12
**PARES Y BATALLA**
- *Pares a buscar*: libre, desde 4 hasta la cantidad de personajes de la biblioteca (o del universo elegido).
- *Cartas por turno*: de 2 a 10 (antes siempre 2).
- *Puntos para ganar*: reemplaza a las "rondas". Gana quien llega primero a esa cantidad de rondas ganadas. El máximo es el que permiten las cartas: `(pares ÷ 2) ÷ héroes por equipo`. Si se acaban las cartas antes, gana quien más suma.
- Cada jugador ve abajo sus cartas en abanico y puede tocar el mazo para verlas ordenadas de la más a la menos poderosa. Al terminar los pares las cartas se ordenan solas por NIVEL.
- Al llevarse un par, las cartas que quedan se acomodan y crecen para llenar el tablero.
- La narración de la batalla recorre los duelos (el mejor de cada equipo contra el mejor del otro): habilidad, estadística que decide, ventaja de elemento y por qué el total del equipo da el resultado.
- Las 8 arenas usan fotos reales (Wikimedia Commons / NASA; créditos en `prototipo2/arenas/CREDITOS.md`).

**NIVEL de la carta (reemplaza al promedio).** Las 6 estadísticas se ordenan de mayor a menor y pesan 30 / 22 / 17 / 13 / 10 / 8 %. Así un héroe especialista (por ejemplo, muy rápido) no queda castigado por sus puntos flojos. Las arenas y la batalla siguen usando las estadísticas reales, no el NIVEL. En PERSONAJE vs PERSONAJE, el "promedio" del héroe armado sigue siendo el promedio de sus 6 espacios.

**Nombres de estadísticas:** CEREBRO pasa a INTELIGENCIA y AGUANTE pasa a RESISTENCIA (en todo el juego).
**PERSONAJE vs PERSONAJE:** rondas libres (1 a 99) y carta más grande.
**ELEGÍ UNO:** se puede elegir MARVEL, DC o LOS DOS.
**DRAFT:** cartas más grandes.
