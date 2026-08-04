"""Copy this file into a problem workspace and implement frame(t).

Keep typography and rendering helpers unchanged unless the user explicitly
requests a different visual system.
"""
from PIL import Image, ImageDraw, ImageFont
import json, math, os, subprocess

W, H, FPS = 1280, 720, 24
BG = (249, 249, 245)
INK = (43, 61, 64)
MUTED = (104, 119, 121)
TEAL = (45, 139, 167)
ORANGE = (241, 151, 0)
CONSTRAINT = (168, 62, 104)
EXCLUDED = (250, 229, 234)
SAFE = (72, 72, 1208, 648)
BASE_SIZE = 30
SONGTI = '/System/Library/Fonts/Supplemental/Songti.ttc'

def font(size=BASE_SIZE):
    return ImageFont.truetype(SONGTI, size, index=6)

F = font()

def ease(value):
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)

def draw_cn(draw, xy, value, color=INK, anchor='la'):
    # Only Chinese prose belongs here. Render any mathematical token as LaTeX.
    draw.text(xy, value, font=F, fill=color, anchor=anchor)

def write_cn(draw, xy, value, progress, color=INK):
    count = max(0, min(len(value), math.ceil(len(value) * ease(progress))))
    if count:
        draw_cn(draw, xy, value[:count], color)

class MathAssets:
    def __init__(self, directory, names):
        self.items = {}
        for name in names:
            image = Image.open(os.path.join(directory, name + '.png')).convert('RGBA')
            bbox = image.getchannel('A').getbbox()
            if bbox:
                pad = 14
                image = image.crop((max(0, bbox[0]-pad), max(0, bbox[1]-pad),
                                    min(image.width, bbox[2]+pad), min(image.height, bbox[3]+pad)))
            self.items[name] = image

    def paste(self, canvas, name, center, reveal=1.0, opacity=1.0):
        # Browser assets are rendered at 2×. Always composite at 0.5×.
        source = self.items[name]
        layer = source.resize((max(1, round(source.width * .5)),
                               max(1, round(source.height * .5))), Image.Resampling.LANCZOS)
        if opacity < 1:
            alpha = layer.getchannel('A').point(lambda value: round(value * max(0, opacity)))
            layer.putalpha(alpha)
        width = max(0, min(layer.width, round(layer.width * ease(reveal))))
        if not width:
            return
        part = layer.crop((0, 0, width, layer.height))
        x = round(center[0] - layer.width / 2)
        y = round(center[1] - layer.height / 2)
        canvas.paste(part, (x, y), part)

def axes(draw, box, x_range, y_range, color=TEAL):
    x0, y0, x1, y1 = box
    xa, xb = x_range
    ya, yb = y_range
    def point(x, y):
        return (x0 + (x-xa)/(xb-xa)*(x1-x0), y1 - (y-ya)/(yb-ya)*(y1-y0))
    px, py = point(0, 0)
    draw.line((x0, py, x1, py), fill=color, width=3)
    draw.line((px, y0, px, y1), fill=color, width=3)
    draw.polygon([(x1,py),(x1-12,py-7),(x1-12,py+7)], fill=color)
    draw.polygon([(px,y0),(px-7,y0+12),(px+7,y0+12)], fill=color)
    for value in range(math.ceil(xa), math.floor(xb)+1):
        q = point(value, 0); draw.line((q[0],q[1]-4,q[0],q[1]+4), fill=(120,158,164), width=1)
    for value in range(math.ceil(ya), math.floor(yb)+1):
        q = point(0, value); draw.line((q[0]-4,q[1],q[0]+4,q[1]), fill=(120,158,164), width=1)
    return point

def draw_curve(draw, point, fn, start, end, progress, color=TEAL, samples=320):
    visible_end = start + (end-start) * ease(progress)
    points = []
    for i in range(samples):
        x = start + (visible_end-start) * i / max(1, samples-1)
        try:
            q = point(x, fn(x))
            if -100 < q[0] < W+100 and -100 < q[1] < H+100:
                points.append(q)
        except (ValueError, ZeroDivisionError, OverflowError):
            if len(points) > 1:
                draw.line(points, fill=color, width=5, joint='curve')
            points = []
    if len(points) > 1:
        draw.line(points, fill=color, width=5, joint='curve')

def shade_between_horizontal(draw, box, y_top, y_bottom, point, progress):
    x0, _, x1, _ = box
    top = point(0, y_top)[1]
    bottom = point(0, y_bottom)[1]
    visible_x = x0 + (x1-x0) * ease(progress)
    draw.rectangle((x0, min(top,bottom), visible_x, max(top,bottom)), fill=EXCLUDED)
    draw.line((x0, top, visible_x, top), fill=CONSTRAINT, width=3)
    draw.line((x0, bottom, visible_x, bottom), fill=CONSTRAINT, width=3)

def local_progress(t, start, duration):
    return max(0.0, min(1.0, (t-start) / max(.001, duration)))

def frame(t):
    """Implement the problem-specific storyboard here and return an RGB PIL image."""
    raise NotImplementedError('Implement frame(t) using the storyboard')

def render(output, timing_json, narration, ffmpeg='ffmpeg'):
    with open(timing_json, encoding='utf-8') as source:
        timing = json.load(source)
    silent = os.path.splitext(output)[0] + '.silent.mp4'
    process = subprocess.Popen([
        ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo',
        '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', silent
    ], stdin=subprocess.PIPE)
    for index in range(math.ceil(timing['total'] * FPS)):
        process.stdin.write(frame(index / FPS).tobytes())
    process.stdin.close()
    if process.wait() != 0:
        raise RuntimeError('Video render failed')
    subprocess.run([
        ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-i', silent,
        '-itsoffset', '1.0', '-i', narration, '-c:v', 'copy', '-c:a', 'aac',
        '-b:a', '192k', '-shortest', output
    ], check=True)
