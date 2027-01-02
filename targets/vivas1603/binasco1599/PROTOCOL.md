# Parte apartada, escrita antes de copiar nada (2 de enero de 2027)

Archivo General de Simancas, Estado, legajo 1430 (Negociación de Génova), cartas del conde de Binasco, embajador en Génova, a Felipe III.

- **n.º 55** (PARES 3662586): carta de Génova, 25 de octubre de 1599, en claro, que acaba con un pasaje en números (imagen 3, abajo, e imagen 4, arriba).
- **n.º 56** (PARES 3662589): hoja con el título «Descifrado», de otra mano: el descifrado de la época de ese pasaje.
- **n.º 59** (PARES 3662598): duplicado de otra carta, 17 de noviembre de 1599.
- **n.º 60** (PARES 3662600): «Fragmento sobre las actividades de los venecianos…»; por el catálogo, probablemente el descifrado del pasaje en cifra del n.º 59.

De los n.º 59 y 60 solo se ha leído la ficha del catálogo. **No se ha abierto ninguna de sus imágenes.**

## Plan

1. Copiar la cifra del n.º 55 y el descifrado del n.º 56. Sacar de ese par la tabla de números y cerrarla en un commit.
2. Solo después, abrir los n.º 59 y 60. Copiar la cifra del n.º 59 sin mirar el n.º 60, leerla con la tabla sin cambiarla y comparar letra a letra con el n.º 60.
3. Medida: letras iguales tras alinear (mismo método que Des Mottes 1679 y Champlitte 1595), y la misma tabla con los valores barajados 1.000 veces, con semilla fija.
4. **Refutada** si coinciden menos de la mitad de las letras que salen, o si alguna baraja llega a lo de la copia real.
5. Si el n.º 59 no usa la misma cifra, o el n.º 60 no es su descifrado, se dice y no hay prueba.

## Añadido el 2 de enero de 2027, antes de abrir los n.º 59 y 60

- Al aplicar tablas publicadas después de copiar el n.º 55, la cifra resultó ser **Cp.39**, la de Génova 1597-1603, que Cyphersolver ya tiene en `targets/vivas1603` (Brice Dudout, con tablas parciales anteriores de Tomokiyo y Lasry). Cyphersolver lee con ella dos cartas de Binasco de febrero de 1600 (Estado 1430, n.º 169 y 170); los n.º 55-56 y 59-60 no están allí.
- Por eso la tabla de la prueba no sale solo de 55/56: es la tabla Cp.39 de Cyphersolver tal como estaba el 23-12-2026 (versión fijada en `transcripcion/clave_v1.tsv`) más los 11 códigos nuevos del par 55/56. No se cambia ningún valor de la base.
- Se miden dos cosas con la misma regla: (a) la tabla de Cyphersolver sola, (b) la misma con los 11 códigos nuevos. Medida, barajas (1.000, semilla 15991117) y criterios de refutación, los del plan de arriba. Programa: `analisis/probar_apartada.py`, escrito antes de abrir las imágenes.
