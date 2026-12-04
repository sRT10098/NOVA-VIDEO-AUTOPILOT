# Offline MØNO Reel Generator

This generator creates a 30-second vertical motion-graphics short with the canonical minimalist MØNO silhouette, six scenes, captions, and an original synthesized ambient soundtrack.

It uses Pillow, NumPy and FFmpeg only. No external API, account, model credits, secrets or uploaded media are required. The style is intentionally 2D motion graphics; it is not photorealistic AI footage and does not replace the canonical image reference in the character bible.

## Run locally

    python -m pip install Pillow numpy
    python tools/generate_mono_reel.py --output outputs/mono_reel_001_offline.mp4

Install FFmpeg and the Lato fonts first.

## Run on GitHub

Open Actions → Generate MØNO Offline Reel → Run workflow. The MP4 is uploaded as the `mono-reel-001-offline` artifact for seven days.

## Scene outline

1. The moment is over — phone-screen framing.
2. Replaying a conversation — corridor and empty speech shapes.
3. Searching for an answer — orbiting fragments.
4. Replaying details — repeated corridor frames.
5. The twist — a warm doorway.
6. Release — MØNO moves toward the dawn.

The output is 720×1280 H.264/AAC at 12 fps and 30 seconds. This is a lightweight offline fallback; use reviewed AI-generated scene clips with the FFmpeg renderer for a more realistic final production.
