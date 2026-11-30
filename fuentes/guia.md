# Guía GUIA · IA sin sobrecostos: instala ECC, la configuración que ganó un hackathon de Anthropic

Lo que te mando por DM cuando comentas **GUIA**. ECC (antes «Everything Claude Code») es un repositorio abierto, licencia MIT, de Affaan Mustafa: agentes, skills, hooks y reglas listos para Claude Code. Aquí lo instalas sin duplicar nada y lo usas para gastar menos en tokens.

Antes de empezar, pega esto una vez en Claude Code:
```
Voy a instalar ECC (github.com/affaan-m/ECC) como plugin de Claude Code. Antes de cada paso:
1) dime en una frase qué va a cambiar en mi forma de trabajar;
2) revisa que no tenga ya otra instalación de ECC (plugin o copia manual) para no duplicarla;
3) no toques archivos de mi proyecto sin preguntarme.
```

## 1 · Instálalo como plugin (una sola vía)
En Claude Code:
```
/plugin marketplace add https://github.com/affaan-m/ECC
/plugin install ecc@ecc
```
Abre una sesión nueva y comprueba que aparece `ecc@ecc`:
```
/plugin list
```
Usa solo una vía de instalación: el propio README pide no instalar el plugin y además copiar sus hooks a mano.

## 2 · O con el asistente guiado (si prefieres la terminal)
Necesitas Node.js:
```
npx ecc-universal@2.2.3 setup
```

## 3 · Elige solo lo que vas a usar
Son 72 agentes, 328 skills y 99 comandos (cifras del README al 29-nov-2026). No los cargues todos: menos contexto, menos tokens.
```
Revisa los agentes y skills de ECC que tengo instalados y dime cuáles me sirven para un proyecto de <tu tipo de proyecto>. Propón una lista corta y explícame cómo desactivar el resto.
```

## 4 · Planea antes de programar (gastas menos en correcciones)
```
Antes de escribir código, usa el agente de planeación de ECC para dividir esta tarea en pasos verificables: <tu tarea>. No programes hasta que yo apruebe el plan.
```

## 5 · Revisión de seguridad antes de publicar
```
Usa el agente de revisión de seguridad de ECC sobre los cambios de esta sesión. Dame solo los hallazgos reales, con archivo y línea, y cómo arreglarlos.
```

## 6 · Que aprenda de tu forma de trabajar
ECC incluye aprendizaje continuo: lee tu historial y convierte patrones repetidos en skills reutilizables.
```
Revisa mi historial de Git de las últimas semanas y propón 3 skills reutilizables con lo que más repito. Muéstrame cada una antes de guardarla.
```

**Seguridad:** nunca pegues contraseñas, llaves de API ni datos de clientes en el chat. Instala ECC solo desde el repositorio oficial (github.com/affaan-m/ECC) o el paquete `ecc-universal` de npm.

Fuentes: README de github.com/affaan-m/ECC (consultado el 29-nov-2026: 312 807 estrellas, 72 agentes, 328 skills, 99 comandos, instalación `ecc@ecc` y `ecc-universal@2.2.3`).
