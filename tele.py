import asyncio
import telegram
import json
from pathlib import Path


config_path = Path(__file__).resolve().parent / "appsettings.json"
with config_path.open("r", encoding="utf-8") as config_file:
    config = json.load(config_file)
# Channel ID Sample: -1001829542722
TOKEN = config["Telegram"]["TelegramAccessTocken"]
chat_id = config["Telegram"]["TelegramChatId"]

bot = telegram.Bot(token=TOKEN)

class TeleP:
    def __init__(self, msg):
        self.message = msg
        asyncio.run(self.main())

    async def send_message(self,text, chat_id):
        async with bot:
            await bot.send_message(text=text, chat_id=chat_id)



    async def main(self):
        # Sending a message
        await self.send_message(self.message, chat_id=chat_id)

    
        