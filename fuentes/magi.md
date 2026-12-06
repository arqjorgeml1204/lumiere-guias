# Guía MAGI · de cubos en Blender a video con MAGI-2

Lo que te mando por DM cuando comentas **MAGI**. Es el flujo para armar una toma con bloques en Blender y pasársela a **MAGI-2** (el modelo de video de Sand AI) como referencia, más un prompt para empezar.

> Datos consultados el 5 de diciembre de 2026. Los precios de los modelos de IA cambian seguido: revisa la página oficial antes de gastar.

## Qué es MAGI-2
- Lo lanzó **Sand AI** el 24 de noviembre de 2026: video de hasta **30 segundos en 1080p**, a 25 cuadros por segundo, **con sonido** (voces con labios sincronizados, efectos, ambiente y música). Fuente: [sand.ai/blog/magi-2](https://sand.ai/blog/magi-2/).
- Acepta **referencias**: hasta 10 imágenes, 5 videos y 5 audios por petición, y también edita video.
- En la tabla de **imagen a video** de [Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/image-to-video) quedó en el lugar 1 (1163 puntos), justo arriba de Seedance 2.5 (1161). Ahí mismo lista el precio por API en 1080p: **4,80 USD por minuto** contra **34,12 USD** de Seedance 2.5 (unas 7 veces menos).
- Hay una versión más chica de pesos abiertos, **MAGI-2 Preview** (clips de 10 s, licencia Apache 2.0), en [Hugging Face](https://huggingface.co/sand-ai/MAGI-2-preview). Para correrla en tu equipo necesitas una tarjeta de video muy grande.

## El flujo, paso a paso
1. **Bloquea la toma en Blender.** Solo cubos: calle, edificios y coches como cajas de colores. No pierdas tiempo en materiales; lo que importa es el movimiento y el encuadre.
2. **Anima la cámara y los objetos.** Pon llaves (I) al inicio y al final de cada coche y de la cámara. Una cámara baja y detrás del coche da sensación de persecución.
3. **Revisa el encuadre** con el visor en modo sólido (Z → Sólido). Lo que ves ahí es lo que la IA va a seguir.
4. **Exporta el video.** En Propiedades de salida elige FFmpeg → MPEG-4, 16:9, y renderiza con el motor Workbench (es casi instantáneo). Que dure lo mismo que el clip que quieres.
5. **Súbelo como referencia** en [sand.ai](https://sand.ai) y escribe el prompt (abajo). Si quieres un estilo de color, agrega también una imagen de referencia.
6. **Ajusta y repite.** Si la IA se aleja de tu toma, dilo en el prompt («sigue exactamente el movimiento de la cámara del video de referencia») o simplifica el bloqueo.

## Prompt para empezar
```
Usa el video de referencia como guía exacta de la cámara, el encuadre y el movimiento de los coches.
Convierte los bloques en una escena realista de cine: el bloque rojo es un deportivo rojo brillante, el bloque azul es una patrulla con torreta encendida.
Calle de una ciudad de noche, lluvia, asfalto mojado con reflejos de neón, edificios con ventanas iluminadas, niebla ligera.
Sonido: motor acelerando, sirena que se acerca, lluvia y llantas sobre agua.
Estilo: película de acción, colores cian y naranja, 1080p.
```

## Cuánto cuesta (cuenta rápida)
Con el precio que lista Artificial Analysis (4,80 USD por minuto en 1080p): un clip de 10 s ≈ 0,80 USD y uno de 30 s ≈ 2,40 USD. Cada intento cuenta: haz pruebas cortas antes del clip largo.

## Cuidados
- Usa solo modelos, marcas y personajes que sean tuyos o que tengas permiso de usar.
- No subas fotos o videos de personas sin su permiso.
- Lo que muestra el reel como «resultado» son **ilustraciones conceptuales**, no salidas de MAGI-2: el resultado real depende de tu bloqueo y de tu prompt.
