# Guía PASOS · una escena en Blender con Claude, en 8 prompts

De bloques grises a escena de película. Ocho prompts, uno por mensaje, en este orden.

## Antes de empezar
- Instala [Blender](https://www.blender.org/download/), que es gratis.
- Ten Claude Code. Si usas Claude en el chat, copia el script que te dé y córrelo tú.
- Para correr un script sin abrir la ventana de Blender: `blender -b -P escena.py`.

**La regla:** un prompt por mensaje. Mira el render. Si algo está mal, corrígelo en ese paso y no al final.

## 1 · Bloques
```
Escribe un script de Blender en Python que arme una calle angosta de pueblo mexicano, con edificios de distintas alturas a los dos lados y la torre de una iglesia al fondo. Marca también dónde van un coche, una bici, una banca y los postes. Solo bloques grises, sin detalle. Pon la cámara a 1,65 m, al centro de la calle, mirando al fondo, en vertical 1080×1920. Renderiza un cuadro.
```

## 2 · Modelo
```
Ahora modela cada pieza: ventanas con marco y contraventanas, balcones con barandal de herrería, cornisas, puertas de madera con arco, tejas, faroles, cables, macetas con bugambilias, toldos, el coche, la bici, la banca y un empedrado piedra por piedra. Todo sigue gris.
```

## 3 · Color
```
Ponle a cada fachada un color plano de colonia (terracota, mostaza, añil, rosa, verde, crema), bugambilias magenta, tejas naranjas y el coche turquesa. Sin luz todavía: solo el color.
```

## 4 · Textura
```
Ponle textura con nodos, sin imágenes: piedra áspera al empedrado, cal manchada y despostillada a las fachadas, ladrillo donde se cayó el aplanado, veta a la madera y relieve a la cantera.
```

## 5 · Materiales
```
Define qué brilla y qué es mate: vidrio que refleja, herrería un poco metálica, coche brillante y muros mates. Moja el empedrado y agrega charcos que reflejen las fachadas como espejo.
```

## 6 · Cielo
```
Cambia el fondo por un cielo de atardecer con nubes grandes en naranja, rosa y violeta, y deja que los charcos lo reflejen.
```

## 7 · Sol
```
Pon el sol bajo, a 6 grados, detrás de la torre, al fondo de la calle, con luz cálida, para que las sombras se alarguen hacia la cámara. Prende los faroles y algunas ventanas.
```

## 8 · Aire
```
Agrega vapor ligero: una caja de volumen sobre la calle (no en el mundo, porque en EEVEE se come el cielo), con dispersión hacia adelante para que se vean los rayos de sol.
```

## Un script para arrancar ya
Si prefieres empezar con una calle sencilla ya armada, descarga [calle_8_pasos.py](https://arqjorgeml1204.github.io/lumiere-guias/pasos/calle_8_pasos.py) y córrelo:
```
blender -b -P calle_8_pasos.py -- mi_calle 1-8
```
Deja los ocho renders en la carpeta `mi_calle`. Luego pídele a Claude que cambie los colores, los edificios o la hora.

## Si algo sale mal
- **El paso 8 sale negro:** la niebla quedó en el mundo y se come el cielo. Pide que la mueva a una caja de volumen que cubra solo la calle.
- **Todo se ve oscuro con la niebla:** baja la densidad. Con 0.006 se ve el fondo; con 0.012 se pierde.
- **El sol pega por detrás de la cámara:** dile «el sol debe quedar al fondo de la calle, de frente a la cámara».
