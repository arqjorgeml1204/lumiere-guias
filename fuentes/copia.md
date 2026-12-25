# Guía COPIA · Los prompts de los cuatro niveles para no perder tu base de datos

Te la mando porque comentaste **COPIA**. Pégalos en orden, con tu proyecto abierto en Claude Code. El jefe final es el nivel 4: ahí pierden todos.

## Nivel 1 · Una copia diaria, sola
```
Quiero una copia automática de mi base de datos cada día, sin que yo me acuerde.

Primero dime qué base uso, dónde vive y si mi plan ya hace copias: cada cuánto, cuántos días las guarda y cómo se recuperan.
Si no hay copias automáticas, prográmalas para las 3 de la mañana. Cada archivo lleva la fecha en el nombre y se guardan las últimas 30.
Si una copia falla o pesa menos de la mitad que la anterior, que me llegue un aviso.
Usa una cuenta de solo lectura para sacar la copia. Las contraseñas van en variables de entorno, nunca en el código.
Enséñame el plan antes de hacerlo.
```

## Nivel 2 · La copia vive en otro lado
```
Mi copia no puede vivir en el mismo servicio que mi base de datos.

Manda cada copia, cifrada, a otro proveedor: [Google Drive, Cloudflare R2, Amazon S3 o Backblaze].
Incluye también los archivos que suben mis usuarios: fotos, PDF y facturas.
La cuenta que sube copias puede agregar archivos y no puede borrarlos.
Dime dónde guardo la clave del cifrado para que no se pierda junto con lo demás.
Al terminar, enséñame la copia de hoy en el otro lugar: nombre, fecha y tamaño.
```

## Nivel 3 · Una base para jugar y otra para trabajar
```
Separa mi app en dos ambientes: pruebas y producción, cada uno con su propia base de datos y sus propias llaves.

1. Crea la base de pruebas con la misma estructura y datos inventados, sin datos de mis clientes.
2. Mi computadora y tú trabajan solo con la de pruebas.
3. Escribe en CLAUDE.md: «Nunca te conectes a producción. Todo cambio de base de datos se prueba primero en pruebas y se guarda como migración».
4. Pon un letrero visible que diga PRUEBAS cuando la app esté en ese ambiente.
5. Bloquea los comandos que borran o reinician la base si apuntan a producción.

Dime cómo compruebo yo, en un minuto, a cuál estoy conectado.
```

## Nivel 4 · El jefe final: revivir
```
Vamos a hacer un simulacro. Borra la base de PRUEBAS y recupérala con la última copia.

Antes de borrar, enséñame a qué base estás conectado y espera a que yo escriba BORRA PRUEBAS.
Anota el tiempo desde que se borra hasta que la app vuelve a funcionar.
Después compara: cuántas tablas y cuántos registros había en la copia y cuántos hay ahora, y abre los últimos cinco pedidos para ver que estén completos.
Escribe RESCATE.md con los pasos exactos, para que cualquiera de mi equipo lo haga sin ti.
```

## Tu tarjeta de puntos
| Nivel | Lo pasaste si |
|---|---|
| 1 | Hay una copia de hoy y tú no hiciste nada |
| 2 | La copia está en otra empresa, con otra contraseña |
| 3 | Claude no puede tocar la base de tus clientes |
| 4 | Reviviste en menos de 10 minutos |

Este viernes a las 6 haz el simulacro. Después, uno cada tres meses.
