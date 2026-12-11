---
name: code-to-video
description: Make or revise a video by writing editable animation code, previewing shots, and rendering a verified movie file. Use for procedural shorts, animated explainers, motion graphics, and code-driven 3D shots; not for prompting a text-to-video model or merely transcoding existing footage.
---

# Code to video

Start with what the viewer should notice, not the choice of library. If the brief is “a lighthouse in fog,” the event might be *a second light answers across the water*. That determines which shots, motion, and sounds earn screen time.

## Set the delivery target

Extract duration, aspect ratio, frame rate, sound requirements, and deliverable from the brief. If an artistic choice is open, make one. If “pure code” matters, distinguish procedural visuals from imported fonts, reference images, music, or footage. A request for a movie calls for the file and editable source; a request for a storyboard or approval stills stops there.

Use the existing project stack unless it prevents the shot. For a new project, choose the least complicated renderer that can do the work:

| The shot depends on… | Good starting point | Preview mechanism |
| --- | --- | --- |
| Silhouettes, parallax, plots, or custom pixels | Python + Pillow; NumPy for pixel fields or synthesis | Call the same frame function used in export. [Runnable starter](assets/signal.py). |
| Text layout, charts, or editable graphic layers | React/Remotion in a React project; seekable HTML/Canvas or HyperFrames in a web project | Seek to an exact frame/time; wait for fonts, images, and layout before capture. |
| A camera moving *through* geometry, shadows, or reflections | Script Blender with `bpy` | Lock the camera and lighting with low-resolution stills; time a few representative frames before choosing final quality. |

## Author on one clock

- Put cuts and cues on one timeline. For constant frame rate, render exactly `N` frames numbered `0 … N−1`; frame `i` represents `i / fps` seconds. Convert each **absolute** beat or timestamp to a frame rather than adding rounded intervals. Round once and share the cut list with audio.
- Give each shot one job. Write down its opening state, what changes, and its exit cue. A new shot should reveal something a longer hold cannot. Leave text up long enough to read it at the intended screen size.
- Make the image at a given frame reproducible. Seed generated scenery independently of drawing order; keep wall clocks and unseeded randomness out of animation. Bake stateful simulations or replay them from a known state before extracting stills. Cache static layers, not a feature-length list of raw frames.
- If sound is part of the brief, place a specific audible event against a visible cue. At 128 BPM, four bars of 4/4 take 7.5 s, exactly 180 frames at 24 fps. This gave AFTERTONE four musically aligned shots in 30 s; it is an example, not a default template. Silent deliverables need no placeholder audio track.

## Inspect before spending the render budget

Use the actual render code to sample a representative frame of each shot, frames on **both** sides of the most important cut, and the final readable frame. Inspect at delivery aspect ratio: look for clipped glyphs, buried subjects, and unreadable text. A contact sheet cannot reveal stutter or sync: render a short motion preview across a cut and play it with sound when available. If runtime is a concern, use measured seconds per frame × remaining frames before committing to an expensive render.

## Export and hand off

For a shareable MP4, H.264 with `yuv420p`, even pixel dimensions, AAC when audio is requested, and fast-start metadata is a practical baseline. Stream cheap procedural frames into the encoder; save numbered images for an expensive render that may need to resume. Keep generated frames and scratch audio apart from sources. Don't overwrite a previous master by default.

Check the **export**, not just the timeline. With FFmpeg and ffprobe on `PATH`, run the [delivery checker](scripts/check_export.py) using the actual target values; for example:

```sh
python /path/to/code-to-video/scripts/check_export.py film.mp4 --size 1280x720 --fps 24 --frames 720 --audio present
```

The checker counts decoded video frames, checks timing and stream presence, and decodes the file through the end. It cannot judge framing, audio quality, or whether the cut lands. Inspect the exported cut and listen for clipped peaks or an abrupt tail. Deliver the movie, editable source, and a rebuild command with tool/font prerequisites. If the renderer is unavailable or playback was not checked, say what was and was not verified.
