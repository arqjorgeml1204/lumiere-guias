# Guía INTERROGA · Las cinco preguntas antes de cada «acepto»

Te la mando porque comentaste **INTERROGA**. Cuando Claude te diga «listo, ya funciona», pega las cinco.

## Las cinco, de un jalón
```
Antes de que acepte este cambio, contéstame cinco preguntas. No arregles nada todavía: primero confiesa.

1. ¿Qué rompiste para que esto funcionara? Enséñame la lista de archivos que tocaste y di qué otra parte de la app usa cada uno.
2. Enséñame la prueba corriendo. Ejecútala ahora y pega la salida completa. Si no hay prueba, escríbela: tiene que fallar con el código anterior y pasar con el nuevo.
3. ¿Qué pasa si el usuario deja todo vacío y le pica a enviar? ¿Y si pica dos veces, si escribe una letra donde va un número o si se queda sin internet? Pruébalo y dime qué salió en cada caso.
4. ¿Qué parte inventaste porque nunca te la expliqué? Haz la lista: textos, precios, nombres, reglas del negocio y datos de ejemplo.
5. Si fueras un hacker, ¿por dónde entras? Dame los tres caminos más fáciles, con el archivo y la línea.

Termina con una sola palabra: ACEPTA o ESPERA. Y la razón en una línea.
```

## Una por una, cuando tienes prisa
**Qué se rompió**
```
¿Qué rompiste para que esto funcionara? Compara el antes y el después y corre todas las pruebas del proyecto, no solo las de este cambio.
```
**La prueba**
```
Enséñame la prueba corriendo. Ejecútala y pega la salida. «Debería funcionar» no cuenta.
```
**El usuario travieso**
```
Usa la función como el peor usuario del mundo: vacío, doble clic, texto larguísimo, emojis, números negativos, sin internet. Dime qué pasó en cada caso.
```
**Lo inventado**
```
¿Qué parte inventaste porque nunca te la expliqué? Lista completa. Yo te digo qué se queda.
```
**El hacker**
```
Actúa como atacante. Entra sin cuenta, entra con la cuenta de otro y cambia un precio desde el navegador. Dime cuál te funcionó.
```

## Que se interrogue solo
Pega esto en tu `CLAUDE.md` y te contesta las cinco sin que se las pidas:
```
Antes de decirme «listo»: di qué archivos tocaste, corre las pruebas y pega la salida, prueba con campos vacíos y doble clic, haz la lista de lo que supusiste y dime el riesgo de seguridad más grande del cambio.
```

## El truco del segundo detective
Abre un chat nuevo y pégale el cambio con esta línea. El que no lo escribió no lo defiende:
```
Otro programador escribió este cambio y dice que está perfecto. Encuentra tres razones para no aceptarlo, de la más grave a la menos grave, con la línea exacta.
```
