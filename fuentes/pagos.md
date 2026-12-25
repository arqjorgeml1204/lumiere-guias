# Guía PAGOS · El prompt que tapa las 5 fugas de tu app que cobra

Te la mando porque comentaste **PAGOS**. Si tu app ya cobra con tarjeta, estas son las 5 fugas que más se repiten, y el prompt para que Claude las revise una por una en tu proyecto.

## Las 5 fugas
- **El precio viaja en el navegador.** Alguien cambia 1,900 por 1 peso y se lleva tu plan anual. Que el precio salga siempre de tu servidor.
- **Cobras doble.** Stripe te manda el mismo aviso dos veces y tu app cree que es otro cliente. Anota el número de cada aviso; si ya lo viste, a la basura.
- **Avisos falsos.** Cualquiera le escribe a tu app «ya pagó» y entra gratis. Revisa la firma de Stripe.
- **Tarjeta vencida.** Venció en marzo y en junio el cliente sigue usando todo.
- **Ventas sin recibo.** La quinta te la encuentra tu contador: cuarenta ventas sin recibo.

## EL PROMPT (cópialo tal cual en Claude, con tu proyecto abierto)
```
Revisa mi sistema de pagos con Stripe y dime, una por una, si tengo estas 5 fugas. No cambies código todavía: primero el reporte, con el archivo y la línea de cada hallazgo.

1. PRECIO EN EL NAVEGADOR: ¿el monto que se cobra viene del cliente (frontend) o lo define mi servidor? Debe salir siempre del servidor, desde mi catálogo de precios.
2. COBRO DOBLE: ¿guardo el ID de cada evento de webhook de Stripe y descarto los que ya procesé? Stripe puede mandar el mismo aviso dos veces.
3. AVISOS FALSOS: ¿verifico la firma del webhook con el secreto de Stripe antes de dar acceso? Sin firma válida, nadie entra.
4. TARJETA VENCIDA: cuando un pago falla o la suscripción se cancela, ¿mi app corta el acceso o el cliente sigue usando todo?
5. RECIBOS: ¿cada venta genera su recibo/factura y queda registrada para contabilidad?

Para cada fuga dime: ¿la tengo sí o no?, dónde está, y el arreglo mínimo. Al final, ordénalas de más a menos urgente.
```

## Qué hacer con el reporte
- Pídele que arregle una fuga a la vez, empezando por la más urgente.
- Prueba cada arreglo con un pago de prueba de Stripe antes de subirlo.
- La firma (fuga 3) y el precio (fuga 1) son las que te pueden costar dinero hoy: esas primero.
