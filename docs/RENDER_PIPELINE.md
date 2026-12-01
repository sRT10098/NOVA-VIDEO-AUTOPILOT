# NOVA MØNO Render Pipeline

NOVA now includes a real FFmpeg assembly stage. It accepts approved video clips or still images, optionally mixes narration and music, optionally burns in SRT subtitles, and exports H.264/AAC MP4.

This is an editor/renderer, not an AI video generator. It never pretends that missing footage exists.

## Asset layout

Create episodes/reel_001/manifest.json and an assets folder containing the real approved files:
- shot_01.mp4 through shot_06.mp4
- narration.wav
- music.wav
- captions.srt (optional)

Start from episodes/reel_001/manifest.example.json and rename it after replacing sample filenames with the actual asset paths. The sample filenames are placeholders only.

## Local render

Install FFmpeg and ffprobe, then run:

    python tools/render_reel.py --manifest episodes/reel_001/manifest.json --output outputs/mono-reel.mp4

The renderer normalizes scenes to 1080x1920 at 30 fps by default, adds restrained Ken Burns motion to still images, concatenates shots, mixes narration and music, burns optional SRT subtitles, and exports MP4.

## GitHub Actions render

1. Upload real approved media and a completed manifest.json.
2. Open Actions, then Render MØNO Reel, then Run workflow.
3. Enter the manifest and output paths.
4. Download the mono-final-mp4 artifact after a successful run.

The workflow is manual. It does not spend AI credits or call a generation provider.

## Quality gates

Review every shot for MØNO identity drift, listen to the full audio mix, check subtitles and framing, and play the final MP4 end-to-end before publishing. Never commit API keys, cookies or access tokens.

## Current limitation

GitHub Actions can assemble uploaded media, but it is not a persistent interactive OminiUI host and does not provide GPU video-generation models. AI generation still requires an authorized provider or MCP server. See docs/OMINIUI_MITO_COMPATIBILITY.md.
