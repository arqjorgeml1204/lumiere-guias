# Guía DISEÑO · unslop: que tu app deje de verse hecha con IA

Lo que te mando por DM cuando comentas **DISEÑO**. unslop es una skill gratis para Claude Code (también funciona en Codex y Google Antigravity) que encuentra las huellas del diseño hecho con IA en tu app o tu página y la rehace pasada por pasada, como un diseñador. Funciona con Next.js, React, Vue, Svelte, Tailwind o HTML y CSS, en dashboards, apps y landing pages, y hasta en un sitio en vivo con solo el link.

## 1 · Instálala
En tu terminal (queda en todos tus proyectos):
```
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```
¿Solo en un proyecto? Corre el `install` desde la carpeta de ese proyecto y agrega `--scope local`.

Para revisar un sitio en vivo por su link, instala también Playwright en tu proyecto:
```
npm install -D playwright
npx playwright install chromium
```

## 2 · Córrela sobre tu app
Abre Claude Code en tu proyecto y escribe:
```
/unslop la pantalla principal de mi app
```
O con un link:
```
/unslop https://tu-sitio.com
```

## 3 · Qué va a hacer (en este orden)
1. **Auditoría:** te lista cada huella de diseño hecho con IA y dónde está: degradados morados, brillos, etiquetas con emoji, textos que gritan, espacios disparejos.
2. **Dirección:** te propone un carácter, un color y un detalle propio sacados de tu producto. **Revísala antes de decir que sí.**
3. **Nueve pasadas:** espacios, color, íconos, textos, tipografía, acomodo, detalles, imágenes y movimiento.
4. **Imágenes (opcional):** si tu portada necesita una escena, la puede generar con fal, Replicate, OpenAI o Higgsfield. Te enseña el prompt y te pregunta antes de cada imagen que cueste.

Prompt de arranque para que trabaje con calma:
```
Usa /unslop en mi página de inicio. Primero dame solo la auditoría y la dirección que propones, con 2 opciones de color. No cambies ningún archivo hasta que yo apruebe una. Después haz las pasadas de una en una y enséñame el antes y el después de cada una.
```

## Ojo
- Trabaja sobre una rama de git o una copia, para poder regresar si algo no te gusta.
- Si un servicio de imágenes te pide una llave (API key), ponla tú en tu configuración. Nunca la pegues en el chat.

Fuente (consultada el 05-dic-2026): https://github.com/heydamir/unslop (26,5 mil estrellas, licencia CC BY 4.0, de Damir Sokolovsky).
