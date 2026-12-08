---
name: mono-video-production
description: Create finished MØNO animations and short films when the user says "GPT, build an animation/video" or asks for a MØNO video. Uses the free MIT-licensed GiveMotion code-to-video engine to author, preview, check and render MP4.
---

# MØNO video production skill

## Trigger
Use this workflow whenever the user asks to build, make, create, animate, or deliver a MØNO video. Do not return a GIF, storyboard, sprite sheet, or static mockup as the finished deliverable unless specifically requested.

## Engine
Use GiveMotion: https://github.com/givemotion/givemotion
- MIT-licensed, open source, no account and no per-video provider credits.
- It renders authored HTML/CSS/JavaScript motion graphics to MP4/WebM and related formats.
- It is NOT a text-to-video diffusion model. Do not claim it generates photorealistic footage from a prompt. For live-action-looking scenes, use licensed/user-provided footage or image assets and animate/composite them.
- Requirements: Node.js 20+, FFmpeg, and Chrome/Chromium. Verify with `npx givemotion doctor`.
- Project setup: `npx givemotion init <project-folder>`.
- Install the agent instructions in an existing project with `npx givemotion skill`.
- Follow the installed upstream skill and project docs for the exact scene format, preview/check/render CLI syntax. Do not invent CLI flags.

## MØNO creative direction
- Default deliverable: vertical 9:16 MP4, 1080x1920, 24 or 30 fps, usually 15–35 seconds unless user specifies otherwise.
- Style: cinematic, emotionally resonant, minimal, realistic lighting, deliberate camera movement, atmospheric depth, restrained typography.
- MØNO character identity: minimalist white human-like figure with a smooth round white head, two narrow black vertical eyes, very thin limbs; no visible mouth unless story requires it. Preserve identity and proportions across shots.
- Do not force the character into every concept. Use a human, object, environment, or visual metaphor if it serves the story better.
- Prioritize a compelling first 1–2 seconds, a clear visual idea, escalating emotional beats, and a memorable final image.
- Text should be short, legible, correctly spelled, and only used when it strengthens the concept. Avoid unnecessary narration and dialogue.
- Do not add copyrighted music or lyrics. Use original/safely licensed audio or leave a clean soundtrack slot.
- Avoid generic stock-looking scenes, repetitive transitions, random particles, and slideshow-like cuts.

## Production workflow
1. Translate the brief into one strong visual premise and a shot-by-shot timeline. Do not ask for details that can be reasonably decided creatively.
2. Check the workspace and available assets. Reuse user-provided character references and assets; do not invent URLs or pretend an asset exists.
3. Create or update a dedicated GiveMotion project for the video. Keep source editable and organized under `videos/<slug>/`.
4. Build actual time-based animation: camera moves, parallax, character/object motion, lighting changes, transitions, typography and audio timing. Avoid a still image held for the whole clip.
5. Run the upstream validation/check and preview commands. Inspect rendered frames; fix layout, clipping, timing, spelling and continuity issues.
6. Render a real MP4. Confirm the output file exists and has a non-zero size before saying it is delivered.
7. Provide the MP4 and the editable project/source. Clearly state if this environment cannot run Node/FFmpeg/Chrome or cannot attach the rendered file; never pretend the video was rendered.

## Default first-episode concept
If the user says "the last person saying goodbye to Earth", build a quiet, emotional farewell:
- Open on a recognizable, beautiful Earth through a spacecraft window.
- Reveal the last human alone, small in frame; avoid action-movie spectacle.
- Show a deliberate final gesture toward Earth and a slow pull-away.
- End on the line "SOMEDAY, YOU'LL MISS THESE DAYS." only if it still fits the user's intended meaning.
- Let silence/ambient original sound carry the emotion; no explanatory paragraphs on screen.
