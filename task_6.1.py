import os
import requests
from dotenv import load_dotenv

load_dotenv()  
API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not API_KEY:
    raise ValueError("ELEVENLABS_API_KEY not found in .env file!")

blog_text = """
The sky is a vast canvas that changes colors from dawn to dusk.
It holds the sun, moon, stars, and endless clouds drifting above us.
The sky inspires wonder, reminding us of nature’s beauty and infinity.
"""

VOICE_ID = "EXAVITQu4vr4xnSDxMaL"  
url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

headers = {
    "Accept": "audio/mpeg",
    "Content-Type": "application/json",
    "xi-api-key": API_KEY
}

data = {
    "text": blog_text,
    "voice_settings": {
        "stability": 0.5,
        "similarity_boost": 0.75
    }
}

response = requests.post(url, headers=headers, json=data)

if response.status_code == 200:
    with open("blog_audio_2.mp3", "wb") as f:
        f.write(response.content)
    print(" Blog converted to speech and saved as blog_audio_2.mp3")
else:
    print("Error:", response.status_code, response.text)
