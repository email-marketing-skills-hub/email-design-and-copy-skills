"""Regenerate the original envelope-and-pencil icon. Development only: needs Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw

S = 2
root = Path(__file__).resolve().parents[1]
def box(values):
    return tuple(n * S for n in values)
def points(values):
    return [box(p) for p in values]
icon = Image.new("RGBA", (512*S, 512*S))
mask = Image.new("L", icon.size)
ImageDraw.Draw(mask).rounded_rectangle(box((24, 24, 488, 488)), radius=109*S, fill=255)
gradient = Image.new("RGBA", icon.size)
pixels = gradient.load()
for y in range(gradient.height):
    for x in range(gradient.width):
        f = max(0, min(1, (x+y-96)/(1856)))
        pixels[x,y] = (round(50+38*f), round(100-36*f), round(228-62*f), 255)
icon.paste(gradient, (0,0), mask)
d = ImageDraw.Draw(icon)
d.rounded_rectangle(box((119, 168, 391, 376)), radius=31*S, fill="#344092")
d.rounded_rectangle(box((109, 152, 381, 360)), radius=32*S, fill="#FFFFFF")
d.line(points([(133, 188), (231, 267), (245, 272), (258, 267), (356, 188)]), fill="#A5B2FF", width=17*S, joint="curve")
for x,y in [(133,188),(356,188)]:
    d.ellipse(box((x-8,y-8,x+8,y+8)), fill="#A5B2FF")
pencil = [(263,330),(279,273),(389,163),(403,158),(418,163),(433,179),(438,194),(433,208),(323,317)]
d.polygon(points([(x+3,y+8) for x,y in pencil]), fill="#32418D")
d.polygon(points(pencil), fill="#FFD586")
d.line(points(pencil+[pencil[0]]), fill="#3D428C",width=8*S,joint="curve")
d.line(points([(375,178),(417,220)]), fill="#3D428C",width=8*S)
d.line(points([(279,273),(323,317)]), fill="#3D428C",width=8*S)
d.polygon(points([(263,330),(272,298),(297,323)]),fill="#3D428C")
icon.resize((512,512),Image.Resampling.LANCZOS).save(root / ".claude-plugin" / "icon.png", optimize=True)
