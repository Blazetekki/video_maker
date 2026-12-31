import os
import json
import shutil
from dotenv import load_dotenv
from gradio_client import Client

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
SPACE_ID = os.getenv("HF_VIDEO_SPACE", "Lightricks/LTX-Video")
CLIPS_DIR = "clips"

os.makedirs(CLIPS_DIR, exist_ok=True)

def inspect_space():
    """Run this once if you switch Spaces to verify exact endpoint & argument names."""
    client = Client(SPACE_ID, token=HF_TOKEN or None)
    client.view_api()

def render_shots(storyboard_file: str = "storyboard.json"):
    with open(storyboard_file, "r", encoding="utf-8") as f:
        shots = json.load(f)["shots"]

    client = Client(SPACE_ID, token=HF_TOKEN or None)

    for shot in shots:
        shot_id = shot["id"]
        out_path = os.path.join(CLIPS_DIR, f"shot_{shot_id:02d}.mp4")

        if os.path.exists(out_path):
            print(f"[SKIP] {out_path} already exists.")
            continue

        print(f"[RENDERING] Shot {shot_id}: {shot['prompt'][:80]}...")
        try:
            # Adjust api_name and arguments based on inspect_space() if using a different Space
            result = client.predict(
                prompt=shot["prompt"],
                api_name="/predict"
            )
            # gradio_client typically returns a local temp file path (or dict containing 'video')
            temp_path = result["video"] if isinstance(result, dict) else result
            shutil.copy(temp_path, out_path)
            print(f"[DONE] Saved {out_path}")
        except Exception as e:
            print(f"[ERROR] Shot {shot_id} failed: {e}")

if __name__ == "__main__":
    # Uncomment the line below the first time to confirm the Space's exact API signature:
    # inspect_space()
    render_shots()