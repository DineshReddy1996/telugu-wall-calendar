"""Design B – 'Emerald Heritage': deep green + gold, light weekday column, top-accent date cards."""
import re, sys
from playwright.sync_api import sync_playwright
MAP = {"#2b2f7d":"#0b4a3a","#32347d":"#0e5241","#2a3d92":"#11634c","#3a56b8":"#1b8a66","#1f2466":"#083a2d","#262c78":"#0b4a3a",
"#232768":"#073528","#33479f":"#16735a","#2a2f6b":"#0a3f31","#4a4f86":"#3d6b5d","#cdd5ee":"#cfe3da","#c9d3ec":"#cfe3da","#eef2fc":"#ecf6f1",
"#f8f9fe":"#f7fbf9","#eef1fb":"#ecf6f1","#f1f3fb":"#eef6f2","#f7f8fd":"#f8faf6","#dfe5ff":"#d9f0e6","#b6bfe0":"#b9d6c9","#8a93c9":"#8fbfab",
"#c9c2e6":"#c8e0d4","#e8eefc":"#e6f4ee","#eef1f8":"#eef6f2","#4a5070":"#3f5a52",
"#e6f5ea":"#f1eafc","#5fb67a":"#8b6cc9","#13703a":"#5b3aa0","#1f6b3a":"#0e6a86"}
def recolor(s):
    for a, b in MAP.items(): s = re.sub(a, b, s, flags=re.I)
    s = s.replace("rgba(43,47,125", "rgba(11,74,58").replace("rgba(42,61,146", "rgba(17,99,76")
    return s
CSS = '''<style>
.hd{border-radius:8.5mm !important;border:.5mm solid #f2b705 !important;border-bottom-width:.5mm !important;padding:0 6mm !important}
.yr{border-radius:8.5mm !important;border:.5mm solid #f2b705 !important}
.wd{background:linear-gradient(180deg,#11634c,#0b4a3a 60%,#083a2d) !important;border:.45mm solid #e2b33a;box-shadow:inset 0 0 0 .45mm #0b4a3a,inset 0 0 0 .7mm rgba(242,183,5,.55)}
.wd b{color:#fff}.wd span{color:#ffd24a !important}
.wt div{color:#f3fbf7 !important}.wt i{color:#ffd24a !important}
.wd.sun{background:linear-gradient(180deg,#d42027,#a8121a) !important;border-color:#f2c14e;box-shadow:inset 0 0 0 .45mm #a8121a,inset 0 0 0 .7mm rgba(255,210,74,.6)}.wd.sun b{color:#fff}.wd.sun span{color:#ffe08a !important}
.cell{border-radius:0 !important}
.cell.fes{box-shadow:inset 0 1.1mm 0 #e2a900 !important}.cell.hol{box-shadow:inset 0 1.1mm 0 #e01b22 !important}.cell.eka{box-shadow:inset 0 1.1mm 0 #8b6cc9 !important}
.key{border-left-color:#0e5241 !important}.dn{font-size:24pt !important}.cell{padding-top:.4mm !important}.fe{top:.5mm !important}
</style></head>'''
def theme(html):
    html = recolor(html).replace("</head>", CSS, 1)
    html = html.replace('M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z', 'M0 -2.1 A2.1 2.1 0 1 1 0 2.1 A2.1 2.1 0 1 1 0 -2.1Z')
    return html

