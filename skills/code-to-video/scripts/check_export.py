"""Check a local constant-frame-rate MP4 against its delivery target."""

import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path


def inspect(args):
    movie = str(args.movie.resolve(strict=True))
    metadata = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-of', 'json', movie,
    ]))
    streams = metadata['streams']
    videos = [item for item in streams if item['codec_type'] == 'video' and not item.get('disposition', {}).get('attached_pic')]
    audio = [item for item in streams if item['codec_type'] == 'audio']
    if len(videos) != 1:
        raise ValueError(f'expected one video stream, found {len(videos)}')
    video = videos[0]
    for label, actual, expected in [
        ('size', f"{video['width']}x{video['height']}", args.size),
        ('average fps', Fraction(video['avg_frame_rate']), args.fps),
        ('decoded frames', int(video['nb_read_frames']), args.frames),
        ('audio', 'present' if audio else 'none', args.audio),
    ]:
        if actual != expected:
            raise ValueError(f'{label}: expected {expected}, found {actual}')
    duration = args.frames / args.fps
    for stream in [video, *audio]:
        length = Fraction(stream['duration'])
        tolerance = 1 / args.fps if stream is video else max(1 / args.fps, Fraction(1, 20))
        if abs(length - duration) > tolerance:
            raise ValueError(f"{stream['codec_type']} duration: {float(length):.3f}s, expected {float(duration):.3f}s")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-i', movie,
                    '-map', f"0:{video['index']}", '-map', '0:a?', '-f', 'null', '-'], check=True)
    print(f'PASS: {args.frames} frames, {args.size}, {args.fps} fps, {float(duration):g}s, audio {args.audio}; decoded to end')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie', type=Path)
    parser.add_argument('--size', required=True, help='e.g. 1280x720')
    parser.add_argument('--fps', type=Fraction, required=True, help='integer or fraction, e.g. 30000/1001')
    parser.add_argument('--frames', type=int, required=True)
    parser.add_argument('--audio', choices=['present', 'none'], required=True)
    args = parser.parse_args()
    if args.fps <= 0 or args.frames <= 0:
        parser.error('fps and frames must be positive')
    try:
        inspect(args)
    except (OSError, KeyError, ValueError, ZeroDivisionError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'FAIL: {error}\n')


if __name__ == '__main__':
    main()
