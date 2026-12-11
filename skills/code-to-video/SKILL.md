---
name: code-to-video
description: Make or revise a video by writing editable animation code, previewing shots, and rendering a verified movie file. Use for procedural shorts, animated explainers, motion graphics, and code-driven 3D shots; not for prompting a text-to-video model or merely transcoding existing footage.
---

# Code to video

Build the video described in the current brief. Identify what the viewer should see, learn, or feel by the end, then choose the visuals and motion that deliver it. A single changing diagram, a seamless loop, and a multi-shot story need different timelines.

## Set the delivery target

Extract duration, aspect ratio, frame rate, sound requirements, and deliverable from the brief. If an artistic choice is open, make one. If “pure code” matters, distinguish procedural visuals from imported fonts, reference images, music, or footage. A request for a movie calls for the file and editable source; a request for a storyboard or approval stills stops there.

Use the existing project stack unless it prevents the shot. For a new project, choose the least complicated renderer that can do the work:

| The shot depends on… | Good starting point | Preview mechanism |
| --- | --- | --- |
| Diagrams, custom pixels, or procedural 2D motion | Python + Pillow; NumPy for pixel fields or synthesis | Call the same frame function used in export. |
| Text layout, charts, or editable graphic layers | React/Remotion in a React project; seekable HTML/Canvas or HyperFrames in a web project | Seek to an exact frame/time; wait for fonts, images, and layout before capture. |
| A camera moving *through* geometry, shadows, or reflections | Script Blender with `bpy` | Lock the camera and lighting with low-resolution stills; time a few representative frames before choosing final quality. |

## Author on one clock

- Put cuts and cues on one timeline. For constant frame rate, render exactly `N` frames numbered `0 … N−1`; frame `i` represents `i / fps` seconds. Convert each **absolute** beat or timestamp to a frame rather than adding rounded intervals. Round once and share the cut list with audio.
- Plan around the content: stage an explanation in the order the viewer needs the information; align a narrated sequence to the spoken cues; for a loop, design the last-to-first transition rather than adding an end card. Keep labels readable at the intended size and speed.
- Make the image at a given frame reproducible. Seed generated scenery independently of drawing order; keep wall clocks and unseeded randomness out of animation. Bake stateful simulations or replay them from a known state before extracting stills. Cache static layers, not a feature-length list of raw frames.
- If a cue must land on a word or beat, use its timestamp to place the matching visual: `cue_frame = round(cue_seconds * fps)`. Let the brief determine whether to use narration, music, effects, or no sound. Silent deliverables need no placeholder audio track.

## Inspect before spending the render budget

Use the actual render code to sample the most informative moments: both sides of a cut, the densest chart frame, the loop seam, or the end of a camera move. Inspect at delivery aspect ratio for clipped glyphs and obscured subjects. A contact sheet cannot reveal stutter or sync: play a short preview across the hardest transition, with sound if applicable. For expensive renders, estimate runtime from measured seconds per frame × remaining frames.

## Export and hand off

For a shareable MP4, H.264 with `yuv420p`, even pixel dimensions, AAC when audio is requested, and fast-start metadata is a practical baseline. Stream cheap procedural frames into the encoder; save numbered images for an expensive render that may need to resume. Keep generated frames and scratch audio apart from sources. Don't overwrite a previous master by default.

Check the **export**, not just the timeline. For a constant-frame-rate MP4, run the [delivery checker](scripts/check_export.py) with FFmpeg and ffprobe on `PATH`. Supply the target values from the brief (`AUDIO` is `present` or `none`):

```sh
python /path/to/code-to-video/scripts/check_export.py "$OUTPUT" --size "${WIDTH}x${HEIGHT}" --fps "$FPS" --frames "$FRAME_COUNT" --audio "$AUDIO"
```

The checker counts decoded video frames, checks timing and stream presence, and decodes the file through the end. For other deliverables, check the properties that matter: alpha for a transparent overlay, the seam for a loop, or playback in the target application. A decode cannot judge composition or sound quality. Deliver the requested file(s), editable source, and a rebuild command with tool/font prerequisites. If the renderer is unavailable or playback was not checked, say what was and was not verified.
