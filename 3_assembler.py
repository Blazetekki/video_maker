import os
import glob
from moviepy import VideoFileClip, concatenate_videoclips

CLIPS_DIR = "clips"
OUTPUT_FILE = "final_25s.mp4"
RESOLUTION = (1280, 720)  # Change to (1920, 1080) if desired

def assemble_video():
    clip_paths = sorted(glob.glob(os.path.join(CLIPS_DIR, "shot_*.mp4")))
    if not clip_paths:
        raise FileNotFoundError(f"No clips found in {CLIPS_DIR}/")

    print(f"[ASSEMBLING] {len(clip_paths)} clips...")
    clips = [VideoFileClip(p).resized(RESOLUTION) for p in clip_paths]

    final = concatenate_videoclips(clips, method="compose")
    final.write_videofile(
        OUTPUT_FILE,
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )
    print(f"[COMPLETE] Exported {OUTPUT_FILE}")

if __name__ == "__main__":
    assemble_video()