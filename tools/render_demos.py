import json
import os
from pathlib import Path
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1] / "docs"
out = root / "media"
out.mkdir(exist_ok=True)
fonts = Path(os.environ["WINDIR"]) / "Fonts"

def font(size, bold=False):
    local = fonts / ("segoeuib.ttf" if bold else "segoeui.ttf")
    return ImageFont.truetype(str(local) if local.exists() else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)

def frame(project, active):
    image = Image.new("RGB", (880, 496), "#0b1112")
    draw = ImageDraw.Draw(image)
    accent = project["accent"]
    light = "#f0f6ef"
    subtle = "#b0bfbb"
    panel = "#111b1d"

    def write(x, y, value, size, color=light, bold=False):
        draw.text((x,y),value,font=font(size,bold),fill=color,anchor="lt")

    def box(bounds, fill, outline="#2a3a39"):
        draw.rounded_rectangle(bounds, radius=12, fill=fill, outline=outline, width=1)

    write(28,23,"AUTOSEPH  /  "+project["category"],15,accent,True)
    write(28,57,project["title"],34,light,True)
    draw.line((28,105,852,105),fill="#2a3a39",width=1)
    write(29,124,"EVENT TIMELINE",14,subtle,True)
    for i,event in enumerate(project["steps"]):
        y = 152 + i*69
        box((28,y,354,y+57), "#23322d" if i == active else panel, accent if i == active else "#2a3a39")
        write(44,y+19,f"{i+1:02d}",16,accent if i<=active else subtle,True)
        write(87,y+18,event["label"],19,light,True)

    box((377,124,852,416),panel)
    write(399,146,"DEMO ACTIVITY",14,accent,True)
    write(399,187,project["steps"][active]["label"],27,light,True)
    for i,line in enumerate(textwrap.wrap(project["steps"][active]["detail"],42)):
        write(400,237+i*29,line,20,subtle)
    draw.line((400,344,829,344),fill="#2a3a39")
    write(401,369,f"EVENT {active+1} OF 4",15,accent,True)
    write(29,455,"SIMULATED WALKTHROUGH",14,accent,True)
    write(649,455,"FICTIONAL SAMPLE DATA",14,subtle,True)
    return image

for project in json.loads((root/"projects.json").read_text(encoding="utf-8")):
    frames = [frame(project,i) for i in range(4)]
    slug = project["slug"]
    frames[0].save(out/f"{slug}.png", optimize=True)
    frames[0].save(out/f"{slug}.gif", save_all=True, append_images=frames[1:], duration=[2200,2400,2400,3000], loop=0, optimize=True)
    command = ["ffmpeg","-nostdin","-loglevel","error","-y","-f","rawvideo","-pixel_format","rgb24","-video_size","880x496","-framerate","1","-i","pipe:0","-vf","fps=24","-c:v","libx264","-threads","2","-pix_fmt","yuv420p","-movflags","+faststart",str(out/f"{slug}.mp4")]
    source = b"".join(image.tobytes()*seconds for image,seconds in zip(frames,(2,3,3,3)))
    subprocess.run(command,input=source,check=True)
    print(slug,flush=True)
