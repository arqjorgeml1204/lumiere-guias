# Guía PLANOS · los planos de tu app, antes de programar

Una skill gratis lee tu proyecto, decide qué planos necesita y te los escribe. Corriges una línea con la goma en lugar de tirar la pared.

## Instala la skill
Abre Claude Code y pega esto:
```
Instala la skill «planos-de-software» de https://github.com/arqjorgeml1204/lumiere-skills: copia la carpeta planos-de-software completa, con «referencia» y «scripts», dentro de ~/.claude/skills/. Confírmame que quedó y dime cómo la llamo.
```
Abre una sesión nueva en la carpeta de tu proyecto.

## Pídele los planos
```
Quiero agregar [LO QUE VAS A CONSTRUIR] a mi app. Es para [QUIÉN LO USA]. Antes de programar, escríbeme los planos.
```
Te los deja en `docs/planos/`, con las rutas reales de tu código:

| Plano | Qué contesta |
|---|---|
| PRD | Qué construyes, para quién y cómo sabes que funcionó |
| Design doc | Cómo lo haces y qué opciones tiraste |
| RFC | La decisión que tu equipo tiene que opinar |
| Comunicado | La noticia del lanzamiento, como si ya lo vendieras |

## ¿Usas Claude en el navegador?
Pega estos cuatro en un chat, en orden.

**1 · El PRD**
```
Escribe el PRD de [MI IDEA] en una página: el problema con un caso real, para quién es, qué entra en la primera versión, qué se queda fuera y cómo sé que funcionó, con un número y un plazo. Hazme primero las preguntas que te falten, máximo 5.
```
**2 · El design doc**
```
Con ese PRD escribe el design doc: cómo se construye, qué datos guarda, dos opciones para cada decisión importante, cuál eliges y qué sacrificas. Cierra con cómo lo pruebo y cómo regreso a la versión anterior.
```
**3 · El RFC**
```
De ese design doc saca la decisión más cara de revertir y escríbela como RFC: la propuesta, las opciones, tu recomendación, tres preguntas para mi equipo y la fecha límite para opinar.
```
**4 · La noticia, como en Amazon**
```
Escribe el comunicado de prensa del lanzamiento de [MI IDEA] como si ya se vendiera hoy: titular, el problema, la solución, una frase del cliente y cómo empezar. Menos de una página. Luego hazme las 5 preguntas más incómodas que haría un cliente.
```

## Pásale los planos a Claude
```
Lee docs/planos/ y programa solo los requisitos P0, uno por uno. Después de cada uno corre su prueba y enséñame el resultado antes de seguir.
```

Fuentes: [skill planos-de-software](https://github.com/arqjorgeml1204/lumiere-skills/tree/main/planos-de-software), [cómo escribe Amazon antes de construir](https://aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes) y [Learning, día 17](https://lumiereautomata.com/learning/prd-rfc-design-docs/), consultadas el 22 de diciembre de 2026.
