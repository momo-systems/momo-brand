import os, subprocess, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image

O="momo-brand"
for d in ("logo","tauri-icons","web","social","vue"): os.makedirs(f"{O}/{d}",exist_ok=True)
PEACH,APRICOT,PLUM,CREAM,LEAF,BLUSH="#FF6F6B","#FFB36B","#2B1B3D","#FFF6EF","#45B787","#FFD9CC"

BODY="M256 134C296 92 452 98 452 266C452 376 364 450 256 450C222 450 192 443 166 431L76 466C94 438 101 413 100 391C75 357 60 315 60 266C60 98 216 92 256 134Z"
LEAFP="M262 117C260 64 308 32 380 40C374 98 328 128 262 117Z"
def spark(cx,cy,r):
    k=r*.22
    return f"M{cx} {cy-r}C{cx+k*.4} {cy-k*1.6} {cx+k*1.6} {cy-k*.4} {cx+r} {cy}C{cx+k*1.6} {cy+k*.4} {cx+k*.4} {cy+k*1.6} {cx} {cy+r}C{cx-k*.4} {cy+k*1.6} {cx-k*1.6} {cy+k*.4} {cx-r} {cy}C{cx-k*1.6} {cy-k*.4} {cx-k*.4} {cy-k*1.6} {cx} {cy-r}Z"
def inner(c,small=False):
    if small: return f'<circle cx="150" cy="282" r="42" fill="{c}"/><path d="{spark(320,278,100)}" fill="{c}"/>'
    return f'<circle cx="152" cy="282" r="31" fill="{c}"/><circle cx="244" cy="282" r="31" fill="{c}"/><path d="{spark(354,280,62)}" fill="{c}"/>'
GRAD=f'<linearGradient id="g" x1="80" y1="90" x2="420" y2="460" gradientUnits="userSpaceOnUse"><stop stop-color="{APRICOT}"/><stop offset="1" stop-color="{PEACH}"/></linearGradient>'
def mark(small=False):
    return f'<path d="{BODY}" fill="url(#g)"/><path d="{LEAFP}" fill="{LEAF}"/>'+inner(CREAM,small)
def mono(c,small=False):
    return f'<mask id="k"><rect width="512" height="512" fill="#fff"/>{inner("#000",small)}</mask><path d="{BODY}" fill="{c}" mask="url(#k)"/><path d="{LEAFP}" fill="{c}"/>'
