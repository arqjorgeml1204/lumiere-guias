# Guía EDITOR · Claude Code edita tus videos

Hay cursos de cientos de dólares para esto. Aquí tienes las carpetas, los prompts y el orden. Lo pegas en Claude Code y sales con tu primer video.

## 1 · Las carpetas
Abre Claude Code en tus documentos y pega esto:
```
Crea en Documentos una carpeta llamada "mis-videos" con tres carpetas adentro:
- video-en-crudo
- referencias
- exports
Cuando termines, dime la ruta completa de cada una y quédate trabajando dentro de "mis-videos".
```
En **video-en-crudo** va lo que grabas, o tus notas de voz si no sales a cámara.

## 2 · Las herramientas
```
Instala FFmpeg y Remotion en mi computadora y confirma que funcionan.
1. Revisa primero si ya tengo Node.js y FFmpeg.
2. Si falta algo, dime qué vas a instalar y espera mi sí.
3. Crea un proyecto de Remotion dentro de "mis-videos" y agrégale sus skills oficiales.
4. Haz un video de prueba de 3 segundos con mi nombre y guárdalo en exports.
Al final enséñame la versión de cada herramienta y la ruta del video.
```

| Herramienta | Qué hace | Precio |
|---|---|---|
| FFmpeg | Corta, une y convierte video y audio | Gratis |
| Remotion | Textos, gráficos y animaciones con código | Gratis para ti y para empresas de hasta 3 empleados |

## 3 · Tu estilo
Mete en **referencias** los videos, las capturas y los creadores que te gustan. Luego:
```
Mira todo lo que hay en "referencias". Saca de cada video un cuadro por segundo con FFmpeg y analízalo.
Escribe un archivo ESTILO.md con:
- Colores (en hexadecimal) y para qué se usa cada uno.
- Tipografías, tamaño y posición de los textos.
- Cada cuántos segundos cambia la imagen.
- Cómo entran y salen los textos.
- Qué pasa en los primeros 2 segundos.
Mi gusto, dicho simple: texto naranja, cortes rápidos, fondo oscuro.
Hazme 3 preguntas si te falta algo.
```
Cambia la línea de «Mi gusto» por la tuya.

## 4 · Tu agente editor
```
Crea un agente de Claude Code llamado "editor" en .claude/agents/editor.md. Estas son sus reglas:
1. Lee ESTILO.md antes de tocar un video.
2. Toma el material de "video-en-crudo" y nunca lo modifica: trabaja con copias.
3. Transcribe la voz, quita silencios y repeticiones, y me enseña el guion de cortes antes de editar.
4. Pone subtítulos palabra por palabra y un gráfico cada 3 segundos, sincronizado con lo que digo.
5. Exporta en 1080x1920, 30 cuadros por segundo, a "exports".
6. Antes de decir que terminó, saca una hoja con un cuadro por segundo, la revisa y corrige textos cortados o encimados.
```

## 5 · Tu primer video
```
Usa el agente editor con el archivo más nuevo de "video-en-crudo".
Hazme un video vertical de menos de 60 segundos:
- Gancho en los primeros 2 segundos.
- Un gráfico para cada idea.
- Donde no haya imagen, busca video de apoyo en Pexels o Pixabay, o genéralo con código en Remotion.
- Cierre con una sola petición.
Enséñame primero el plan escena por escena.
```

## 6 · Hazlos en serie
```
Tengo varios audios en "video-en-crudo". Haz un video por cada uno con el mismo ESTILO.md.
Primero enséñame una tabla: archivo, gancho, duración y qué gráficos lleva.
Con mi sí, edítalos uno por uno y déjalos numerados en "exports".
```

## Corrige así
Di el segundo y el cambio. Con eso Claude lo encuentra a la primera:
- «En el segundo 4 el texto tapa mi cara: bájalo».
- «Del 10 al 15 va lento: cambia la imagen cada 2 segundos».
- «El naranja está muy fuerte: usa #FF8A3D en todos».

Fuentes: remotion.dev/docs/ai/claude-code y remotion.dev/docs/license (22-dic-2026) · ffmpeg.org · code.claude.com/docs.
