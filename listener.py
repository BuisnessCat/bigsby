import vosk
import pyaudio
import json
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
CHANNEL_ID = int(os.getenv('CHANNEL_ID'))

model = vosk.Model("vosk-model-ru/vosk-model-ru-0.42")
recognizer = vosk.KaldiRecognizer(model, 16000)

mic = pyaudio.PyAudio()
stream = mic.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8192)
stream.start_stream()

async def listen_and_send(bot, ctx):
    print("Слушаю микрофон...")
    channel = bot.get_channel(CHANNEL_ID)
    
    while True:
        data = stream.read(4096, exception_on_overflow=False)
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
            if text:
                print(f"Recognized: {text}")
                await channel.send(f"{text}")
                
                if "пока" in text:
                    await channel.send(f"{ctx.author.name} сказал поки!")
                    await ctx.author.move_to(None)
                    
                
        
        await asyncio.sleep(0)