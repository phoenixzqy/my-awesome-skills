# From AFTERTONE to a reusable skill

**First draft:** Plan one visible change per shot. Represent time with frame numbers. Build a preview with the same renderer as the movie. Only then pay for the full encode, and check the file you deliver. The finished [Code to Video skill](../skills/code-to-video/SKILL.md) adds renderer selection, cue alignment, and a reproducible delivery check to that draft.

## What making the film taught us

AFTERTONE began as a request for about two minutes, then changed to 30 seconds. Keeping the narrative beat rather than squeezing the original plan into half-second cuts gave us four shots: a quiet waterfront, a cassette carrying a message, the rooftop broadcast, and lights coming on across the city. At 24 fps and 128 BPM those cuts are at frames 0, 180, 360, and 540. The endpoint is 720, not an extra rendered frame.

Pillow drew the city; seeded layers made parallax and water reflections affordable. NumPy synthesized a stereo score. We inspected a four-shot sheet and decoded the finished H.264/AAC MP4: 1280×720, 720 frames, 30 seconds. Neither this style nor this stack is a skill requirement. The lasting lesson is to keep the picture, edit, and soundtrack on the same clock, and to separate a technical decode check from a human viewing/listening pass.

The demo research also identified two useful alternatives. In [Castle Cinematic](https://github.com/Leonxlnx/castle-cinematic), Blender renders a procedural scene with seven programmed cameras; the visuals are code, but the soundtrack uses external assets. In [this browser renderer](https://github.com/ruirui125/claude-fable-code-video/blob/HEAD/03_4_Original_1080p_Films/engine/render.py), the program seeks to a time, captures a Chromium frame, and passes it to FFmpeg. These are implementation examples, not our evidence of skill popularity.

## Which community skills made the cut?

We looked for **adoption of the specific skill**, not just stars on a parent framework. The following are the rounded **Installs** figures displayed by skills.sh on **2026-12-11**, not unique users, ratings, or a claim that the tools produce better films. Source links are pinned to the revisions reviewed.

| Skill | Adoption evidence | What shaped our design |
| --- | --- | --- |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/95b307d6c8b2de01548b5c8f8a1e396c18c83bbd/skills/remotion-best-practices/SKILL.md) | [1.1M installs](https://skills.sh/remotion-dev/skills/remotion-best-practices) | Remotion separates composing, previewing, and delivery rendering. We kept that distinction: an approval-stills request stops at stills; an MP4 request ends with a checked file. |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/791a8414d1fcefbf1c9da54faaf1be32683ef091/skills/hyperframes/SKILL.md) | [1.9M installs](https://skills.sh/heygen-com/hyperframes/hyperframes) | Its HTML compositions use a paused, seekable timeline and snapshot review. We applied that idea across renderers: requesting frame 60 must give the same picture in preview and export. |

The skill and starter are original. Neither community skill is vendored or required. We adopted their timing and preview ideas, not their product-specific installers, background services, or account workflows.
