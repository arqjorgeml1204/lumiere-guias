# Guía ESTUDIO · 3 skills gratis para hacer videos animados con Claude Code

Lo que te mando por DM cuando comentas **ESTUDIO**. Son tres proyectos gratis y de código abierto: uno hace la película, otro maneja Blender y otro pone el sonido. Instálalos de uno en uno y prueba cada uno con un video corto antes de juntarlos.

Antes de empezar, pega esto una vez en Claude Code:
```
Voy a instalar tres herramientas para hacer videos animados contigo: Lemo-Opuscar, Blender Skills y earshot. Antes de cada una:
1) dime en una frase qué hace y qué necesita mi computadora (Python, Node.js, Blender, uv);
2) revisa qué tengo instalado y dime cómo instalar lo que falte, sin instalarlo tú;
3) no toques archivos de mi proyecto sin preguntarme.
```

## 1 · La película → Lemo-Opuscar
99 estilos de película (pizarrón, acuarela, anime de los 80, neón…). Le das una historia en una frase y el agente la dirige, la dibuja con código, le pone narración y música. Sin generador de video: todo sale de código. Galería con un corto de muestra por estilo: https://lemomo-ai.github.io/lemo-opuscar/

En tu terminal:
```
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```
Primer video (sube el esfuerzo con `/effort high`):
```
Haz una película de 30 segundos en estilo watercolor, vertical 1080x1920, sobre cómo arrancó mi negocio. Antes de renderizar, enséñame el storyboard.
```

## 2 · El 3D → Blender Skills
94 skills para que Claude maneje Blender por ti: modelado, materiales, iluminación, escenas, estilos de arte y exportación. Trabaja con Blender MCP, así que necesitas Blender abierto. Sitio: https://blender-skills.vercel.app/

1. Instala Blender (3.0 o más nuevo) y uv.
2. En Blender instala el complemento de BlenderMCP (`addon.py` de https://github.com/ahujasid/blender-mcp), abre la pestaña **BlenderMCP** con la tecla N y pulsa **Connect to Claude**.
3. En tu terminal, dentro de tu proyecto:
```
git clone https://github.com/arjun988/blender-skills.git
claude mcp add blender cmd /c uvx --python 3.11 blender-mcp
```
4. Copia la carpeta `blender-skills/.claude/skills` dentro de la carpeta `.claude` de tu proyecto.

Primer encargo:
```
Con Blender, arma una escena isométrica de un escritorio con una computadora, una lámpara y una planta, luz cálida de atardecer. Dime qué skill vas a usar antes de empezar.
```

## 3 · El sonido → earshot
Le da oídos a Claude: escucha un archivo y te dice qué suena y en qué segundo, y saca efectos de un catálogo de 922 sonidos hechos con código. Corre en tu computadora (CPU), sin internet para generar. Escucha todos los sonidos: https://leonxlnx.github.io/earshot-site/

En Claude Code:
```
/plugin marketplace add Leonxlnx/earshot
/plugin install earshot@earshot
```
Para usarlo con tu video:
```
Escucha la pista de audio de mi video, dime segundo a segundo dónde faltan efectos y propón uno del catálogo de earshot para cada momento. No mezcles nada hasta que yo apruebe la lista.
```

## Juntos
```
Con Lemo-Opuscar haz un video de 30 segundos sobre <tu tema>; si una escena necesita 3D, ármala en Blender; al final usa earshot para revisar el sonido y proponer efectos. Enséñame el storyboard y la lista de efectos antes de renderizar.
```

Fuentes (consultadas el 05-dic-2026): README de https://github.com/lemomo-ai/lemo-opuscar · https://github.com/arjun988/blender-skills y su guía de Blender MCP · https://github.com/Leonxlnx/earshot. Los tres son de código abierto; revisa la licencia de cada uno si vas a usar sus materiales en un producto comercial.
