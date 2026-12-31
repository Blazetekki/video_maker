import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

CONCEPT = (
    "A dark 1990s Japanese hand-drawn supernatural anime film. A remote traditional wooden "
    "cabin deep inside a snow-covered pine forest at midnight with a single crimson paper lantern. "
    "Slow eerie intro gliding through snowy trees, wooden door opens by itself, a terrifying humanoid "
    "cursed yokai emerges surrounded by black smoke and faint red energy. A lone samurai in dark indigo "
    "kimono, weathered hakama, and straw travelling cloak slowly draws his katana reflecting the red light. "
    "End with the samurai facing the approaching spirit, focusing on the haunting reveal of its glowing red eyes."
)

STYLE_LOCK = (
    "Traditional 1990s Japanese cel animation, hand-drawn 2D anime, detailed hand-painted backgrounds, "
    "expressive ink outlines, deep shadows, cold blue moonlight, subtle film grain, 16:9 cinematic composition."
)

def generate_storyboard(concept: str, style: str, output_file: str = "storyboard.json"):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    system_prompt = (
        "You are an anime film director. Break the user's concept into exactly 5 sequential "
        "video shots (~5 seconds each = 25 seconds total). Return ONLY valid JSON with a top-level "
        "key 'shots' containing a list of objects with keys: 'id' (int), 'duration' (int), and 'prompt' (string). "
        "Repeat key character descriptions in every shot prompt so they stay visually consistent."
    )
    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Concept: {concept}\nStyle: {style}"}
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.4
    }

    resp = requests.post(url, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    data = json.loads(resp.json()["choices"][0]["message"]["content"])

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"[OK] Saved {len(data['shots'])} shots to {output_file}")

if __name__ == "__main__":
    generate_storyboard(CONCEPT, STYLE_LOCK)