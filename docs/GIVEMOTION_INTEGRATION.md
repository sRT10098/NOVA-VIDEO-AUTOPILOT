# GiveMotion integration for NOVA / MØNO

## Decision
NOVA adopts [GiveMotion](https://github.com/givemotion/givemotion) as its default free code-to-video renderer.

Why:
- MIT license, public source, no account, no seat fee, no per-render provider credits.
- Designed for AI coding agents: author HTML/CSS/JS, preview/check frames, then render MP4.
- The upstream project documents Node.js 20+, FFmpeg and Chrome/Chromium as requirements.

Important distinction: GiveMotion is a deterministic motion-graphics/video renderer, not a generative text-to-video model. It can create sophisticated scenes from code, images, vector art, typography and user-provided footage, but it does not invent photorealistic live-action footage from a prompt.

## One-time setup in a render environment
1. Install Node.js 20 or newer.
2. Install FFmpeg.
3. Install or let GiveMotion install Chrome/Chromium.
4. In a dedicated workspace, run:
   ```bash
   npx givemotion init videos/<project-slug>
   cd videos/<project-slug>
   npx givemotion skill
   npx givemotion doctor
   ```
5. Use the exact preview, check and render commands documented by the installed upstream skill. Do not guess command-line flags.

## Future ChatGPT workflow
The repository includes `.agents/skills/mono-video-production/SKILL.md`. When this repository is available in a future coding session, load that skill whenever the user asks for an animation or video. It defines MØNO's visual identity, creative standards, production steps and delivery checks.

## Runtime limitation
GitHub stores source code; it does not itself render a video just because a file was committed. A machine or CI runner with Node.js, FFmpeg and Chrome must execute the render. GitHub Actions may be configured as a later render runner, subject to the repository's available Actions minutes and artifact retention. No paid video API is required for GiveMotion rendering.

## License and attribution
GiveMotion is MIT-licensed. Keep the upstream license and notices with any vendored or redistributed upstream code. This integration currently references the upstream npm package and does not copy its source into NOVA.
