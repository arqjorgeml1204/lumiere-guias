# Guía SITIOS · 3 sitios con tokens de IA gratis y su letra chica

Límites leídos en cada página el **18 de diciembre de 2026**. Son empresas chicas y pueden cambiarlos sin aviso: revisa el enlace antes de armar algo encima.

## Los tres, de un vistazo
| Sitio | Gratis al día | Por API | Letra chica |
|---|---|---|---|
| One AI API Key | 3 millones de tokens y 100 solicitudes | No: 5 USD al mes | El cupo gratis es para su chat del navegador |
| Inferway | 2 millones de tokens | Sí, sin tarjeta | Es en un modelo. Con saldo recargado, los topes gratis no aplican |
| Malibu | 1 millón de tokens | Sí | Solo cuentas que califican, y no dice qué modelos entran |

## 1 · One AI API Key
[oneaiapikey.com/models/free](https://oneaiapikey.com/models/free)
- Todos los modelos gratis comparten el mismo cupo: 100 solicitudes y 3 000 000 de tokens al día. Se reinicia a las 00:00 UTC (6 de la tarde, hora del centro de México).
- Algunos modelos gastan más de una solicitud por mensaje.
- Para usarlo por API piden «Verified Go», de 5 USD al mes. La activación es manual (de 1 a 8 horas) y no hay reembolsos.

## 2 · Inferway
[inferway.ai](https://inferway.ai/) · [documentación](https://inferway.ai/docs)
- Hasta 2 000 000 de tokens al día en **Qwen4 35B-A3B Uncensored**. Otro modelo, Qwen3.8 27B Uncensored, tiene 600 000.
- El registro está abierto y no pide tarjeta. La API es compatible con la de OpenAI.
- Mientras tengas saldo recargado, los topes gratis no aplican. Si solo vas a probar, no recargues.
- Se reinicia a las 00:00 UTC.

## 3 · Malibu
[malibu.tech](https://malibu.tech/) · [documentación](https://malibu.tech/docs)
- 1 000 000 de tokens al día en cuentas que califican: menciona cuentas con GitHub, llaves por correo y billeteras activas.
- La página no dice qué modelos entran en lo gratis. Pruébalo con un mensaje corto antes de contar con él.

## Qué sí y qué no
- **Sí:** practicar, comparar modelos, hacer pruebas con textos inventados.
- **No:** nombres o teléfonos de clientes, contratos, facturas, contraseñas ni llaves.
- «Uncensored» (sin filtros) quiere decir que el modelo fue modificado para rechazar menos cosas. También se equivoca más: revisa todo lo que conteste.
- Usa una contraseña distinta a las tuyas para cada registro.

## Para probar la API de Inferway con Claude
```
Quiero probar la API de Inferway, que es compatible con la de OpenAI. Lee su documentación en https://inferway.ai/docs y escríbeme un script de Python corto que mande un mensaje al modelo gratis y me muestre la respuesta y los tokens usados. La llave va en una variable de entorno INFERWAY_API_KEY: no me la pidas en el chat ni la escribas en el código. Dime cómo crear esa variable en mi computadora.
```
Fuentes: las cinco páginas enlazadas arriba, consultadas el 18 de diciembre de 2026. No tenemos relación comercial con ninguna.
