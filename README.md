# Discord Meme Bot

Este pequeño bot de Discord está escrito en Python y forma parte del proyecto final de Python en Codedex: https://www.codedex.io/projects/build-a-discord-bot-with-python

**Descripción**
- Bot simple que responde a comandos en un servidor de Discord.
- Comandos implementados:
  - `$hello` — responde con "Hello World!".
  - `$meme` — obtiene y envía la URL de un meme desde la API pública `https://meme-api.com/gimme`.

**Requisitos técnicos**
- Python 3.8 o superior.
- Paquetes Python (recomendado usar `venv`):
  - `discord.py` (o la versión compatible instalada en `requirements.txt`)
  - `requests`
  - `python-dotenv`

Puedes instalar las dependencias con:

```bash
python -m venv venv
# Windows PowerShell
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Si no hay `requirements.txt`, instala manualmente:

```bash
pip install discord.py requests python-dotenv
```

**Configuración**
- Crea un archivo `.env` en la carpeta `discordMemeBot` con la variable `botDiscordToken` (el token de tu aplicación de Discord):

```
botDiscordToken=TU_TOKEN_AQUI
```

- Asegúrate de activar la intención `Message Content Intent` en el portal de desarrolladores de Discord para tu bot, y que `intents.message_content = True` esté habilitado en el código (ya está configurado en `bot.py`).

**Ejecución**

```bash
# Desde la carpeta discordMemeBot
python bot.py
```

El bot se conectará y responderá a los comandos mencionados.

**Notas y solución de problemas**
- Si el bot no responde, comprueba que el token sea correcto y que el bot esté invitado al servidor con los permisos adecuados.
- Si `$meme` no funciona, revisa la disponibilidad de `https://meme-api.com/gimme` y la conexión a Internet.

**Créditos**
- Proyecto final para Codedex: https://www.codedex.io/projects/build-a-discord-bot-with-python

---