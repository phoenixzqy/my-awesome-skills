# my-awesome-skills

## Code to Video

Turn a new video brief into editable source and a rendered video. The [skill](skills/code-to-video/SKILL.md) works with the subject, audience, duration, format, and style you specify. It guides renderer selection, animation timing, preview, and export verification without prescribing a template or requiring a particular framework.

### Install and use

With the [Skills CLI](https://skills.sh/), run this in the project where you want the skill:

```sh
npx skills add phoenixzqy/my-awesome-skills --skill code-to-video
```

Or copy the entire `skills/code-to-video/` directory into your agent's skills directory. You need only the renderer suited to your brief. For example:

- “Use code-to-video to animate the monthly values in this CSV as a 15-second vertical chart. Label the peak and export a silent MP4.”
- “Use code-to-video to make a seamless 3D turntable loop of this model on a transparent background. Give me the render and the editable scene script.”

### Optional standalone example

![Frame 60 of a pulse travelling between relay stations.](docs/signal.png)

This example shows how one frame function can produce both a preview and a silent MP4. It is not part of the installed skill. From the repository root, use Python 3.10+ with `Pillow>=10.1` installed and `ffmpeg` (with `libx264`) and `ffprobe` on `PATH`:

```sh
python examples/signal.py --still 60 preview.png
python examples/signal.py signal.mp4
python skills/code-to-video/scripts/check_export.py signal.mp4 --size 640x360 --fps 24 --frames 96 --audio none
```

[Community research](docs/design-notes.md) documents the two widely installed skills that informed the preview and rendering workflow.
