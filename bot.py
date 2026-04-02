import discord
import os
from dotenv import load_dotenv
import requests
import json


def get_meme():
    try: 
      response = requests.get("https://meme-api.com/gimme")
      json_data = json.loads(response.text)
      return json_data["url"]
    except Exception as e:      
      print("Error fetching meme:", e)
      return "Sorry, I couldn't fetch a meme at the moment."


class MyClient(discord.Client):
    async def on_ready(self):
        print("Logged on as {0}!".format(self.user))

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith("$hello"):
            await message.channel.send("Hello World!")
        if message.content.startswith("$meme"):
            await message.channel.send(get_meme())


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
load_dotenv()
client.run(os.getenv("botDiscordToken"))
