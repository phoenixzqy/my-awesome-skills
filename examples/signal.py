"""Standalone example: draw one frame or encode a silent four-second animation."""

import argparse
import math
import subprocess
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT, FPS, FRAMES = 640, 360, 24, 96
ROUTE = [(48, 223), (146, 223), (190, 179), (270, 179), (296, 205),
         (370, 205), (427, 148), (533, 148), (591, 206)]
LENGTHS = [math.dist(start, end) for start, end in zip(ROUTE, ROUTE[1:])]
STOPS = [sum(LENGTHS[:index]) for index in range(len(ROUTE))]
INK, MUTED, MINT, AMBER = '#e9ead8', '#95aab0', '#75e7c7', '#ffbc74'


@lru_cache(maxsize=8)
def font(size):
    return ImageFont.load_default(size=size)


def frame(index):
    image = Image.new('RGB', (WIDTH, HEIGHT), '#132329')
    draw = ImageDraw.Draw(image)
    for left in range(16, WIDTH, 16):
        for top in range(96, 275, 16):
            draw.point((left, top), fill='#43535a')
    draw.text((32, 19), 'SIGNAL LINE', font=font(37), fill=INK)
    draw.text((34, 65), 'NIGHT SERVICE     /     RELAY MAP 04', font=font(13), fill=MUTED)
    draw.line((33, 91, 607, 91), fill='#436069')
    draw.line(ROUTE, fill='#4a6870', width=4)
    progress = min(1, max(0, (index - 9) / (FRAMES - 24)))
    distance = STOPS[-1] * progress * progress * (3 - 2 * progress)
    position = ROUTE[0]
    for segment, (start, end) in enumerate(zip(ROUTE, ROUTE[1:])):
        fraction = min(1, max(0, (distance - STOPS[segment]) / LENGTHS[segment]))
        position = tuple(round(first + fraction * (last - first)) for first, last in zip(start, end))
        draw.line((start, position), fill=MINT, width=4)
        if fraction < 1:
            break
    for stop, label in [(0, 'ORIGIN'), (3, 'EXCHANGE'), (7, 'RELAY'), (8, 'PORT')]:
        left, top = ROUTE[stop]
        color = MINT if distance >= STOPS[stop] else MUTED
        draw.ellipse((left-6, top-6, left+6, top+6), fill='#132329', outline=color, width=2)
        label_top = top - 26 if stop == 3 else top + 19
        draw.text((left, label_top), label, font=font(12), fill=color, anchor='mt')
    left, top = position
    radius = 10 + index % 12
    draw.ellipse((left-radius, top-radius, left+radius, top+radius), outline='#8e835f')
    draw.ellipse((left-4, top-4, left+4, top+4), fill=AMBER)
    draw.line((33, 282, 607, 282), fill='#436069')
    label = 'WAITING' if index < 9 else 'IN TRANSIT' if progress < 1 else 'RECEIVED'
    draw.text((34, 301), label, font=font(19), fill=AMBER)
    draw.text((606, 307), f'FRAME {index:02}  /  95', font=font(13), fill=MUTED, anchor='rt')
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--still', type=int, metavar='FRAME')
    args = parser.parse_args()
    if args.still is not None:
        if not 0 <= args.still < FRAMES:
            parser.error('still frame must be 0 through 95')
        with args.output.open('xb') as handle:
            frame(args.still).save(handle, format='PNG')
        return
    command = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-n', '-f', 'rawvideo',
               '-pixel_format', 'rgb24', '-video_size', f'{WIDTH}x{HEIGHT}', '-framerate', str(FPS),
               '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
               '-movflags', '+faststart', '-f', 'mp4', str(args.output.resolve())]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        try:
            for index in range(FRAMES):
                encoder.stdin.write(frame(index).tobytes())
        finally:
            encoder.stdin.close()
        if encoder.wait():
            raise SystemExit('FFmpeg did not finish the export')


if __name__ == '__main__':
    main()
