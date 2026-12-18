# Guía PASOS · una escena en Blender con Claude, en 8 prompts

Así se hizo la calle del reel: Claude Code escribió el código en Python y Blender lo corrió en una laptop. Sin fotos ni texturas bajadas.

Lo que corrimos completo es el script, que está al final. Los 8 prompts piden lo mismo, paso por paso; tu resultado va a variar, así que revisa cada render antes de seguir.

## Antes de empezar
- Instala [Blender](https://www.blender.org/download/), que es gratis. Usamos la versión 4.5.
- Ten Claude Code. Si usas Claude en el chat, copia el script que te dé y córrelo tú.
- Para correr un script sin abrir la ventana de Blender: `blender -b -P escena.py`.

**La regla:** un prompt por mensaje. Mira el render. Si algo está mal, corrígelo en ese paso y no al final.

## 1 · Bloques
```
Escribe un script de Blender en Python que arme una calle de 140 m con edificios a los dos lados. Solo bloques grises, sin detalle. Pon la cámara a 1,65 m, al centro de la calle, mirando al fondo, en vertical 1080×1920. Renderiza un cuadro.
```

## 2 · Modelo
```
Ahora modela cada pieza: ventanas con marco, balcones con barandal en los pisos de arriba, una cornisa, una puerta por edificio y postes de luz. Todo sigue gris.
```

## 3 · Color
```
Ponle a cada fachada un color plano de colonia (terracota, mostaza, añil, rosa, verde, crema). Sin luz todavía: solo el color.
```

## 4 · Textura
```
Ponle textura con nodos, sin imágenes: grano al asfalto, ladrillo a una de cada tres fachadas y relieve a la cantera.
```

## 5 · Materiales
```
Define qué brilla y qué es mate: vidrio que refleja, herrería un poco metálica, asfalto mate. Agrega 9 charcos que reflejen como espejo.
```

## 6 · Cielo
```
Cambia el fondo por un cielo físico (Nishita) de atardecer.
```

## 7 · Sol
```
Pon el sol bajo, a 6 grados, al fondo de la calle, con luz cálida, para que las sombras se alarguen hacia la cámara.
```

## 8 · Aire
```
Agrega vapor ligero: una caja de volumen sobre la calle (no en el mundo, porque en EEVEE se come el cielo), con dispersión hacia adelante para que se vean los rayos de sol.
```

## El script completo de la calle
Si prefieres empezar por lo que ya funciona, descarga [calle_8_pasos.py](https://arqjorgeml1204.github.io/lumiere-guias/pasos/calle_8_pasos.py) y córrelo:
```
blender -b -P calle_8_pasos.py -- mi_calle 1-8
```
Deja los ocho renders en la carpeta `mi_calle`. Luego pídele a Claude que cambie los colores, los edificios o la hora.

## Lo que salió
| | Paso 1 | Paso 8 |
|---|---|---|
| Edificios | 28 | 28 |
| Triángulos | 362 | 25 708 |
| Materiales | 3 | 37 |
| Imágenes bajadas | 0 | 0 |

## Si algo sale mal
- **El paso 8 sale negro:** la niebla quedó en el mundo y se come el cielo. Pide que la mueva a una caja de volumen que cubra solo la calle.
- **Todo se ve oscuro con la niebla:** baja la densidad. Con 0.006 se ve el fondo; con 0.012 se pierde.
- **El sol pega por detrás de la cámara:** dile «el sol debe quedar al fondo de la calle, de frente a la cámara».
