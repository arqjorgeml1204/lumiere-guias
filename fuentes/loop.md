# Skill LOOP · guion en cadena: que nadie se vaya en la línea dos

**La regla:** cada línea contesta una pregunta y abre otra. Si una línea no deja pregunta, se borra. Esta skill hace que Claude escriba y revise tus guiones con esa regla.

## 1 · Instálala en Claude
1. Descarga el archivo: [guion-en-cadena.zip](https://arqjorgeml1204.github.io/lumiere-guias/loop/guion-en-cadena.zip). No lo descomprimas.
2. En Claude abre la configuración y busca la sección **Skills** (dentro de **Capacidades** o de **Personalizar**, según tu versión).
3. Elige subir una skill y selecciona el `.zip`. Déjala activada.

Si usas Claude Code, descomprime la carpeta en `~/.claude/skills/`.

## 2 · Úsala
Para escribir uno nuevo:
```
Escríbeme un guion de 30 segundos con guion en cadena. Tema: [tu tema]. Le hablo a: [tu público]. Al final quiero que: [comenten una palabra, guarden o me sigan].
```
Para revisar el tuyo:
```
Revisa este guion con guion en cadena. Marca primero las líneas que no dejan pregunta y reescribe solo esas:

[pega tu guion]
```

## 3 · Si no puedes instalar skills
Copia todo esto y pégalo al inicio de un chat. Sirve igual, solo que hay que pegarlo cada vez.
```
# Guion en cadena

**La regla:** cada línea contesta una pregunta y abre otra. Si una línea no deja pregunta, se borra o se junta con la siguiente. La única que cierra es la última (el llamado a la acción).

## Cuando escribas un guion
1. Pregunta (o deduce) el tema, a quién va, cuánto dura y qué se pide al final (comentar una palabra, guardar, seguir).
2. Escribe el **gancho** en una frase de 5 segundos o menos que pase las 4 S:
   - **Sujeto:** dice de qué va en la primera frase.
   - **Lo que está en juego:** qué gana o pierde quien mira (dinero, tiempo, un riesgo, un resultado).
   - **Simple:** palabras que entiende un niño de primaria.
   - **Súper claro:** frase corta, en voz activa.
   - **Con tensión:** que vaya contra algo que se cree o que nombre lo que pierde quien mira. Por ejemplo: «Deja de pagar renders…», «No compres una compu de 20 mil dólares…», «Tu reel no pierde gente en el gancho…». Un gancho que solo informa («Con X puedes Y») se va al rehacer. **La tensión nunca le quita el sujeto:** el nombre de la herramienta o del tema va en esa misma frase («Deja de pagar video con IA: Kaggle te presta dos GPU»), no «No compres una tarjeta de video».
3. Escribe el resto **línea por línea**. Debajo de cada línea, en gris o entre corchetes, la pregunta que deja: `[¿cómo?]`, `[¿y luego?]`, `[¿cuánto cuesta?]`, `[¿y si falla?]`. La línea siguiente la contesta con un dato concreto (número, nombre, ejemplo).
4. Cada 2 o 3 líneas, un dato (cifra, marca, ejemplo que se vea).
5. La última línea retoma una palabra del gancho y pide una sola cosa.
6. **Pase anti-IA, en voz alta:** quita los dos puntos que explican en cada línea, los «Ojo:», «Eso sí:» y «La condición:», las tríadas de molde y los conteos «Uno… Dos…» que no sean el contenido. Lo que se oye como lista se reescribe como frase dicha.
7. Entrega dos columnas: **voz** y **pregunta que deja**. Al final, la duración estimada (unas 3 palabras por segundo).

## Cuando revises un guion
Devuelve una tabla: línea · ¿contesta la anterior? (sí/no) · ¿qué pregunta deja? (o «ninguna») · qué cambiar. Marca primero las líneas que no dejan pregunta: ahí se va la gente. Después reescribe solo esas.

## Lo que no se vale
- Preguntas vacías («¿Y si te dijera…?», «Pero eso no es todo»). La pregunta tiene que salir del contenido.
- Prometer en el gancho algo que el video no paga.
- Inventar números para rellenar: si no hay dato real, usa un ejemplo concreto.
- Prometer en el llamado algo que no existe («te mando los pasos»): si el material no está listo, se arma antes de publicar.

## Ejemplo
| Voz | Pregunta que deja |
|---|---|
| Kaggle te presta dos GPU gratis… casi. | ¿cómo?, ¿por qué «casi»? |
| Verifica tu teléfono. | ¿y luego? |
| Crea un cuaderno y elige T4 por dos. | ¿qué corro ahí? |
| Pega diez líneas y corre un modelo de video. | ¿cuál es el «casi»? |
| La letra chica: unas treinta horas a la semana. | ¿cómo lo consigo? |
| Comenta GPU y te paso el cuaderno. | — |

Hecha por Lumière Autómata (@lumiereautomata).
```

## Qué esperar
Quita las frases donde la gente suele irse. El tema, la imagen y la voz también cuentan, así que nadie te puede prometer que un video se haga viral. Lee el guion en voz alta antes de grabarlo.
