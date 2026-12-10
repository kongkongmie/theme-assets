"""小票皮肤的位图素材：阿青手写 SVG，用 Chrome 出 2 倍透明底 WebP。
用法：python3 -I make_assets.py <输出目录>"""
import asyncio, io, os, sys, math, random
from PIL import Image
from playwright.async_api import async_playwright

OUT = sys.argv[1]
INK = "#26231f"

def icon(body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' width='48' height='48' fill='none' stroke='{INK}' "
            f"stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>{body}</svg>")

ICONS = {
    # 首页：一张小票（齿边 + 三行字 + 合计）
    "nav-receipt": icon("<path d='M5.5 3h13v17.2l-2.2-1.3-2.1 1.3-2.2-1.3-2.2 1.3-2.1-1.3-2.2 1.3z'/>"
                        "<path d='M8.5 7.5h7M8.5 10.5h7M8.5 13.5h4'/><path d='M14 13.5h1.5' stroke-width='2.2'/>"),
    # 叙事注入：价签 + 一颗星
    "nav-tag": icon("<path d='M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7l8.3 8.3a1 1 0 0 1 0 1.4l-7.3 7.3a1 1 0 0 1-1.4 0z'/>"
                    "<circle cx='8' cy='8' r='1.4'/><path d='M14 11.2l.7 1.6 1.7.2-1.3 1.1.4 1.7-1.5-.9-1.5.9.4-1.7-1.3-1.1 1.7-.2z' stroke-width='1.1'/>"),
    # QR：对话框里的三点
    "nav-chat": icon("<path d='M4 5.5h16v10.5h-9l-4.5 3.5v-3.5H4z'/><path d='M8.5 10.8h.01M12 10.8h.01M15.5 10.8h.01' stroke-width='2.4'/>"),
    # 条目控制：打勾清单
    "nav-list": icon("<path d='M4 6.5l1.4 1.4L8 5.3M4 12.5l1.4 1.4L8 11.3'/><rect x='4' y='16.5' width='3.6' height='3.6' rx='.5'/>"
                     "<path d='M11 6.6h9M11 12.6h9M11 18.3h6'/>"),
    # 综合设置：三条推子
    "nav-sliders": icon("<path d='M4 6.5h16M4 12h16M4 17.5h16' stroke-opacity='.55'/>"
                        "<circle cx='9' cy='6.5' r='2.1' fill='#f4f1e9'/><circle cx='15.5' cy='12' r='2.1' fill='#f4f1e9'/><circle cx='7' cy='17.5' r='2.1' fill='#f4f1e9'/>"),
}


def stamp():
    """圆形橡皮章：外双圈 + 环形字 + 中间「已打印」，油墨不匀用滤镜做。"""
    red = "#2b2a27"
    txt = "BLUEPRINT ✦ RECEIPT ✦ PRINTED ✦ KKM ✦ "
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220' viewBox='0 0 220 220'>
<defs>
<filter id='ink' x='-5%' y='-5%' width='110%' height='110%'>
 <feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='4' result='n'/>
 <feColorMatrix in='n' type='matrix' values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.45' result='holes'/>
 <feComposite in='SourceGraphic' in2='holes' operator='in' result='a'/>
 <feTurbulence type='fractalNoise' baseFrequency='.035' numOctaves='2' seed='9' result='w'/>
 <feDisplacementMap in='a' in2='w' scale='3.2'/>
</filter>
<path id='ring' d='M110 110m-72 0a72 72 0 1 1 144 0a72 72 0 1 1 -144 0'/>
</defs>
<g filter='url(#ink)' fill='none' stroke='{red}' opacity='.82' transform='rotate(-12 110 110)'>
 <circle cx='110' cy='110' r='100' stroke-width='5'/>
 <circle cx='110' cy='110' r='91' stroke-width='1.6'/>
 <circle cx='110' cy='110' r='55' stroke-width='1.6'/>
 <text font-family='IBM Plex Mono,monospace' font-weight='700' font-size='15.5' letter-spacing='3.2' fill='{red}' stroke='none'>
  <textPath href='#ring' startOffset='0'>{txt}</textPath></text>
 <text x='110' y='108' text-anchor='middle' font-family='Noto Sans CJK SC,Noto Sans SC,sans-serif' font-weight='900' font-size='30' fill='{red}' stroke='none' letter-spacing='2'>已打印</text>
 <text x='110' y='134' text-anchor='middle' font-family='IBM Plex Mono,monospace' font-weight='700' font-size='13' fill='{red}' stroke='none' letter-spacing='2.5'>No.001</text>
 <path d='M70 144h80' stroke-width='1.4' stroke-dasharray='3 3'/>
</g></svg>"""


def staple():
    return """<svg xmlns='http://www.w3.org/2000/svg' width='120' height='40' viewBox='0 0 120 40'>
<defs><linearGradient id='m' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0' stop-color='#f3f3f0'/><stop offset='.45' stop-color='#a9aaa6'/><stop offset='.55' stop-color='#8d8e8a'/><stop offset='1' stop-color='#d9dad6'/></linearGradient></defs>
<path d='M14 27 L14 19 Q14 15 18 15 L102 15 Q106 15 106 19 L106 27' fill='none' stroke='#0000002e' stroke-width='7' stroke-linecap='round' transform='translate(1.5 2.5)'/>
<path d='M14 27 L14 19 Q14 15 18 15 L102 15 Q106 15 106 19 L106 27' fill='none' stroke='url(#m)' stroke-width='6' stroke-linecap='round'/>
<path d='M18 13.6 L102 13.6' stroke='#ffffffcc' stroke-width='1.2' stroke-linecap='round'/>
</svg>"""


def pen():
    """一支蓝色圆珠笔，斜放。"""
    return """<svg xmlns='http://www.w3.org/2000/svg' width='300' height='60' viewBox='0 0 300 60'>
