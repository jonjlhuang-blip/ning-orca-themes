"""Generate original smooth Aurora gradient fields; no external assets."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1] / 'images'\nROOT.mkdir(exist_ok=True)
W,H=1600,900
x,y=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H))
palettes={
 "light":("#B6C9E6",[(.02,.12,.31,"#7299E4"),(.57,-.08,.31,"#C18EDF"),(.96,.76,.36,"#64D6B8"),(.28,1.12,.31,"#EFD1B3"),(.50,.55,.25,"#DCEBFA")]),
 "dark":("#182744",[(.03,.05,.31,"#4D80D4"),(.63,-.08,.43,"#9564C9"),(.95,.82,.36,"#36A69A"),(.28,1.1,.31,"#8A6655"),(.50,.36,.28,"#344E76")])
}
def rgb(v):return np.array([int(v[i:i+2],16) for i in (1,3,5)],dtype=float)
def render(mode):
 base, points=palettes[mode]; a=np.broadcast_to(rgb(base),(H,W,3)).copy()*.36; weights=np.full((H,W),.36)
 for cx,cy,s,hex in points:
  g=np.exp(-((x-cx)**2+(y-cy)**2)/(2*s**2))*1.3
  a+=g[...,None]*rgb(hex);weights+=g
 a/=weights[...,None]
 # subtle grain to prevent visible banding
 a+=np.random.default_rng(2026).normal(0,.31,(H,W,1))
 return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')
for m in palettes:
 im=render(m);im.save(ROOT/f'aurora-atmosphere-{m}.webp',quality=88,method=6)
