# Tu plano en un recorrido 3D, con siete prompts de Claude

Con estos prompts obtienes una sola página web: tu cliente la abre y camina la casa con el teclado o con el dedo. No necesitas Blender ni un programa de video.

**Antes de empezar:** una imagen clara del plano, con medidas legibles. Pega un prompt a la vez, abre lo que te entrega y corrige ahí mismo antes de pasar al siguiente. En nuestra prueba los siete funcionaron en orden, con 13 rondas de correcciones en total, sobre todo en la casa, los muebles y la portada. Dile lo que ves («la sala está oscura», «esa puerta tapa la ventana») y Claude lo arregla. Si el plano es de un cliente, pídele permiso antes de subirlo.

## 1 · Leer el plano
```
Te adjunto la imagen de un plano arquitectónico. Todavía no escribas código.
Léelo y dame una tabla con: cada cuarto, su ancho y largo en metros, sus m², sus puertas (a qué cuarto dan) y sus ventanas (en qué muro).
Dime la medida total de la casa y comprueba que los cuartos sumen esa medida.
Si algo no se lee o no cuadra, pregúntame. No inventes medidas.
Si falta la altura de puertas y ventanas, propón una y márcala como supuesto. Dime también si las medidas son a eje de muro y hacia dónde está el norte.
```

Te va a devolver preguntas. Contéstalas; si no sabes alguna, escribe: «usa tus supuestos y sigue».

## 2 · Construir la casa en una sola página
```
Con esa tabla, construye la casa en 3D con Three.js en UN solo archivo HTML que se abra en el navegador.
Muros de 2.70 m de alto y 15 cm de espesor, con los huecos de puertas y ventanas en su lugar, piso, techo y jardín.
Quiero caminarla a la altura de los ojos (1.60 m): con W A S D y el ratón en la computadora, y con botones en pantalla y arrastrando el dedo en el celular. Que no se atraviesen los muros.
Agrega un botón «Vista de arriba» que quite el techo y muestre la casa completa.
Que los interiores se vean claros de día, con sombras suaves y sin rendijas de luz en las esquinas. Cada muro en una sola pieza.
Antes de entregar, revisa que abra sin errores.
```

## 3 · Muebles en tres estilos
```
Amuebla cada cuarto según su uso, con muebles hechos en el mismo código (nada de modelos descargados), a escala real, sin tapar puertas ni ventanas, sin que un mueble atraviese a otro y dejando al menos 60 cm para pasar. Que se reconozcan: cojines, patas, jaladeras; no cajas lisas.
Agrega un botón para cambiar entre tres estilos: Moderno, Escandinavo y Lujo cálido. Cada estilo cambia los colores y materiales de muebles, piso y muros.
Antes de entregar, revisa que abra sin errores.
```

## 4 · La luz del día
```
Agrega un control de hora, de 6:00 a 22:00. El sol cambia de posición y de color, entra por las ventanas y hace sombras. Al atardecer la luz se vuelve cálida y de noche se encienden las lámparas de cada cuarto.
Los cuartos sin ventana llevan su luz encendida también de día.
Usa la posición real del sol para la latitud de mi ciudad: [ciudad]. Dime qué fecha supusiste y hacia dónde pusiste el norte para que te corrija.
Antes de entregar, revisa que abra sin errores.
```

## 5 · Recorrido guiado
```
Agrega un botón «Recorrido» que lleve la cámara sola por todos los cuartos, pasando por las puertas y sin cruzar muros.
En cada cuarto se detiene unos segundos y muestra su nombre, sus m² y una frase corta de lo que más vale de ese espacio, basada solo en lo que sí tiene el plano.
Que la cámara no pase a menos de 20 cm de muros, puertas abiertas o muebles, y que nunca se quede viendo una pared.
Antes de entregar, revisa que abra sin errores.
```

## 6 · Portada con tus datos
```
Agrega una portada antes de entrar, con: nombre del proyecto, m² totales (la suma de los cuartos), y los botones «Entrar» y «Recorrido guiado».
Agrega un botón de contacto siempre visible.
DATOS:
- Proyecto: [nombre]
- Mi nombre o despacho: [nombre]
- Mi WhatsApp: [número con lada]
Si me falta un dato, déjalo marcado entre corchetes y dímelo.
Antes de entregar, revisa que abra sin errores.
```

## 7 · El mensaje para ofrecerlo
```
Escríbeme el mensaje de WhatsApp para ofrecer este recorrido a una constructora o inmobiliaria.
Máximo 90 palabras, en español de México, de tú, sin palabras infladas. Que empiece por su problema: sus clientes no entienden los planos. Que ofrezca hacerles uno de muestra con un plano suyo y termine con una sola pregunta.
DATOS:
- A quién le escribo: [nombre y empresa]
- Qué vende: [casas, departamentos, locales]
- Enlace de mi recorrido: [enlace]
- La muestra es: [gratis o con costo]
No prometas ventas ni inventes resultados.
```

## La casa del video
Es el resultado de estos prompts y la puedes caminar: https://arqjorgeml1204.github.io/lumiere-guias/casa/demo.html
El plano es de ejemplo. Necesita una computadora o un celular con buena gráfica.

## Cómo compartirlo
El resultado es un archivo `.html`. Si lo hiciste en claude.ai, usa el botón de publicar del artefacto y comparte ese enlace. Si lo tienes como archivo, súbelo a cualquier hospedaje de páginas (por ejemplo, GitHub Pages).
Antes de mandarlo a un cliente, ábrelo en tu celular y en el suyo: un equipo con poca memoria puede tardar o cerrarse.
