# NOVA VIDEO AUTOPILOT

A mobile-first, on-demand video production workspace. Current focus: MØNO short-form Reels.

## Goals
- Plan scenes, narration, sound and subtitles.
- Preserve the canonical MØNO V2 identity.
- Prepare OminiUI/MCP creative workflows and import approved outputs.
- Generate an offline motion-graphics fallback with no paid API.
- Assemble approved media into a finished MP4.

## Key files
- Canonical character bible: docs/MONO_CHARACTER_BIBLE_V2.md
- OminiUI workflow: docs/OMINIUI_MONO_WORKFLOW.md
- OminiUI + MITO compatibility: docs/OMINIUI_MITO_COMPATIBILITY.md
- Reel 001 script: docs/REEL_001_REPLAYING_CONVERSATIONS.md
- Offline MØNO generator: tools/generate_mono_reel.py
- Offline generator guide: docs/OFFLINE_MONO_GENERATOR.md
- Offline GitHub Actions workflow: .github/workflows/generate-mono-reel.yml
- FFmpeg assembly renderer: tools/render_reel.py
- FFmpeg render guide: docs/RENDER_PIPELINE.md

## Current status
- Canonical MØNO V2 identity and first short script are documented.
- Offline 30-second motion-graphics generator is available; it creates a real MP4 without paid API credits.
- The offline style is 2D motion graphics, not photorealistic AI footage.
- The FFmpeg assembly stage can combine reviewed clips, narration, music and captions.
- MITO MCP uses OAuth; upstream OminiUI integration needs a compatible OAuth client or a supported hosted client.
- Cinematic AI footage still requires an authorized video provider and available credits.

## Generate a preview
Run Actions → Generate MØNO Offline Reel. Download the `mono-reel-001-offline` artifact after the workflow succeeds.

## Assemble cinematic footage
Add reviewed scene clips and audio to the episode assets folder, prepare a manifest, then run the FFmpeg render workflow.
