"""Design C – 'Maroon Temple': deep maroon + gold, ribbon headers, left-accent date cards, lotus border."""
import re
MAP = {"#2b2f7d":"#6b1426","#32347d":"#5e1222","#2a3d92":"#7d1a2f","#3a56b8":"#a1293f","#1f2466":"#4e0d1b","#262c78":"#5a1020",
"#232768":"#470b18","#33479f":"#8a2236","#2a2f6b":"#55101f","#4a4f86":"#7a4450","#cdd5ee":"#ecd3d8","#c9d3ec":"#ecd3d8","#eef2fc":"#fbf1f2",
"#f8f9fe":"#fdf8f8","#eef1fb":"#f9eeef","#f1f3fb":"#f8eef0","#f7f8fd":"#fcf7f5","#dfe5ff":"#f6dfe3","#b6bfe0":"#dcb9c0","#8a93c9":"#c48f99",
"#c9c2e6":"#e6c9cf","#e8eefc":"#f8eaec","#eef1f8":"#f9f0f1","#4a5070":"#6b4a52",
"#1f6b3a":"#0e6a86"}
def recolor(s):
    for a, b in MAP.items(): s = re.sub(a, b, s, flags=re.I)
    s = s.replace("rgba(43,47,125", "rgba(107,20,38").replace("rgba(42,61,146", "rgba(125,26,47")
    return s
CSS = '''<style>
.hd{border-radius:1.2mm !important;border-bottom:none !important;padding:0 7mm !important;
 clip-path:polygon(0 0,100% 0,calc(100% - 3.2mm) 50%,100% 100%,0 100%,3.2mm 50%);
 background:linear-gradient(180deg,#8a2236,#6b1426 55%,#4e0d1b) !important;box-shadow:inset 0 .9mm 0 #e9ad12,inset 0 -.9mm 0 #e9ad12}
.wd{background:linear-gradient(180deg,#7d1a2f,#5e1222) !important;border-top:1.4mm solid #e9ad12;border-radius:.6mm .6mm 1.6mm 1.6mm !important}
.wd.sun{background:linear-gradient(180deg,#e2401f,#b51c12) !important;border-top-color:#ffd24a}
.wd b{color:#fff}.wd span{color:#ffd24a !important}.wt i{color:#ffd24a !important}
.cell{border-radius:0 !important}
.cell.fes{box-shadow:inset 1.3mm 0 0 #e2a900 !important;padding-left:2.6mm !important}.cell.hol{box-shadow:inset 1.3mm 0 0 #e01b22 !important;padding-left:2.6mm !important}.cell.eka{box-shadow:inset 1.3mm 0 0 #2f8f57 !important;padding-left:2.6mm !important}.cell.fes .dt,.cell.hol .dt,.cell.eka .dt{left:2.7mm}
.key{border-left-color:#6b1426 !important}
.dn{color:#6b1426}.dn.red{color:#d81b22}
</style></head>'''
def theme(html):
    html = recolor(html).replace("</head>", CSS, 1)
    lotus = ('M0 -2.6 C1.1 -1.4 1.1 -.4 0 .2 C-1.1 -.4 -1.1 -1.4 0 -2.6Z M0 2.6 C1.1 1.4 1.1 .4 0 -.2 C-1.1 .4 -1.1 1.4 0 2.6Z '
             'M-2.6 0 C-1.4 1.1 -.4 1.1 .2 0 C-.4 -1.1 -1.4 -1.1 -2.6 0Z M2.6 0 C1.4 1.1 .4 1.1 -.2 0 C.4 -1.1 1.4 -1.1 2.6 0Z')
    html = html.replace('M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z', lotus)
    return html