def svg(w,h,body,defs="",label="Momo"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><title>{label}</title><defs>{defs}</defs>{body}</svg>'
def save(p,s): open(f"{O}/{p}","w").write(s)

# wordmark: hand-built round strokes, box 0..660 x 0..160
def word(c):
    def m(x): return f"M{x} 138V76A37 37 0 0 1 {x+74} 76V138M{x+74} 76A37 37 0 0 1 {x+148} 76V138"
    def o(x): return f"M{x} 88a50 50 0 1 0 100 0a50 50 0 1 0 -100 0"
    d=m(18)+o(212)+m(358)+o(552)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
WW,WH=670,160

save("logo/mark.svg",svg(512,512,mark(),GRAD))
save("logo/mark-mono-plum.svg",svg(512,512,mono(PLUM)))
save("logo/mark-mono-white.svg",svg(512,512,mono("#fff")))
for n,c in (("plum",PLUM),("cream",CREAM)):
    save(f"logo/wordmark-{n}.svg",svg(WW,WH,word(c)))
    save(f"logo/lockup-horizontal-{n}.svg",svg(1080,360,f'<g transform="translate(20 20) scale(.625)">{mark()}</g><g transform="translate(380 94) scale(1.01)">{word(c)}</g>',GRAD))
    save(f"logo/lockup-stacked-{n}.svg",svg(760,640,f'<g transform="translate(124 0)">{mark()}</g><g transform="translate(45 465)">{word(c)}</g>',GRAD))

# app icons
def tile(small=False,pad=0,r=112):
    s=(1024-2*pad)/1024
    sc,tx,ty=(1.72,72,70) if small else (1.5,128,128)
    return svg(1024,1024,f'<g transform="translate({pad} {pad}) scale({s})"><rect width="1024" height="1024" rx="{r*2}" fill="{PLUM}"/><g transform="translate({tx} {ty}) scale({sc})">{mark(small)}</g></g>',GRAD)
def png(s,w,h=None):
    b=subprocess.run(["rsvg-convert","-w",str(w),"-h",str(h or w)],input=s.encode(),capture_output=True,check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGBA")
save("logo/app-icon.svg",tile())
png(tile(),1024).save(f"{O}/logo/app-icon-1024.png")
T=f"{O}/tauri-icons"
at=lambda n: png(tile(n<=48),n)
for name,n in {"32x32":32,"128x128":128,"128x128@2x":256,"icon":512,"StoreLogo":50,**{f"Square{n}x{n}Logo":n for n in (30,44,71,89,107,142,150,284,310)}}.items():
    at(n).save(f"{T}/{name}.png")
def ico(p,sizes):
    ims=[at(n) for n in sizes]
    ims[-1].save(p,format="ICO",sizes=[(n,n) for n in sizes],append_images=ims[:-1])
ico(f"{T}/icon.ico",[16,24,32,48,64,128,256])
mac=png(tile(pad=100,r=92),1024)
mac.save(f"{T}/icon.icns",format="ICNS")
save("web/favicon.svg",tile(True))
ico(f"{O}/web/favicon.ico",[16,32,48])
at(180).save(f"{O}/web/apple-touch-icon.png")

# outlined text
FD="/usr/share/fonts"
def find(n): return subprocess.run(["find",FD,"-name",n],capture_output=True,text=True).stdout.split()[0]
F={k:TTFont(find(f"Poppins-{k}.ttf")) for k in ("Regular","Medium","Bold")}
def text(t,x,y,size,c,w="Regular",track=0):
    f=F[w];gs=f.getGlyphSet();cm=f.getBestCmap();s=size/f["head"].unitsPerEm;out="";cx=0
    for ch in t:
        g=cm[ord(ch)];p=SVGPathPen(gs);gs[g].draw(p)
        out+=f'<path transform="translate({cx:.1f} 0)" d="{p.getCommands()}"/>';cx+=gs[g].width+track/s
    return f'<g fill="{c}" transform="translate({x} {y}) scale({s} {-s})">{out}</g>', cx*s

def bubble(x,y,t,mine=False,typing=False):
    if typing:
        return f'<rect x="{x}" y="{y}" width="112" height="56" rx="28" fill="#432E5C"/>'+"".join(f'<circle cx="{x+32+i*24}" cy="{y+28}" r="7" fill="{BLUSH}"/>' for i in range(2))+f'<path d="{spark(x+80,y+28,13)}" fill="{APRICOT}"/>'
    _,w=text(t,0,0,21,"#000");w+=48
    bx=x-w if mine else x
    g,_=text(t,bx+24,y+36,21,PLUM if mine else CREAM)
    return f'<rect x="{bx:.1f}" y="{y}" width="{w:.1f}" height="56" rx="28" fill="{"url(#g)" if mine else "#432E5C"}"/>'+g

def banner(W,H,chat=True):
    b=f'<rect width="{W}" height="{H}" fill="{PLUM}"/>'
    cy=H/2
    x=90
    b+=f'<g transform="translate({x} {cy-160}) scale(.27)">{mark()}</g>'
    b+=f'<g transform="translate({x+160} {cy-130}) scale(.62)">{word(CREAM)}</g>'
    b+=text("Stories that text back.",x,cy+40,44,CREAM,"Bold")[0]
    b+=text("A chat-sim visual novel engine in Rust, Tauri and Vue",x,cy+90,23,BLUSH)[0]
    b+=text("AI-ASSISTED  ·  AUTOMATION PIPELINE  ·  FORKED FROM AYAKA",x,cy+142,15,APRICOT,"Medium",1)[0]
    if chat:
        L,R,t=W-450,W-90,cy-180
        b+=bubble(L,t,"did you finish chapter 3?")
        b+=bubble(R,t+76,"almost. one choice left",True)
        b+=bubble(L,t+152,"pick carefully...")
        b+=bubble(R,t+228,"no pressure then",True)
        b+=bubble(L,t+304,"",typing=True)
    return svg(W,H,b,GRAD,"Momo: stories that text back")
for n,(w,h) in {"readme-banner":(1280,440),"github-social-preview":(1280,640)}.items():
    s=banner(w,h);save(f"social/{n}.svg",s);png(s,w,h).save(f"{O}/social/{n}.png")

# tokens + Vue
save("vue/momo-tokens.css",f""":root {{
  --momo-peach: {PEACH};
  --momo-apricot: {APRICOT};
  --momo-plum: {PLUM};
  --momo-cream: {CREAM};
  --momo-blush: {BLUSH};
  --momo-leaf: {LEAF};
  --momo-bubble-in: #432E5C;
  --momo-gradient: linear-gradient(135deg, {APRICOT}, {PEACH});
  --momo-radius-bubble: 28px;
  --momo-font: "Poppins", system-ui, sans-serif;
}}
""")
tpl=mark().replace('url(#g)','url(#${gid})')
body=mark().replace('url(#g)','__G__').replace('fill="__G__"',':fill="`url(#${gid})`"')
grad=GRAD.replace('id="g"',':id="gid"').replace('stop-color','stop-color')
save("vue/MomoLogo.vue",f'''<script setup lang="ts">
withDefaults(defineProps<{{ size?: number | string }}>(), {{ size: 48 }})
const gid = `momo-g-${{Math.random().toString(36).slice(2, 8)}}`
</script>

<template>
  <svg :width="size" :height="size" viewBox="0 0 512 512" role="img" aria-label="Momo">
    <defs>{grad}</defs>
    {body}
  </svg>
</template>
''')

save("BRAND.md",f"""# Momo brand guide

**Tagline:** Stories that text back.

**One-liner:** Momo is a chat-sim visual novel engine built with Rust, Tauri and Vue, forked from Ayaka, with AI assistance and an automation pipeline.

## Idea
*Momo* is Japanese for peach. The mark is a peach that is also a chat bubble. Inside, a typing indicator ends in a spark: the AI assist.

## Colour
| Name | Hex | Use |
|---|---|---|
| Plum | {PLUM} | Dark background, text on light |
| Cream | {CREAM} | Light background, text on dark |
| Peach | {PEACH} | Primary accent |
| Apricot | {APRICOT} | Gradient start, labels on dark |
| Blush | {BLUSH} | Secondary text on dark |
| Leaf | {LEAF} | Leaf, success states |

Peach and Apricot are too light for small text on Cream. Use Plum there.

## Type
Poppins (SIL OFL) for headings and UI. The wordmark is custom drawn, so never retype it in a font.

## Logo rules
- Clear space: the leaf's height on all sides.
- Minimum size: 24 px for the mark, 96 px wide for the wordmark.
- Use the app icon (not the bare mark) at 48 px and below; it has a simplified two-shape interior.
- Do not rotate, stretch, outline or recolour the gradient.
- `-plum` files go on light backgrounds, `-cream` files on dark.

## Voice
Warm, short, conversational. Write like a good text message, not a press release.

## Install
- Copy `tauri-icons/*` into `src-tauri/icons/` of the GUI app.
- Android / iOS icons: `cargo tauri icon logo/app-icon-1024.png` (this overwrites the desktop set too, so copy `tauri-icons` again afterwards).
- Put `web/*` in the Vue app's `public/`.

README header:

    <img src="social/readme-banner.png" alt="Momo: stories that text back" width="100%">

## Attribution
Ayaka is MIT licensed. Keep its LICENSE and copyright notice in the fork, and credit it, for example:

> Momo is a fork of [Ayaka](https://github.com/Uni-Gal/Ayaka).
""")

# overview sheet
def emb(p,x,y,w,h):
    import base64
    b=base64.b64encode(subprocess.run(["rsvg-convert","-w",str(w*2),f"{O}/{p}"],capture_output=True,check=True).stdout).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{b}"/>'
s=f'<rect width="1280" height="1240" fill="#EFE7E1"/>'+emb("social/readme-banner.svg",40,40,1200,412)
s+=f'<rect x="40" y="480" width="590" height="260" rx="20" fill="{CREAM}"/>'+emb("logo/lockup-horizontal-plum.svg",65,515,540,180)
s+=f'<rect x="650" y="480" width="590" height="260" rx="20" fill="{PLUM}"/>'+emb("logo/lockup-horizontal-cream.svg",675,515,540,180)
s+=emb("logo/app-icon.svg",40,770,240,240)
import base64
x=310
for n in (128,64,48,32,16):
    bio=io.BytesIO();at(n).save(bio,"PNG")
    s+=f'<image x="{x}" y="{1010-n}" width="{n}" height="{n}" href="data:image/png;base64,{base64.b64encode(bio.getvalue()).decode()}"/>';x+=n+28
s+=f'<rect x="750" y="770" width="240" height="240" rx="20" fill="#fff"/>'+emb("logo/mark-mono-plum.svg",780,800,180,180)
s+=f'<rect x="1000" y="770" width="240" height="240" rx="20" fill="{PEACH}"/>'+emb("logo/mark-mono-white.svg",1030,800,180,180)
for i,(n,c) in enumerate((("Plum",PLUM),("Cream",CREAM),("Peach",PEACH),("Apricot",APRICOT),("Blush",BLUSH),("Leaf",LEAF))):
    x=40+i*202
    s+=f'<rect x="{x}" y="1040" width="190" height="110" rx="16" fill="{c}"/>'+text(n,x,1180,18,PLUM,"Medium")[0]+text(c,x,1208,16,PLUM)[0]
png(svg(1280,1240,s),1280,1240).save("overview.png")
