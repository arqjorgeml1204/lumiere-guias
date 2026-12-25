# Guía LLAVE · El prompt que encuentra las llaves que subiste a GitHub

Te la mando porque comentaste **LLAVE**. Hay bots leyendo GitHub las 24 horas en busca de una llave como la tuya. El orden es este: cancelas, buscas y guardas bien.

## 1 · ¿Ya sabes cuál se te fue? Cancélala ahora
Entra al panel del servicio (OpenAI, Anthropic, Stripe, Google, AWS…), bórrala y crea otra. Borrar el archivo no sirve: Git guarda cada versión desde la primera. Revisa también el consumo de los últimos días.

## 2 · Busca las demás
Abre tu proyecto en Claude Code y pega esto:
```
Busca llaves y contraseñas regadas en este proyecto. Revisa tres lugares:

1. Los archivos actuales: código, configuración, scripts, notebooks, README y capturas de ejemplo.
2. Todo el historial de Git, en todas las ramas, incluidos los archivos que ya se borraron.
3. El código que llega al navegador o al celular del usuario: ahí toda llave es pública.

Busca llaves de API, tokens, contraseñas de base de datos, llaves privadas, cadenas de conexión y archivos .env.

Reglas:
- NUNCA escribas la llave completa en tu respuesta. Muéstrame solo los primeros 4 caracteres.
- No cambies ni borres nada todavía.

Entrégame una tabla: servicio, archivo y línea (o commit y fecha), ¿sigue en el código o solo en el historial?, ¿el repositorio es público?, y la dirección del panel donde se cancela.
Ordénala de la más peligrosa a la menos peligrosa. Al final dime cuál cancelo primero.
```

## 3 · Guarda la nueva donde va
Cuando ya cancelaste las viejas, pega esto en el mismo chat:
```
Ya cancelé las llaves de tu lista y tengo las nuevas. Ahora deja el proyecto cerrado:

1. Saca del código cada llave y léela de una variable de entorno.
2. Crea un archivo .env.example con los nombres de las variables y sin valores.
3. Agrega .env y sus variantes a .gitignore. Si .env ya estaba en Git, sácalo del seguimiento sin borrarlo de mi computadora.
4. Las llaves secretas se usan solo en el servidor. Si alguna estaba en el navegador, mueve esa llamada al servidor.
5. Agrega una revisión antes de cada commit que lo detenga si encuentra una llave.

Yo escribo los valores en mi .env. No me los pidas en el chat.
Al terminar, enséñame git status y confirma que .env no aparece.
```

## 4 · Ponle guardia a tu GitHub
En tu repositorio entra a **Settings → Advanced Security** y prende **Secret Protection** y **Push protection**. En los repositorios públicos es gratis: si se te va una llave, GitHub detiene la subida.

## La regla que se queda
Llave nueva, primero al `.env`. Y el `.env`, al `.gitignore` antes de tu próximo commit.

Fuentes: [GitHub, quitar datos sensibles](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) y [GitHub, push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection).
