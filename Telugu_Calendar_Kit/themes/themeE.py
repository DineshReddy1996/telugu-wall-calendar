"""Design E – 'Saffron Sunrise': deep saffron + gold, light underlined headers, bottom-bar markers, sun border."""
import re
MAP = {"#2b2f7d":"#9a3a07","#32347d":"#8c3406","#2a3d92":"#b8500d","#3a56b8":"#d9711a","#1f2466":"#6e2905","#262c78":"#8a3306",
"#232768":"#6a2804","#33479f":"#c8600f","#2a2f6b":"#6e2905","#4a4f86":"#8c5a3c","#cdd5ee":"#f3dcc4","#c9d3ec":"#f3dcc4","#eef2fc":"#fff6ec",
"#f8f9fe":"#fffaf3","#eef1fb":"#fdf1e4","#f1f3fb":"#fdf3e8","#f7f8fd":"#fffaf2","#dfe5ff":"#ffe6cc","#b6bfe0":"#e3c3a3","#8a93c9":"#d29a6c",
"#c9c2e6":"#f0d6bd","#e8eefc":"#fdeedd","#eef1f8":"#fdf3e8","#4a5070":"#6e4a36","#1f6b3a":"#0e6a86"}
def recolor(s):
    for a, b in MAP.items(): s = re.sub(a, b, s, flags=re.I)
    s = s.replace("rgba(43,47,125", "rgba(154,58,7").replace("rgba(42,61,146", "rgba(184,80,13")
    return s
CSS = '''<style>
.hd{background:linear-gradient(90deg,#fff3e0,#ffe7c7) !important;border:.3mm solid #e9b36a !important;border-left:3.2mm solid #b8500d !important;
 border-bottom:1.1mm solid #b8500d !important;border-radius:1mm !important;box-shadow:none !important}
.hd .m1{color:#9a3a07 !important}.hd .m2{color:#6e2905 !important}.hd .m3{color:#8c5a3c !important}
.wd{background:linear-gradient(180deg,#c8600f,#8c3406) !important;border-radius:4.5mm !important;box-shadow:inset 0 0 0 .45mm rgba(255,210,74,.7)}
.wd.sun{background:linear-gradient(180deg,#d32f2f,#9e1515) !important}
.wd b{color:#fff}.wd span{color:#ffe08a !important}.wt i{color:#ffe08a !important}
.cell{border-radius:0 !important}
.cell.fes{box-shadow:inset 0 -1.1mm 0 #e2a900 !important}.cell.hol{box-shadow:inset 0 -1.1mm 0 #e01b22 !important}.cell.eka{box-shadow:inset 0 -1.1mm 0 #2f8f57 !important}
.cell.fes .dt,.cell.hol .dt,.cell.eka .dt{bottom:1.8mm}
.key{border-left-color:#9a3a07 !important}
.dn{color:#7a2e05}.dn.red{color:#d81b22}
</style></head>'''
def theme(html):
    html = recolor(html).replace("</head>", CSS, 1)
    sun = ('M0 -1.3 A1.3 1.3 0 1 1 0 1.3 A1.3 1.3 0 1 1 0 -1.3Z M0 -2.8 L0 -1.9 M0 2.8 L0 1.9 M-2.8 0 L-1.9 0 M2.8 0 L1.9 0 '
           'M-2 -2 L-1.35 -1.35 M2 2 L1.35 1.35 M-2 2 L-1.35 1.35 M2 -2 L1.35 -1.35')
    html = html.replace('M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z', sun)
    return html
