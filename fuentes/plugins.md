# Guía PLUGINS · 4 complementos gratis para las 4 manías de Claude Code

Lo que te mando por DM cuando comentas **PLUGINS**. Son cuatro complementos gratis y de código abierto, uno por manía. Instálalos de uno en uno y pruébalos en un proyecto que tenga Git: si algo no te convence, lo quitas.

Antes de empezar, pega esto una vez en Claude Code:
```
Voy a instalar cuatro complementos para Claude Code: Code Simplifier, ccusage, Serena y Superpowers. Antes de cada uno:
1) dime en una frase qué va a cambiar en mi forma de trabajar;
2) revisa que tenga lo que necesita (Node.js para ccusage, uv para Serena) y dime cómo instalarlo si falta;
3) no toques archivos de mi proyecto sin preguntarme.
```

## 1 · Escribe de más → Code Simplifier (plugin oficial de Anthropic)
Simplifica el código que Claude acaba de modificar para hacerlo más claro, **sin cambiar lo que hace**.

En Claude Code:
```
/plugin install code-simplifier@claude-plugins-official
```
Para usarlo, después de que Claude escriba algo:
```
Usa el agente code-simplifier sobre los archivos que cambiaste en esta sesión. Antes de aplicar, enséñame qué quitaría y por qué no cambia el comportamiento.
```

## 2 · Gasta sin que lo veas → ccusage
Lee tus registros locales de Claude Code y te muestra cuánto has usado, por día y en **bloques de cinco horas**. No amplía tu límite: te deja verlo venir.

En tu terminal (necesitas Node.js):
```
npx ccusage@latest blocks
```
Para que Claude te lo resuma:
```
Corre npx ccusage@latest blocks y dime en dos frases cuánto llevo del bloque actual y qué tareas de hoy fueron las más pesadas.
```

## 3 · Relee archivos → Serena
Le da a Claude herramientas de **índice de código**: encuentra la función, la clase o quién la usa sin abrir archivo por archivo.

En tu terminal (necesitas [uv](https://docs.astral.sh/uv/getting-started/installation/)):
```
uv tool install -p 3.13 serena-agent
serena init
```
Después conéctalo a Claude Code con las instrucciones oficiales para clientes: https://oraios.github.io/serena/02-usage/030_clients.html (no lo instales desde un marketplace: el propio proyecto dice que esos comandos están desactualizados).

## 4 · Se salta pasos → Superpowers
Le pone una **escalera de trabajo**: primero diseño, luego plan, y después pruebas y código en pasos chicos.

En Claude Code:
```
/plugin install superpowers@claude-plugins-official
```
Para probarlo:
```
Quiero agregar <tu función> a mi proyecto. Antes de escribir código, hagamos el diseño y el plan con Superpowers y espera mi «sí» en cada paso.
```

---
Ninguno de los cuatro necesita que pegues contraseñas ni llaves en el chat. Si alguno te las pide, detente.

Fuentes (consultadas el 29-nov-2026): anthropics/claude-plugins-official (plugin code-simplifier), github.com/ccusage/ccusage, github.com/oraios/serena, github.com/obra/superpowers. Lumière Autómata · lumiereautomata.com
