from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMG = ROOT / "images"
OUT = ROOT / "output"
IMG.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

W, H = 320, 385
BG = (2, 7, 5, 255)
GREEN = "#62d88b"
MUTED = "#80958a"
WHITE = "#d9e3dc"
YELLOW = "#e6c94e"
FONT_DIR = Path("C:/Windows/Fonts")


def font(name, size):
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default()


F_TINY = font("arial.ttf", 8)
F_SMALL = font("arial.ttf", 10)
F_BOLD = font("arialbd.ttf", 19)

# The static layer contains the quiet monitor shell, separators and tiny status icons.
# The waveform itself is a native ImageList layer so it can change colour from live BPM.
bg = Image.new("RGBA", (W, H), BG)
d = ImageDraw.Draw(bg)
d.line((18, 58, 302, 58), fill=(62, 105, 78, 130), width=1)
d.line((18, 219, 302, 219), fill=(49, 83, 61, 170), width=1)
d.line((18, 319, 302, 319), fill=(39, 72, 50, 130), width=1)
d.text((22, 31), "BIO-MONITOR", font=F_SMALL, fill=MUTED)
d.text((22, 45), "VITAL SIGNAL  /  01", font=F_TINY, fill=(73, 115, 87, 255))
d.text((214, 45), "LOCAL TIME", font=F_TINY, fill=(83, 112, 92, 255))
# Static colon; hours and minutes are separate native digital widgets.
d.text((244, 31), ":", font=font("arial.ttf", 20), fill=WHITE)
d.polygon([(24, 259), (31, 245), (38, 259)], outline=(206, 221, 210, 230))
d.line((31, 250, 31, 255), fill=(206, 221, 210, 230), width=1)
d.point((31, 257), fill=(206, 221, 210, 230))
d.rounded_rectangle((56, 248, 72, 264), radius=3,
                    fill=(183, 151, 44, 90), outline=(222, 196, 74, 210), width=1)
d.ellipse((61, 253, 67, 259), fill=YELLOW)
d.text((82, 251), "HEART RATE", font=F_TINY, fill=(140, 157, 145, 255))
d.text((178, 251), "BPM", font=F_TINY, fill=(115, 140, 123, 255))
d.line((221, 259, 301, 259), fill=(74, 139, 92, 180), width=2)
d.line((221, 263, 281, 263), fill=(38, 82, 50, 120), width=1)
d.text((22, 337), "SYSTEM STATUS", font=F_TINY, fill=(96, 121, 103, 255))
d.text((22, 352), "MONITOR ONLINE", font=F_TINY, fill=(111, 151, 122, 255))
d.text((205, 351), "BAT", font=F_TINY, fill=(103, 133, 112, 255))
d.text((296, 351), "%", font=F_TINY, fill=(150, 170, 155, 255))
bg.convert("RGB").save(IMG / "img_0000.png", quality=95)

# The thumbnail includes sample values only; actual watch values are native data sources.
preview = bg.copy()
pd = ImageDraw.Draw(preview)
pd.text((205, 28), "10", font=F_BOLD, fill=WHITE)
pd.text((250, 28), "08", font=F_BOLD, fill=WHITE)
pd.text((119, 244), "072", font=F_BOLD, fill=GREEN)
pd.text((235, 343), "082", font=F_SMALL, fill=GREEN)
preview_path = [
    (22, 157), (42, 157), (51, 153), (57, 159), (63, 157), (80, 157),
    (92, 155), (100, 157), (111, 157), (121, 155), (128, 99), (135, 188),
    (144, 137), (151, 158), (164, 157), (184, 157), (196, 155), (204, 158),
    (213, 158), (224, 178), (233, 151), (240, 151), (246, 143), (252, 151),
    (259, 159), (268, 123), (276, 123), (283, 166), (290, 166), (297, 137),
    (303, 137)
]
pd.polygon(
    [(230, 151), (238, 151), (243, 143), (250, 143), (255, 159),
     (263, 159), (269, 123), (277, 123), (284, 166), (291, 166),
     (296, 137), (302, 137), (302, 183), (230, 183)],
    fill=(50, 180, 91, 92)
)
pd.line(preview_path, fill=(112, 229, 151, 255), width=2, joint="curve")
preview.convert("RGB").save(OUT / "preview.png", quality=95)
preview.convert("RGB").save(ROOT / "preview.png", quality=95)
preview.convert("RGB").save(IMG / "preview.png", quality=95)


