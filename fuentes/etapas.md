# Guía ETAPAS · Los cinco mensajes para construir tu app como una casa

Te la mando porque comentaste **ETAPAS**. Un mensaje por etapa, en orden. Avanzas cuando la anterior aguanta. Cambia lo que está entre [corchetes] y pégalos en el mismo proyecto de Claude Code.

## 1 · El terreno: para quién es
```
Vamos a construir una app por etapas. Esta es la etapa 1 y no se escribe código.

Mi idea: [qué hace, en una frase].
La va a usar: [quién, con su oficio].
Hoy lo resuelve con: [Excel, WhatsApp, una libreta].

Hazme cinco preguntas, una por una, para entender el problema. Con mis respuestas escribe TERRENO.md, de una página:
- a quién le quita qué problema,
- las tres cosas que la app sí hace en su primera versión,
- lo que se queda fuera de la primera versión,
- cómo sabré que funciona, con un número.
```
**Aguanta si:** lo lee alguien de ese oficio y dice «eso me pasa a mí».

## 2 · Los cimientos: qué datos guardas
```
Etapa 2: los datos. Lee TERRENO.md.

Dime qué tablas necesita la app, con sus campos, y cómo se conectan entre sí. Explícamelo con un ejemplo real de cada tabla, como si fuera una hoja de Excel.
Para cada dato dime quién lo ve y quién lo cambia.
Escríbelo en CIMIENTOS.md. Cuando te diga «va», crea la base de datos con reglas para que cada usuario vea solo lo suyo, y mete diez registros de prueba.
```
**Aguanta si:** entras con dos cuentas distintas y ninguna ve los datos de la otra.

## 3 · Los muros: qué pantallas hay
```
Etapa 3: las pantallas. Lee TERRENO.md y CIMIENTOS.md.

Haz la lista de pantallas. De cada una: para qué sirve, qué datos muestra, qué botones tiene y a dónde lleva cada botón. Máximo siete pantallas.
Cuando te diga «va», constrúyelas en blanco y negro, sin diseño, conectadas a los datos de prueba.
Cada pantalla tiene cuatro estados: vacía, cargando, con error y con datos.
```
**Aguanta si:** haces el recorrido completo en tu celular, de la primera pantalla a la última, sin que se trabe.

## 4 · Las instalaciones: pagos, correo y WhatsApp
```
Etapa 4: las conexiones con otros servicios: [pagos / correo / WhatsApp / mapas].

Conéctalas de una en una y en modo de prueba. Para cada una:
1. dime qué cuenta necesito abrir y qué llave tengo que poner en el archivo .env (yo la escribo, no me la pidas aquí);
2. haz la conexión desde el servidor;
3. dime qué pasa si el servicio no contesta y prográmalo;
4. dame una prueba que yo pueda hacer en dos minutos.
No pases a la siguiente hasta que te diga «funciona».
```
**Aguanta si:** haces una compra de prueba, llega el correo y la venta aparece en tu base de datos.

## 5 · La pintura: el diseño
```
Etapa 5: el diseño. La app ya funciona, así que no cambies qué hace ninguna pantalla.

Mi marca: [colores, logo, tres palabras que la describen].
Aplica: dos tamaños de letra, un solo color de acento para el botón principal, el mismo espacio entre elementos en todas las pantallas y textos que diga una persona, sin frases de anuncio.
Empieza por la pantalla que más se usa. Enséñamela y espera mi «va» antes de seguir con las demás.
Al final, repite todas las pruebas de las etapas 2, 3 y 4 y dime cuáles pasaron.
```
**Aguanta si:** las pruebas siguen pasando y a tu cliente se le antoja usarla.

## ¿Ya empezaste por la pintura?
Pega esto y te dice en qué etapa se te va a caer:
```
Revisa este proyecto como un supervisor de obra. Hay cinco etapas: terreno (para quién es), cimientos (datos y permisos), muros (pantallas), instalaciones (pagos, correo, WhatsApp) y pintura (diseño).
Dime de cada una si aguanta, si está a medias o si no existe, con la prueba de por qué. Dime por cuál empiezo a reparar.
```
