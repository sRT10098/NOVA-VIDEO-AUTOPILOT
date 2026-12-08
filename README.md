# NOVA VIDEO AUTOPILOT

A mobile-first, on-demand video production workspace. The current focus is MØNO — Episode 001: THE ARRIVAL.

## Project goals

- Plan scenes, narration, sound and subtitles.
- Keep a consistent character identity across shots.
- Assemble user-approved media into a finished video.
- Prefer local/free tools and transparent production status.

## Principles

- No paid API, subscription, trial, or AI quota is used without explicit approval.
- Keep API keys and secrets out of the repository.
- Never label a storyboard, placeholder, or text-card render as a finished cinematic video.
- Prefer mobile-first workflows and local media handling.

## Current project files

- [Episode 001 script](docs/EPISODE_001_THE_ARRIVAL.md)
- [Episode 001 production pack](docs/EPISODE_001_PRODUCTION_PACK.md)
- [Free Android workflow](docs/FREE_ANDROID_WORKFLOW.md)
- [Provider integration roadmap](docs/PROVIDER_INTEGRATION_ROADMAP.md)

## Current status

- Story and shot plan: drafted.
- Character identity specification: documented.
- NOVA browser prototype: available under `frontend/`; its current canvas renderer is a basic WebM prototype, not the finished episode.
- Cinematic scene clips and final voice tracks: not yet produced.
- MP4 export: not yet implemented.
- Piper narration API: backend code exists but requires deployment and voice models; GitHub Pages alone cannot run it.

## Free production policy

The first suggested Android editor is LibreCuts via its official F-Droid listing. It is beta software; test a short clip before using it for a final export. No paid provider should be invoked without explicit approval.

## Free animation engine

- Default code-to-video renderer: [GiveMotion](https://github.com/givemotion/givemotion) (MIT; no account or per-render credits).
- NOVA's persistent production instructions: [MØNO video skill](.agents/skills/mono-video-production/SKILL.md).
- Setup, requirements and limitations: [GiveMotion integration guide](docs/GIVEMOTION_INTEGRATION.md).
- GiveMotion renders authored motion graphics to MP4; it is not a prompt-to-photorealistic-footage model. Rendering requires Node.js 20+, FFmpeg and Chrome/Chromium on an actual runner.
