# NOVA VIDEO AUTOPILOT

A mobile-first, on-demand video production workspace. The current focus is MØNO short-form Reels.

## Goals
- Plan scenes, narration, sound and subtitles.
- Keep a consistent MØNO identity across shots.
- Prepare OminiUI/MCP creative workflows and import approved outputs.
- Assemble user-approved media into a finished MP4.
- Prefer mobile-first workflows and transparent production status.

## Principles
- No paid API, subscription, trial or AI quota without explicit approval.
- Keep API keys and secrets out of the repository.
- Never label a storyboard or placeholder render as a finished cinematic video.
- Prefer mobile-first workflows and local media handling.

## Key files
- Canonical character bible: docs/MONO_CHARACTER_BIBLE_V2.md
- OminiUI workflow: docs/OMINIUI_MONO_WORKFLOW.md
- OminiUI + MITO compatibility: docs/OMINIUI_MITO_COMPATIBILITY.md
- Reel 001 script: docs/REEL_001_REPLAYING_CONVERSATIONS.md
- Render manifest example: episodes/reel_001/manifest.example.json
- FFmpeg MP4 renderer: tools/render_reel.py
- GitHub Actions render guide: docs/RENDER_PIPELINE.md

## Current status
- MØNO V2 identity and first short script are documented.
- OminiUI workflow is documented.
- MITO MCP has an OAuth compatibility blocker in upstream OminiUI; no false connection is claimed.
- FFmpeg MP4 assembly code and manual GitHub Actions workflow are added; actual approved media is still required.
- Cinematic clips and narration have not yet been generated.
- GitHub Pages serves the static frontend only; it is not a persistent OminiUI host.

## Build a final MP4
1. Generate and review scene clips using a provider you can access.
2. Put approved clips, narration, music and optional SRT into episodes/reel_001/assets/.
3. Copy manifest.example.json to manifest.json and update the real file paths.
4. Run the Python renderer or use Actions → Render MØNO Reel.
5. Review the MP4 end-to-end before publishing.

See docs/RENDER_PIPELINE.md.
