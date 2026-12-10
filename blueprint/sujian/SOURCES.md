# 素笺（blueprint/sujian）素材来源

蓝图官方皮肤「素笺」（原「小票」receipt-ink 的第三版）用的位图。

| 文件 | 来源 | 授权 |
|---|---|---|
| postmark.webp / postmark-night.webp | 阿青手写 SVG（`_make_assets.py`），Chrome 截成 2 倍透明底 WebP | 自制，随本仓库使用 |
| nav-note.webp | 同上 | 自制 |

字体沿用 `../receipt/fonts/`（IBM Plex Mono、Space Mono，OFL）。重新生成：`python3 -I _make_assets.py .`（要本机 Node 的 playwright 和 Chrome）。
