# my-awesome-skills

## Code to Video

Make an editable film from code, not just a prompt for a video model. The [skill](skills/code-to-video/SKILL.md) helps an agent choose a renderer, cut a sequence against a clock, inspect representative shots, and check the exported movie. It grew out of **AFTERTONE**, a 30-second procedural short with a synthesized score.

![Frame 60 from the included Signal Line animation: a bright pulse travelling between relay stations.](docs/signal.png)

### Install and use

With the [Skills CLI](https://skills.sh/), run this in the project where you want the skill:

```sh
npx skills add phoenixzqy/my-awesome-skills --skill code-to-video
```

Or copy the entire `skills/code-to-video/` directory into your agent's skills directory. Try: **“Use code-to-video to make a 12-second silent vertical explainer of how a relay passes a message. Export an MP4 and leave me the source.”** You don't need Blender, Remotion, and HyperFrames installed together; the shot determines the renderer.

### Try the example without an agent

*Signal Line* is a four-second silent animation with no external media. From the repository root, use Python 3.10+ with `Pillow>=10.1` installed and `ffmpeg` (with `libx264`) and `ffprobe` on `PATH`:

```sh
python skills/code-to-video/assets/signal.py --still 60 preview.png
python skills/code-to-video/assets/signal.py signal.mp4
python skills/code-to-video/scripts/check_export.py signal.mp4 --size 640x360 --fps 24 --frames 96 --audio none
```

[Design notes and popularity evidence](docs/design-notes.md) explain what came from the film, what came from two widely installed community skills, and what we chose not to adopt.