def digit_assets(prefix, color, size, height):
    f = font("arialbd.ttf", size)
    names = []
    # Shape 32 uses ten digit glyphs plus a blank glyph for leading-zero suppression.
    for n in range(11):
        glyph = Image.new("RGBA", (18, height), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glyph)
        if n < 10:
            box = gd.textbbox((0, 0), str(n), font=f)
            tw, th = box[2] - box[0], box[3] - box[1]
            gd.text(((18 - tw) // 2 - box[0], (height - th) // 2 - box[1]),
                    str(n), font=f, fill=color)
        name = f"{prefix}_{n}.png"
        glyph.save(IMG / name)
        names.append(name)
    return names


def shape32(name, x, y, width, height, source, digits, prefix,
            spacing=1, blanking=0, alignment=1):
    color = WHITE if prefix.startswith("time") else GREEN
    names = digit_assets(prefix, color, 20 if prefix.startswith("time") else 22, height)
    return (
        f'    <Widget Shape="32" Name="{name}" X="{x}" Y="{y}" '
        f'Width="{width}" Height="{height}" Alpha="255" Digits="{digits}" '
        f'Alignment="{alignment}" Spacing="{spacing}" Blanking="{blanking}" '
        f'Visible_Src="0" Value_Src="{source}" BitmapList="{"|".join(names)}" />'
    )


widgets = [
    shape32("widget_hour", 205, 26, 37, 27, 811, 2, "time_hour", 1, 0, 1),
    shape32("widget_minute", 250, 26, 37, 27, 1011, 2, "time_minute", 1, 0, 1),
    shape32("widget_pulse", 119, 242, 56, 28, 822, 3, "pulse", 1, 1, 1),
    shape32("widget_battery", 235, 343, 56, 20, 841, 3, "battery", 1, 1, 1),
]

# HR source 822 selects green (<100), amber (100-129), and red (130+).
# These are configurable-looking visual bands, not medical alert thresholds.
basepts = [
    (0, .62), (.07, .62), (.105, .58), (.125, .65), (.15, .62),
    (.24, .62), (.285, .60), (.32, .63), (.36, .62), (.405, .60),
    (.435, .08), (.46, .93), (.50, .43), (.525, .66), (.56, .62),
    (.67, .62), (.71, .61), (.75, .54), (.78, .64), (.82, .46),
    (.85, .56), (.89, .36), (.92, .52), (.95, .49), (1, .49)
]

for cname, rgb in [
    ("green", (90, 222, 132, 255)),
    ("yellow", (255, 211, 74, 255)),
    ("red", (255, 74, 82, 255))
]:
    state = Image.new("RGBA", (284, 98), (0, 0, 0, 0))
    sd = ImageDraw.Draw(state)
    zone = [(int(x * 284), int(y * 98)) for x, y in basepts if x >= .70]
    if zone:
        poly = [(int(.70 * 284), int(.62 * 98))] + zone + [
            (284, 98), (int(.70 * 284), 98)
        ]
        sd.polygon(poly, fill=(rgb[0], rgb[1], rgb[2], 54))
    line = [(int(x * 284), int(y * 98)) for x, y in basepts]
    sd.line(line, fill=rgb, width=2, joint="curve")
    for j in range(4):
        bx = int(236 + j * 10)
        bh = 16 + (j % 2) * 10
        sd.rectangle((bx, 61 - bh, bx + 3, 61),
                     fill=(rgb[0], rgb[1], rgb[2], 145))
    state.save(IMG / f"hr_{cname}.png")

# Animated highlight sweep: twenty transparent frames, looped every 100 ms.
frame_names = []
for fidx in range(20):
    head = (fidx / 19) * .98 + .01
    tail = max(0, head - .12)
    frame = Image.new("RGBA", (284, 98), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)

    def interpolate(t):
        p = t * (len(basepts) - 1)
        i = min(len(basepts) - 2, int(p))
        frac = p - i
        return basepts[i][1] * (1 - frac) + basepts[i + 1][1] * frac

    segment = []
    for k in range(15):
        t = tail + (head - tail) * k / 14
        segment.append((int(t * 284), int(interpolate(t) * 98)))
    if len(segment) > 1:
        fd.line(segment, fill=(235, 255, 240, 235), width=3, joint="curve")
    hx, hy = int(head * 284), int(interpolate(head) * 98)
    fd.ellipse((hx - 3, hy - 3, hx + 3, hy + 3),
               fill=(245, 255, 247, 255), outline=(184, 255, 204, 255), width=1)
    frame_name = f"ecg_frame_{fidx:02d}.png"
    frame.save(IMG / frame_name)
    frame_names.append(frame_name)

# Device type 3651 and 320x385 correspond to the real Active sample projects.
color_list = "(0):hr_green.png|(100):hr_yellow.png|(130):hr_red.png"
widgets.append(
    f'    <Widget Shape="31" Name="widget_hr_ecg_RGBA" X="18" Y="91" '
    f'Width="284" Height="98" Alpha="255" Visible_Src="0" Index_Src="822" '
    f'DefaultIndex="0" BitmapList="{color_list}" />'
)
anim_list = "|".join(f"({i}):{name}" for i, name in enumerate(frame_names))
widgets.append(
    f'    <Widget Shape="31" Name="anim_[0@100]_RGBA" X="18" Y="91" '
    f'Width="284" Height="98" Alpha="255" Visible_Src="0" Index_Src="0" '
    f'DefaultIndex="0" BitmapList="{anim_list}" />'
)

xml = (
    '<?xml version="1.0" encoding="utf-8" ?>\n'
    '<FaceProject DeviceType="3651">\n'
    '  <Screen Title="RE7 Bio-Monitor" Bitmap="preview.png">\n'
    '    <Widget Shape="30" Name="image_back" X="0" Y="0" Width="320" '
    'Height="385" Alpha="255" Visible_Src="0" Bitmap="img_0000.png" />\n'
    + "\n".join(widgets)
    + "\n  </Screen>\n</FaceProject>\n"
)
(ROOT / "RE7.fprj").write_text(xml, encoding="utf-8")
print(f"Generated {ROOT / 'RE7.fprj'} with {len(frame_names)} animation frames")
