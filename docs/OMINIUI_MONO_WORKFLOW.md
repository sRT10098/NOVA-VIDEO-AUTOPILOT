# OminiUI × NOVA — MØNO Production Workflow

**Purpose:** Use OminiUI as the conversational creative director and MCP tool router, while NOVA remains the episode brief, asset manifest and final-assembly workspace.

## What is and is not automated

OminiUI supports an OpenAI-compatible chat model and MCP servers for image/video tools. Its workflow agent can plan multi-step creative tasks. The upstream project README does not establish a built-in final MP4 editor/exporter, automatic voice provider, or a connection to this NOVA repository.

Therefore the safe first integration is a provider-neutral handoff:

1. NOVA stores the episode brief, canonical MØNO character bible, scene prompts and asset manifest.
2. Copy the director prompt below into OminiUI's Workflow mode.
3. Attach the canonical MØNO reference image to the OminiUI conversation.
4. OminiUI plans and invokes only the MCP tools actually connected and shown in its Settings page.
5. Review each generated image/clip; manually download/import approved assets into NOVA.
6. NOVA's final assembly stage remains separate until a real renderer is implemented and tested.

Do not claim a clip, voice, soundtrack or MP4 exists until the actual output file has been generated and reviewed.

## OminiUI setup checklist

- [ ] Run OminiUI in an environment that can reach its configured MCP servers.
- [ ] Configure an OpenAI-compatible LLM endpoint and model that supports tool calling.
- [ ] Add only MCP endpoints you own or are authorized to use.
- [ ] Verify each server shows Connected and inspect its actual tool list.
- [ ] Prefer image generation with reference-image input and video generation with image/reference input.
- [ ] Attach the supplied MØNO image to the conversation before planning.
- [ ] Do not paste API keys into prompts, source files, screenshots or Git commits.
- [ ] Do not invoke paid or credit-consuming tools without explicit owner approval.

## Master director prompt

You are the MØNO short-form film director and production coordinator. Create one original, high-retention vertical short for Instagram Reels.

PROJECT IDENTITY
- Main character: MØNO, using the attached reference image as the immutable identity anchor.
- Follow docs/MONO_CHARACTER_BIBLE_V2.md exactly.
- Never add antennae, clothes, a scarf, a chest emblem, mouth, nose, hair or extra facial features.
- MØNO remains a minimal pale stylized 3D figure; environments can be cinematic and photorealistic.
- Default format: 9:16, 1080×1920, target duration 28–32 seconds.
- Default language: English narration, unless the owner requests Persian.
- Tone: intriguing, intelligent, emotionally resonant, visually cinematic; no cheap clickbait and no misleading factual claims.

STORY DESIGN
- Select one strong, easily understood idea from psychology, human behavior, relationships, science, history or a surprising everyday mystery.
- For relationship topics, focus on communication, trust, boundaries, attachment, uncertainty or social behavior. Keep it non-explicit and respectful.
- Start with a concrete curiosity gap in the first 1–2 seconds. Do not begin with greetings, channel introductions or slow establishing shots.
- Build one clear question, escalate with new information every 3–5 seconds, then deliver a satisfying reveal or useful insight.
- Avoid generic motivational quotes, fabricated statistics, fake experiments, unsupported neuroscience claims and guaranteed claims about what "everyone" does.
- The ending should reward attention. Do not use an empty "wait for part 2" in place of a payoff.

RETENTION STRUCTURE
- 0–2s: visual shock or striking question; narration begins immediately.
- 2–7s: establish the situation and make the viewer need the answer.
- 7–15s: add a surprising but credible detail.
- 15–24s: reveal the mechanism, reversal or emotional truth.
- 24–30s: memorable payoff and a natural final beat.
- Every shot must add new information; remove any line that merely repeats the previous line.

SHOT PLAN
Create 6–8 shots, generally 3–5 seconds each. For every shot provide:
- timecode and duration
- narration/dialogue with exact words
- visual action and emotional purpose
- camera framing and movement
- image prompt
- video-motion prompt
- sound effects and music cue
- transition into the next shot
- MØNO reference usage and continuity notes

GENERATION ORDER
1. Return the complete story and shot plan first.
2. Create one approved MØNO character/reference still using the attached reference.
3. Generate scene keyframes with the reference attached wherever supported.
4. Generate short motion clips from approved keyframes if a connected video tool exists.
5. Generate narration/audio only if a connected audio tool exists and its availability/cost is clear.
6. If a capability is missing, state exactly what is missing and provide a ready-to-use prompt/manual handoff. Never pretend a tool ran.
7. Do not create a final video from still images unless the owner explicitly accepts a still-based motion edit.

OUTPUT CONTRACT
Return:
A. Title and one-sentence premise.
B. Hook (exact first spoken line).
C. Full narration, timed to 28–32 seconds.
D. Shot table with all fields above.
E. One image prompt and one motion prompt per shot.
F. One music direction and a short list of sound cues.
G. Fact-check notes for any factual claims.
H. Asset checklist and a truthful status: planned / generated / reviewed / approved.

Keep prompts self-contained and in English for image/video models. Keep spoken narration natural and concise. Prioritize a strong first two seconds and a satisfying ending over visual complexity.

## Asset naming convention

- `mono_epXXX_shot01_keyframe.png`
- `mono_epXXX_shot01_clip.mp4`
- `mono_epXXX_narration.wav`
- `mono_epXXX_music.wav`
- `mono_epXXX_sfx_01.wav`
- `mono_epXXX_final_9x16.mp4`

## Import manifest fields

For every imported asset, record:
- episode_id
- scene_id
- asset_type
- filename
- provider
- model (if known)
- prompt
- generated_at (if known)
- reference_image_used (true/false)
- review_status
- notes

## First test

Create a 30-second MØNO Reel titled "Why do we replay conversations in our heads?" The hook must begin within the first two seconds. Explain the behavior carefully without diagnosing viewers or inventing a scientific statistic. End with a useful, surprising insight. Generate the storyboard first; do not spend credits until the owner approves the plan and the available tool/cost is visible.