<defs>
<linearGradient id='b' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5b75a8'/><stop offset='.35' stop-color='#8ea3cc'/><stop offset='.6' stop-color='#3f5788'/><stop offset='1' stop-color='#2c3f66'/></linearGradient>
<linearGradient id='c' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#e9e9e6'/><stop offset='.4' stop-color='#ffffff'/><stop offset='.7' stop-color='#b9bab6'/><stop offset='1' stop-color='#8c8d89'/></linearGradient>
<linearGradient id='g' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3a3833'/><stop offset='.4' stop-color='#6b6860'/><stop offset='1' stop-color='#22201c'/></linearGradient>
<filter id='s' x='-10%' y='-50%' width='120%' height='220%'><feGaussianBlur stdDeviation='2.2'/></filter>
</defs>
<g transform='translate(0 6)'>
<path d='M40 34 L262 34 L292 30 L262 26 L40 26z' fill='#00000038' filter='url(#s)' transform='translate(4 8)'/>
<path d='M30 18 h196 v16 h-196 a8 8 0 0 1 0 -16z' fill='url(#b)'/>
<path d='M226 18 h22 l26 6.5 v3 l-26 6.5 h-22z' fill='url(#g)'/>
<path d='M274 24.5 l10 1.5 l-10 1.5z' fill='#b9bab6'/>
<circle cx='284.5' cy='26' r='1.1' fill='#3f3d38'/>
<path d='M196 18 h10 v16 h-10z' fill='#ffffff22'/>
<path d='M44 13 h88 a3 3 0 0 1 3 3 v2.5 h-91z' fill='url(#c)'/>
<path d='M60 15.5 h70' stroke='#ffffff' stroke-width='1' opacity='.8'/>
<path d='M44 16 q-6 0 -6 6 v3 h6z' fill='url(#c)'/>
<text x='150' y='29.5' font-family='IBM Plex Mono,monospace' font-size='7' font-weight='700' fill='#dfe6f5' letter-spacing='1.5'>BP · 0.5</text>
</g></svg>"""


ASSETS = dict(ICONS)
def pencil():
    """一支削好的铅笔（灰色六角杆 + 原木笔尖 + 石墨），墨水屏里只剩灰阶。"""
    return """<svg xmlns='http://www.w3.org/2000/svg' width='300' height='56' viewBox='0 0 300 56'>
<defs>
<linearGradient id='b' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8d8b86'/><stop offset='.33' stop-color='#b9b7b1'/><stop offset='.34' stop-color='#6f6d68'/><stop offset='.66' stop-color='#5b5955'/><stop offset='.67' stop-color='#8a8883'/><stop offset='1' stop-color='#55534f'/></linearGradient>
<linearGradient id='w' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ddd2bd'/><stop offset='.5' stop-color='#efe6d4'/><stop offset='1' stop-color='#b9ad97'/></linearGradient>
<linearGradient id='f' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#c9c9c6'/><stop offset='.4' stop-color='#f2f2f0'/><stop offset='1' stop-color='#8e8e8b'/></linearGradient>
<filter id='s' x='-10%' y='-60%' width='120%' height='240%'><feGaussianBlur stdDeviation='2'/></filter>
</defs>
<g transform='translate(0 4)'>
<path d='M30 34 L250 34 L290 27 L250 22 L30 22z' fill='#00000030' filter='url(#s)' transform='translate(3 8)'/>
<rect x='8' y='14' width='22' height='18' rx='3' fill='#a9a7a2'/>
<rect x='30' y='13' width='18' height='20' fill='url(#f)'/>
<path d='M34 13v20M38 13v20M44 13v20' stroke='#8e8e8b' stroke-width='.8'/>
<rect x='48' y='14' width='190' height='18' fill='url(#b)'/>
<path d='M238 14 L276 21.6 L276 24.4 L238 32z' fill='url(#w)'/>
<path d='M238 14 q4 3 0 6 q4 3 0 6 q4 3 0 6' fill='none' stroke='#6f6d68' stroke-width='.8'/>
<path d='M268 20 L284 23 L268 26z' fill='#2e2d2a'/>
<text x='70' y='26.6' font-family='IBM Plex Mono,monospace' font-size='7.5' font-weight='700' fill='#e9e8e3' letter-spacing='1.6'>BLUEPRINT · HB</text>
</g></svg>"""


ASSETS.update({"stamp": stamp(), "staple": staple(), "pencil": pencil()})


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(device_scale_factor=2)
        for name, svg in ASSETS.items():
            await pg.set_content(f"<html><body style='margin:0;background:transparent'>{svg}</body></html>")
            await pg.wait_for_timeout(150)
            png = await pg.locator("svg").screenshot(omit_background=True)
            im = Image.open(io.BytesIO(png)).convert("RGBA")
            im.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=92, method=6)
            print(name, im.size)
        await b.close()

asyncio.run(main())
