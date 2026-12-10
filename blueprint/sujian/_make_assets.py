"""素笺皮肤（原「小票」receipt-ink 改名重做）的位图素材：阿青手写 SVG，用 Chrome 出 2 倍透明底 WebP。
用法：python3 -I _make_assets.py <输出目录>"""
import os, sys
from PIL import Image

OUT = sys.argv[1]
INK = "#26231f"
INKF = """<filter id='ink' x='-5%' y='-5%' width='110%' height='110%'>
 <feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='4' result='n'/>
 <feColorMatrix in='n' type='matrix' values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.45' result='holes'/>
 <feComposite in='SourceGraphic' in2='holes' operator='in' result='a'/>
 <feTurbulence type='fractalNoise' baseFrequency='.035' numOctaves='2' seed='9' result='w'/>
 <feDisplacementMap in='a' in2='w' scale='3'/>
</filter>"""


def postmark(INK=INK):
    """邮戳：双圈 + 环形字 + 中间「见字如面」，右边三道波浪销票线。信纸收尾、存根下面都用它。"""
    txt = "SU · JIAN  ·  NOTEPAPER  ·  KKM BLUEPRINT  ·  "
    waves = "".join(f"<path d='M218 {y}c9-7 20 7 30 0s20 7 30 0 20 7 30 0 20 7 30 0' stroke-width='2.2'/>" for y in (86, 104, 122, 140))
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='346' height='220' viewBox='0 0 346 220'>
<defs>{INKF}<path id='ring' d='M110 110m-74 0a74 74 0 1 1 148 0a74 74 0 1 1 -148 0'/></defs>
<g filter='url(#ink)' fill='none' stroke='{INK}' opacity='.8' transform='rotate(-8 110 110)'>
 <circle cx='110' cy='110' r='100' stroke-width='4'/>
 <circle cx='110' cy='110' r='92' stroke-width='1.4'/>
 <circle cx='110' cy='110' r='57' stroke-width='1.4'/>
 <text font-family='IBM Plex Mono,monospace' font-weight='700' font-size='13.5' letter-spacing='2.6' fill='{INK}' stroke='none'>
  <textPath href='#ring' startOffset='0'>{txt}</textPath></text>
 <text x='110' y='104' text-anchor='middle' font-family='Noto Serif CJK SC,Noto Serif SC,Source Han Serif SC,Songti SC,serif' font-weight='900' font-size='24' fill='{INK}' stroke='none' letter-spacing='2'>见字如面</text>
 <text x='110' y='132' text-anchor='middle' font-family='IBM Plex Mono,monospace' font-weight='700' font-size='12.5' fill='{INK}' stroke='none' letter-spacing='2.5'>No.001</text>
 <path d='M76 142h68' stroke-width='1.3' stroke-dasharray='3 3'/>
 {waves}
</g></svg>"""


def nav_note():
    """首页图标：一张折了角的信纸，三行字。"""
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' width='48' height='48' fill='none' stroke='{INK}' "
            "stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
            "<path d='M5.5 3.5h9.5l3.5 3.5v13.5h-13z'/><path d='M15 3.5V7h3.5'/>"
            "<path d='M8.5 10.5h7M8.5 13.5h7M8.5 16.5h4.5'/></svg>")


ASSETS = {"postmark": postmark(), "postmark-night": postmark("#d8d5cd"), "nav-note": nav_note()}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, svg in ASSETS.items():
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(svg)
    # 截图：node _shot.cjs <目录>（同目录），出 2 倍透明底 PNG，再转 WebP
    os.system(f'node "{os.path.dirname(os.path.abspath(__file__))}/_shot.cjs" "{OUT}" ' + " ".join(ASSETS))
    for name in ASSETS:
        png = os.path.join(OUT, name + ".png")
        im = Image.open(png).convert("RGBA"); im.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=92, method=6)
        os.remove(png); os.remove(os.path.join(OUT, name + ".svg"))
        print(name, im.size, os.path.getsize(os.path.join(OUT, name + ".webp")))

main()
