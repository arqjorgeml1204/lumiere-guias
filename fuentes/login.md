# Guía LOGIN · cierra las 5 puertas del login que te hizo la IA

La IA te arma un login que funciona. También le funciona a quien se quiere meter. Pega este prompt y te dice cuál de las cinco puertas dejaste abierta, en qué archivo y con qué cambio se cierra.

## El prompt que revisa las cinco
Ábrelo en Claude Code dentro de tu proyecto, o pégalo en Claude o ChatGPT con el código de tu login.
```
Eres revisor de seguridad. Revisa el login de mi app (código abajo o en este proyecto) contra estos 5 puntos.
Para cada uno responde: CUMPLE / NO CUMPLE / NO SE PUEDE SABER, la línea o archivo donde lo viste y el cambio exacto para arreglarlo.

1. Rol en el servidor: ¿cada ruta de admin revisa el rol en el backend? Busca roles o permisos que se lean del navegador (localStorage, cookies sin firmar, campos ocultos, el body de la petición) y se crean sin volver a consultarlos en el servidor.
2. Código de un solo uso (OTP o enlace mágico): ¿vence en minutos, se invalida al usarse, se bloquea tras pocos intentos fallidos y no se guarda en texto plano?
3. Sesión: ¿el token va en una cookie HttpOnly, Secure y SameSite (no en localStorage)? ¿Vence? ¿Se invalida en el servidor al cerrar sesión y al cambiar la contraseña?
4. Límite de intentos: ¿hay rate limiting en login, registro, recuperación de contraseña y envío de códigos, por IP y por cuenta?
5. Contraseñas: ¿se exigen 15 caracteres o más cuando la contraseña es el único factor (8 si hay segundo factor), sin reglas de símbolos obligatorios? ¿Se rechazan contraseñas filtradas (por ejemplo, con la API de Have I Been Pwned por k-anonimato)? ¿Se guardan con Argon2id o bcrypt, nunca en texto plano ni con MD5 o SHA sin sal?

Si ves una llave o una contraseña escrita en el código, dime el archivo y la línea sin copiarla, y cómo sacarla de ahí.
Al final, ordena lo que NO CUMPLE de más grave a menos grave y dame el primer cambio que debo hacer hoy.
No inventes: si algo no está en el código, di NO SE PUEDE SABER.
```

## Las cinco puertas
| Puerta | Así entran | Así se cierra |
|---|---|---|
| Rol | Cambian «usuario» por «admin» con F12 | El servidor revisa el rol en cada petición |
| Código | Reusan un código viejo | Vence en minutos y sirve una vez |
| Sesión | Un script lee el token de localStorage | Cookie HttpOnly, Secure y SameSite |
| Intentos | Un bot prueba contraseñas toda la noche | Límite por IP y por cuenta |
| Contraseña | «gato1» sale en la primera lista filtrada | 15 caracteres o más, guardada con Argon2id o bcrypt |

## Pídele que lo arregle
Cuando tengas la lista, pega esto en el mismo chat:
```
Arregla el primer NO CUMPLE de tu lista. Cambia solo lo necesario, explícame cada archivo que tocas en una línea y escribe una prueba que falle con el código viejo y pase con el nuevo. Cuando la prueba pase, espera a que te diga «sigue» para ir al siguiente.
```

## Compruébalo tú en dos minutos
1. Entra con una cuenta normal, copia la dirección de tu página de admin y ábrela. Si carga, la puerta 1 está abierta.
2. Equivócate de contraseña diez veces seguidas. Si te sigue dejando intentar, la 4 está abierta.
3. Abre F12, Aplicación, Almacenamiento local. Si ves tu token, la 3 está abierta.

Fuentes: [OWASP, autenticación](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [OWASP, sesiones](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) y [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html).
