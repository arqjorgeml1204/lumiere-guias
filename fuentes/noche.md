# Guía NOCHE · contrata a tu primer agente de la madrugada

Tres agentes: uno arma tu reporte, otro revisa tus gastos y otro contesta tu WhatsApp. Empieza por el primero: lo dejas contratado hoy, en cinco minutos.

## 1 · El del reporte (empieza por este)
Trabaja en la nube, con tu computadora apagada.

**Contrátalo en Claude**
1. Entra a [claude.ai/scheduled-task](https://claude.ai/scheduled-task) con tu plan de paga.
2. Toca **New task** y escoge **Set up manually**.
3. Conecta Gmail, Google Drive y tu calendario.
4. Nombre: **Reporte de las 8**. Frecuencia: diaria, en la madrugada.
5. Pega esto en las instrucciones:
```
Eres el encargado nocturno de mi constructora. Cada madrugada arma mi reporte de obra con lo que pasó en las últimas 24 horas:
1. Correos de clientes, proveedores y residentes: quién escribió, qué pide y qué fecha dio.
2. Archivos nuevos o cambiados en la carpeta de Drive [NOMBRE DE TU CARPETA DE OBRA].
3. Lo que tengo hoy en el calendario, con dirección y hora.

Entrégame una sola página:
- Arriba, las 3 cosas que tengo que resolver hoy, en orden de urgencia.
- Luego una línea por obra: qué avanzó, qué está detenido y quién lo destraba.
- Al final, los correos que esperan respuesta, con la respuesta ya redactada.

Cada dato lleva de qué correo o archivo salió. Si algo no aparece, escribe «sin dato».
Mándamelo a [TU CORREO] con el asunto «Obra · [fecha]».
```
6. En el modo de aprobación, permite Gmail para todas las corridas. Guarda y dale **Run** una vez para ver tu primer reporte.

## 2 · La de los gastos
Lee las fotos de tus tickets en una carpeta de tu computadora. Déjala prendida.
1. Crea la carpeta **Tickets** y guarda ahí las fotos de la semana.
2. En **New task › Set up manually**, escoge esa carpeta y ponla cada viernes.
3. Pega esto:
```
Eres la contadora nocturna de mi constructora. Abre cada foto de la carpeta Tickets y arma una tabla en Excel con: fecha, proveedor, concepto, obra, subtotal, IVA, total y nombre del archivo.
Después revisa ticket por ticket y márcame:
- Tickets repetidos: mismo proveedor, misma fecha y mismo total.
- Sumas que no cuadran.
- Compras sin obra asignada.
- Los 5 gastos más grandes de la semana.
Si un número no se lee, escribe «no se lee» y dime qué foto es. No muevas ni borres ninguna foto.
Guarda el Excel como «Gastos [fecha]» en la misma carpeta y escríbeme arriba cuánto se gastó por obra.
```

## 3 · El de WhatsApp
Contesta precios, califica al cliente y agenda la visita a las tres de la mañana.
Sus cuatro prompts están en la [guía OBRA](../obra/). Empieza por «Contesta y califica».

## Cámbiales el trabajo
```
Mi negocio es [giro]. Cada mañana pierdo tiempo en [tarea]. Diséñame un agente que la haga de madrugada: qué revisa, qué me entrega y a qué hora. Hazme 3 preguntas y luego dame las instrucciones listas para pegar en una tarea programada de Claude.
```

Fuente: [tareas programadas en Claude](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork), consultada el 22 de diciembre de 2026.
