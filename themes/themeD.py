"""Design D – 'Peacock Teal': deep teal + gold, tab headers, corner-fold markers, peacock-eye border."""
import re
MAP = {"#2b2f7d":"#0b5563","#32347d":"#0a4f5c","#2a3d92":"#0e6b7a","#3a56b8":"#15899a","#1f2466":"#073f49","#262c78":"#094a56",
"#232768":"#063a43","#33479f":"#127a8a","#2a2f6b":"#08434e","#4a4f86":"#3f6a72","#cdd5ee":"#cde6ea","#c9d3ec":"#cde6ea","#eef2fc":"#eef8f9",
"#f8f9fe":"#f7fcfc","#eef1fb":"#ecf6f7","#f1f3fb":"#eef7f8","#f7f8fd":"#f6fbfb","#dfe5ff":"#d8f0f3","#b6bfe0":"#b5d8dd","#8a93c9":"#86bcc4",
"#c9c2e6":"#c6e2e6","#e8eefc":"#e6f4f6","#eef1f8":"#eef7f8","#4a5070":"#3f5c62",
"#e6f5ea":"#f1eafc","#5fb67a":"#8b6cc9","#13703a":"#5b3aa0"}
def recolor(s):
    for a, b in MAP.items(): s = re.sub(a, b, s, flags=re.I)
    s = s.replace("rgba(43,47,125", "rgba(11,85,99").replace("rgba(42,61,146", "rgba(14,107,122")
    return s
CSS = '''<style>
.hd{border-radius:6mm 6mm 1mm 1mm !important;border-bottom:1.2mm solid #e9ad12 !important;background:linear-gradient(180deg,#127a8a,#0b5563 60%,#073f49) !important;
 box-shadow:inset 0 0 0 .4mm rgba(255,210,74,.55)}
.wd{background:linear-gradient(180deg,#0e6b7a,#073f49) !important;border-bottom:1.4mm solid #e9ad12;border-radius:1.6mm 1.6mm .6mm .6mm !important}
.wd.sun{background:linear-gradient(180deg,#e0301e,#a8170f) !important;border-bottom-color:#ffd24a}
.wd b{color:#fff}.wd span{color:#ffd24a !important}.wt i{color:#ffd24a !important}
.cell{border-radius:0 !important;position:absolute}
.cell.fes,.cell.hol,.cell.eka{border-color:#cde6ea !important}
.cell.fes::after,.cell.hol::after,.cell.eka::after{content:"";position:absolute;right:0;top:0;width:0;height:0;border-style:solid;border-width:0 4.2mm 4.2mm 0}
.cell.fes::after{border-color:transparent #e2a900 transparent transparent}
.cell.hol::after{border-color:transparent #e01b22 transparent transparent}
.cell.eka::after{border-color:transparent #8b6cc9 transparent transparent}
.cell .fe{right:3.4mm !important}
.key{border-left-color:#0b5563 !important}
.dn{color:#0b5563}.dn.red{color:#d81b22}
</style></head>'''
def theme(html):
    html = recolor(html).replace("</head>", CSS, 1)
    eye = ('M0 -2.7 C1.6 -1.6 1.6 1.6 0 2.7 C-1.6 1.6 -1.6 -1.6 0 -2.7Z M0 -1.1 A1.1 1.1 0 1 1 0 1.1 A1.1 1.1 0 1 1 0 -1.1Z')
    html = html.replace('M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z', eye)
    return html
