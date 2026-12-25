# Guía REGLAS · La plantilla de CLAUDE.md para no repetirle nada a Claude

Te la mando porque comentaste **REGLAS**. Crea un archivo llamado `CLAUDE.md` en la carpeta principal de tu proyecto. Claude Code lo lee solo cada vez que lo abres.

## La plantilla
Cópiala, cambia lo que está entre [corchetes] y guárdala:
```
# [Nombre de tu app]

## Qué es
[Agenda citas para dentistas. La usan la recepcionista y el doctor, desde el celular.]
Hecha con: [Next.js, Supabase, Tailwind].

## Cómo se prende y cómo se prueba
- Prender: `[npm run dev]` y abrir [http://localhost:3000]
- Probar: `[npm test]`
- Antes de decir «listo», corre las pruebas y enséñame el resultado.

## Qué no se toca
- [src/pagos/]: ni una línea sin preguntarme.
- La base de datos real: solo lectura. Los cambios se prueban en [la base de pruebas].
- El archivo .env: no lo abras ni escribas sus valores en el chat.
- No instales nada nuevo sin decirme para qué.

## Cómo quiero que me contestes
- En español, corto y sin tecnicismos.
- Primero qué cambiaste, luego qué falta.
- Si mi pedido se entiende de dos formas, pregúntame antes de escribir código.

## Cómo se ve
- Botón principal: [azul #1D4ED8]. Un solo color de acento.
- Letra: [Inter]. Se usa en celular, así que los botones miden 44 px o más.

## Errores que ya cometiste
- [Martes: borraste la columna «teléfono» al cambiar el formulario. Nunca borres columnas.]
```

## ¿Ya tienes el proyecto? Que la escriba Claude
```
Lee este proyecto y escribe un CLAUDE.md de menos de 200 líneas con: qué es la app, cómo se prende, cómo se prueba, qué no se toca y cómo se ve.
Compruébalo todo en el código: corre los comandos antes de anotarlos. Lo que no encuentres, pregúntamelo.
No pongas consejos generales de programación. Solo lo que es propio de este proyecto.
```

## La línea que lo hace mejor cada semana
Cada vez que Claude se equivoque, pega esto:
```
Eso estuvo mal: [qué hizo]. Corrígelo y agrega una línea en «Errores que ya cometiste» de CLAUDE.md para que no se repita. Una línea, concreta, con lo que sí debes hacer.
```

## Que no engorde
Cuando pase de 200 líneas:
```
Mi CLAUDE.md ya es muy largo. Quita lo repetido, lo que ya se ve en el código y las reglas de cosas que ya no existen. Déjalo en menos de 200 líneas y enséñame qué quitaste antes de guardar.
```

## Las que sirven para todos tus proyectos
Guárdalas en `~/.claude/CLAUDE.md`, en tu carpeta de usuario. Ahí van tu idioma, tu forma de trabajar y lo que nunca quieres que haga.

Fuentes: [Claude Code, memoria](https://code.claude.com/docs/en/memory).
