# Guía REVISA · cómo revisar el código que te escribe la IA

Lo que te mando por DM cuando comentas **REVISA**. La IA ya escribe buena parte del código, pero si nadie lo lee, nadie sabe qué hace. No necesitas ser experto: necesitas un método.

## 7 preguntas antes de aceptar un cambio
1. **¿Qué pedí y qué cambió?** Compara tu pedido con la lista de archivos tocados. Si cambió cosas que no pediste, pregunta por qué.
2. **¿Lo entiendo en voz alta?** Si no puedes explicar en una frase qué hace cada parte, todavía no lo apruebes.
3. **¿Qué pasa si algo viene vacío o raro?** Un campo vacío, un número negativo, un archivo enorme, sin internet. Ahí se rompe casi todo.
4. **¿Toca datos o dinero?** Contraseñas, llaves, pagos, borrar registros: revísalo con más calma y pide una segunda opinión.
5. **¿Hay llaves o contraseñas escritas en el código?** Nunca deben quedar ahí; van en variables de entorno o en un gestor de secretos.
6. **¿Qué prueban las pruebas?** Que pasen todas no basta: lee qué revisan. Si nadie pensó en un caso, ninguna prueba lo va a atrapar.
7. **¿Lo puedo deshacer?** Trabaja en una rama de git y haz commits pequeños, para volver atrás si algo sale mal.

## El prompt: que Claude te explique el código
Pégalo en un chat nuevo junto con el archivo o el cambio (el diff):
```
Eres mi revisor de código. Te voy a pasar un archivo (o un cambio) que escribió una IA.
1. Explícame en lenguaje sencillo qué hace, bloque por bloque, como si yo no supiera programar.
2. Señala las líneas donde podría fallar: datos vacíos o raros, errores de red, permisos, dinero o datos personales.
3. Dime si ves contraseñas, llaves o datos sensibles escritos en el código.
4. Dime qué casos NO cubren las pruebas que existen y propón 3 pruebas nuevas.
5. Termina con: «Lo aprobaría / No lo aprobaría todavía» y por qué, en 3 líneas.
No cambies el código todavía: solo explica y señala.
```

## Para ir más allá
- Pídele a otra conversación (o a otra IA) que revise el mismo cambio: dos revisores encuentran más que uno.
- Lee una función al día con este prompt. En un mes vas a leer código mucho más rápido.
- No pegues contraseñas, llaves ni datos de clientes en el chat: bórralos del archivo antes de pegarlo.
