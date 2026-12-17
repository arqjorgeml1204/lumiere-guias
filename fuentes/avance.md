# Guía AVANCE · el agente que mueve tu programa de obra desde WhatsApp

Lo que te mando por DM cuando comentas **AVANCE** en el reel del programa que se actualiza a las 8 de la noche. Son 3 prompts para que **Claude Code** te arme el agente de avance, desde una prueba en tu computadora hasta conectarlo con tu WhatsApp.

## Qué hace el agente
Es el mismo flujo que ves en el reel:

1. El residente manda las fotos del avance al WhatsApp del agente. Cada foto se guarda con la **fecha** y el **nombre del residente**.
2. El agente pregunta **«¿De qué partida son?»** y le da una lista que sale de tu programa de obra (solo las partidas que no van al 100 %).
3. El residente toca la partida y escribe el **%**, por ejemplo 25.
4. El agente anota el % y **la barra del Gantt avanza** en el panel de la oficina, con la hora y quién lo reportó.
5. A la oficina le llega el aviso **«Cimbra 25 % · 4 fotos»**.

**Sirve para cualquier tipo de obra**: residencial, comercial o industrial. El agente no sabe de casas ni de naves; solo lee las partidas de tu programa, así que una plaza comercial con 80 partidas funciona igual que una casa con 9.

Cada % queda como **evidencia de obra**: la partida, el % de antes y el de ahora, las fotos, la fecha y el residente. Si alguien pregunta por qué se movió el programa, ahí está la respuesta.

**Lo que ves en el reel es una demo de prueba**: el WhatsApp está simulado en la pantalla, el programa es de ejemplo y las fotos son de ejemplo hechas con IA. El agente de la demo sigue pasos fijos, sin modelo de lenguaje: entiende el número de la lista, el nombre de la partida y el %. El aviso sale en la pantalla del panel; para que llegue al celular de la oficina hace falta el prompt 3.

**Antes de empezar:** no pegues en el chat nombres de tus clientes, teléfonos reales ni direcciones de obra. Para la prueba usa un programa de ejemplo o quítale los datos del cliente al tuyo.

## Lo que necesitas
- **Claude Code** (de Anthropic) en tu computadora.
- Tu programa de obra en Excel con, al menos, estas columnas: partida, fecha de inicio, fecha de fin y % de avance.
- Para la prueba (prompts 1 y 2) no necesitas cuentas nuevas: todo corre en tu computadora.

## Prompt 1 · la prueba en tu computadora
Abre Claude Code en una carpeta vacía y pega esto:
```
Ármame una demo local de un agente de avance de obra por WhatsApp. Todo debe correr en mi computadora, sin cuentas ni servicios externos: el WhatsApp y la base de datos van simulados detrás de interfaces, para cambiarlos después por los reales.

Flujo:
1. El residente manda una o varias fotos. Guárdalas en una carpeta por fecha y por residente. Si llegan varias seguidas, espera 1,5 segundos y contesta una sola vez.
2. Pregunta «¿De qué partida son?» con una lista de botones que salga del programa de obra (solo las partidas que no van al 100 %). Acepta el botón, el número de la lista o el nombre escrito.
3. Pregunta «¿Qué porcentaje lleva hoy?» y acepta «25», «25 %» o «va al 25». Si escribe «cimbra 25» en un mensaje, sáltate la pregunta.
4. Guarda el % en la partida y registra una evidencia: partida, % anterior, % nuevo, fotos, fecha y residente.
5. Manda un aviso a la oficina con el formato «Cimbra 25 % · 4 fotos».
6. Solo contesta a los teléfonos del equipo de la obra; a los demás diles que pidan acceso.

Pantallas:
- /chat: un simulador con aspecto de WhatsApp (adjuntar fotos, botones de lista, enviar texto) que llame al mismo webhook que usaría WhatsApp.
- /panel: el programa de obra como Gantt (una barra por partida con su % lleno, línea de hoy, avance general, «actualizado a tal hora por tal residente») y la última evidencia con sus fotos. Que se actualice en vivo y que la barra se anime al cambiar.
- /: las dos pantallas juntas en vertical 9:16, con el aviso como notificación arriba.

Usa un programa de ejemplo de mi tipo de obra (residencial, comercial o industrial: te digo cuál) con unas 9 partidas reales de ese tipo y un residente de ejemplo. Escribe pruebas del flujo completo y córrelas antes de decirme que terminaste. Al final dime cómo lo abro y qué partes se cambian para usar WhatsApp y una base de datos de verdad.
```

## Prompt 2 · tu programa de obra
Cuando la prueba funcione, carga tu programa (sin datos del cliente):
```
Te paso mi programa de obra en Excel. Conviértelo al formato del programa de la demo: por cada partida, su nombre, un nombre corto de una palabra para el aviso, fecha de inicio, fecha de fin y % de avance actual. Si una fila no tiene fechas o el % no es un número, no la inventes: enlístamela para que yo la corrija. Agrega a mi residente al equipo con un teléfono de prueba. Después corre las pruebas otra vez y abre el panel para que vea mi Gantt.
```

## Prompt 3 · conectarlo de verdad
Hazlo solo cuando el residente y la oficina hayan probado la demo y les sirva:
```
Quiero pasar la demo a producción. Antes de crear cualquier cuenta o servicio, explícame qué necesito, cuánto cuesta y espera a que te diga que sí.

1. WhatsApp: conecta el webhook a un proveedor de la API oficial de WhatsApp Business con un número de prueba primero. Descarga cada imagen por su id y manda la lista de partidas como mensaje de lista.
2. Base de datos: cambia el almacenamiento por tablas de programa, partidas y evidencias, más un espacio para las fotos, con permisos para que solo la oficina vea el panel.
3. Avisos: manda el aviso «Cimbra 25 % · 4 fotos» como notificación push al celular de la oficina.

Las llaves van en un archivo .env que no se sube a Git. Deja el agente en modo prueba (solo contesta a mi teléfono) hasta que yo te diga. Al final, haz una prueba de punta a punta con mi teléfono y enséñame la evidencia en el panel.
```

## Cómo sacarle más
- Empieza con una sola obra y un solo residente durante una semana. Si funciona, agrega más.
- El agente no adivina el avance: el % lo dice el residente. Las fotos son la evidencia para que la oficina lo revise.
- Si una partida se reporta todos los días, pon su nombre corto en una sola palabra («Cimbra», «Armado») para que el aviso se lea de un vistazo.
