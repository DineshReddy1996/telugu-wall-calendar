"""Design F – 'Royal Purple': rich purple + gold, chamfered framed headers, dot markers, star border."""
import re
MAP = {"#2b2f7d":"#4a1d6e","#32347d":"#431a64","#2a3d92":"#5b2a86","#3a56b8":"#7a43aa","#1f2466":"#341350","#262c78":"#3f185d",
"#232768":"#2f1148","#33479f":"#6a3598","#2a2f6b":"#3a1656","#4a4f86":"#6a4f80","#cdd5ee":"#e2d6ee","#c9d3ec":"#e2d6ee","#eef2fc":"#f6f1fb",
"#f8f9fe":"#fbf8fd","#eef1fb":"#f4eefa","#f1f3fb":"#f5f0fa","#f7f8fd":"#faf7fc","#dfe5ff":"#ecdff8","#b6bfe0":"#cdb8df","#8a93c9":"#a98ac4",
"#c9c2e6":"#ddd0ea","#e8eefc":"#f2eafa","#eef1f8":"#f5f0fa","#4a5070":"#5e4a70","#1f6b3a":"#0e6a86"}
def recolor(s):
    for a, b in MAP.items(): s = re.sub(a, b, s, flags=re.I)
    s = s.replace("rgba(43,47,125", "rgba(74,29,110").replace("rgba(42,61,146", "rgba(91,42,134")
    return s
CSS = '''<style>
.hd{border-radius:0 !important;border-bottom:none !important;clip-path:polygon(3mm 0,calc(100% - 3mm) 0,100% 3mm,100% calc(100% - 3mm),calc(100% - 3mm) 100%,3mm 100%,0 calc(100% - 3mm),0 3mm);
 background:linear-gradient(180deg,#6a3598,#4a1d6e 55%,#341350) !important;box-shadow:inset 0 0 0 .55mm #e9ad12,inset 0 0 0 1.1mm #4a1d6e,inset 0 0 0 1.35mm rgba(255,210,74,.7)}
.wd{background:linear-gradient(180deg,#5b2a86,#341350) !important;border-radius:1.2mm !important;box-shadow:inset 1.1mm 0 0 #e9ad12,inset -1.1mm 0 0 #e9ad12}
.wd.sun{background:linear-gradient(180deg,#d32f2f,#9e1515) !important}
.wd b{color:#fff}.wd span{color:#ffd24a !important}.wt i{color:#ffd24a !important}
.cell{border-radius:0 !important;border-color:#cdbde3 !important}
.cell.fes{background:linear-gradient(180deg,#fff3d1,#fffcf3) !important}
.cell.hol{background:linear-gradient(180deg,#fde2e2,#fff7f7) !important}
.cell.eka{background:linear-gradient(180deg,#dff2e6,#f7fcf9) !important}
.emp{border-color:#cdbde3 !important;background:#f6f1fb !important}
.emp span{color:#bba5d3 !important}
.key{border-left-color:#4a1d6e !important}
.dn{color:#4a1d6e}.dn.red{color:#d81b22}
</style></head>'''
def theme(html):
    html = recolor(html).replace("</head>", CSS, 1)
    star = 'M0 -2.8 L.8 -.8 L2.8 0 L.8 .8 L0 2.8 L-.8 .8 L-2.8 0 L-.8 -.8Z'
    html = html.replace('M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z', star)
    return html
