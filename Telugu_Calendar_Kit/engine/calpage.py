import base64, sys, datetime, os, pikepdf
from pikepdf import Pdf, Page
from playwright.sync_api import sync_playwright
import tempfile
_HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.gettempdir()
DATA_DIR = 'data'   # set by build_calendar.py to data/<year>
YEAR = 2027          # set by build_calendar.py

FONTS = "".join(
    f"@font-face{{font-family:'NST';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(os.path.join(_HERE,'fonts',f'{p}-{w}.woff2'),'rb').read()).decode()}) format('woff2');unicode-range:{ur};}}"
    for w in (400,600,700) for p,ur in (("st","U+0C00-0C7F,U+200C-200D,U+1CDA,U+25CC"),("sl","U+0000-00FF,U+2000-206F,U+20AC,U+2212")))

TR = {"Navami":"నవమి","Dasami":"దశమి","Ekadasi":"ఏకాదశి","Dwadasi":"ద్వాదశి","Trayodasi":"త్రయోదశి","Chaturdasi":"చతుర్దశి",
"Amavasya":"అమావాస్య","Padyami":"పాడ్యమి","Vidiya":"విదియ","Tadiya":"తదియ","Chavithi":"చవితి","Panchami":"పంచమి","Shashthi":"షష్ఠి",
"Saptami":"సప్తమి","Ashtami":"అష్టమి","Pournami":"పౌర్ణమి","Chitta":"చిత్త","Swati":"స్వాతి","Vishakha":"విశాఖ","Anuradha":"అనూరాధ",
"Jyeshtha":"జ్యేష్ఠ","Moola":"మూల","Purvashadha":"పూర్వాషాఢ","Uttarashadha":"ఉత్తరాషాఢ","Shravanam":"శ్రవణం","Dhanishta":"ధనిష్ఠ",
"Shatabhisham":"శతభిషం","Purvabhadra":"పూర్వాభాద్ర","Uttarabhadra":"ఉత్తరాభాద్ర","Revati":"రేవతి","Ashwini":"అశ్విని","Bharani":"భరణి",
"Krittika":"కృత్తిక","Rohini":"రోహిణి","Mrigashira":"మృగశిర","Ardra":"ఆర్ద్ర","Punarvasu":"పునర్వసు","Pushyami":"పుష్యమి","Magha":"మఖ",
"Pubba":"పుబ్బ","Uttara":"ఉత్తర","Hasta":"హస్త","Aslesha":"ఆశ్లేష","Purvaphalguni":"పుబ్బ","Uttaraphalguni":"ఉత్తర"}
TEL_MON = ["జనవరి","ఫిబ్రవరి","మార్చి","ఏప్రిల్","మే","జూన్","జూలై","ఆగస్టు","సెప్టెంబర్","అక్టోబర్","నవంబర్","డిసెంబర్"]
ENG_MON = ["JANUARY","FEBRUARY","MARCH","APRIL","MAY","JUNE","JULY","AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]
WD = [("ఆది","SUN"),("సోమ","MON"),("మంగళ","TUE"),("బుధ","WED"),("గురు","THU"),("శుక్ర","FRI"),("శని","SAT")]

def tr(s):
    n, t = [x.strip() for x in s.split(",",1)]
    return TR.get(n, n), t.replace(". ", ".")

def load(m):
    out = {}
    for ln in open(os.path.join(DATA_DIR, f"m{m:02d}.txt"), encoding="utf-8"):
        p = [x.strip() for x in ln.split("|")]
        if len(p) < 6: continue
        d = int(p[0]); tl = [tr(x) for x in p[1].split(";")]; nl = [tr(x) for x in p[2].split(";")]; ti, na = tl[0], nl[0]
        dur = [x.strip().replace(" – ","–") for x in p[4].split("·")]
        out[d] = dict(ti=ti, na=na, ti2=(tl[1] if len(tl) > 1 else None), na2=(nl[1] if len(nl) > 1 else None), ra=p[3].replace(" – ","–"), du=dur, fe=("" if p[5] in "-—" else p[5]))
    for ln in open(os.path.join(DATA_DIR, f"s{m:02d}.txt"), encoding="utf-8"):
        p = [x.strip() for x in ln.split("|")]
        if len(p) < 4: continue
        out[int(p[0])].update(sr=p[1], ss=p[2], ya=p[3].replace(" – ","–"))
    return out

def upto(t):
    return t if t == "రోజంతా" else t + " వరకు"

def month_html(y, m, info, X0, colw, gap, Y0, rowh, VJ):
    data = load(m)
    first = datetime.date(y, m, 1); off = (first.weekday()+1) % 7  # Sun=0
    nd = (datetime.date(y + (m==12), m % 12 + 1, 1) - first).days
    cells = {}
    for d in range(1, nd+1):
        c, r = divmod(d-1+off, 7)
        if c == 5: c = 0  # wrap into first column
        cells[(c, r)] = d
    h = []
    for (c, r), d in cells.items():
        e = data[d]; x = X0 + c*(colw+gap); yy = Y0 + r*(rowh+gap)
        hol = d in info.get("hol", []); red = hol or r == 0
        cls = "cell" + (" dense" if (e.get("ti2") or e.get("na2")) else "") + (" hol" if hol else (" eka" if "ఏకాదశి" in e["fe"] else (" fes" if e["fe"] else "")))
        moon = ""
        if e["ti"][0] == "పౌర్ణమి" or "పౌర్ణమి" in e["fe"]: moon = '<i class="mn full"></i>'
        if e["ti"][0] == "అమావాస్య": moon = '<i class="mn new"></i>'
        vj = VJ.get((y, m, d), [])
        va = '<div class="dl va"><b>వ</b>' + ", ".join(f'<span class="nw">{v}</span>' for v in vj) + '</div>'  if vj else '<div class="dl va"><b>వ</b>వర్జ్యం లేదు</div>' 
        h.append(f'''<div class="{cls}" style="left:{x:.2f}mm;top:{yy:.2f}mm;width:{colw:.2f}mm;height:{rowh:.2f}mm">
<div class="dn{' red' if red else ''}">{d}</div>
<div class="fe{' fm' if moon else ''}">{moon}<span>{e["fe"]}</span></div>
<div class="dt"><div class="dl"><b>తి</b>{e["ti"][0]}, <span class="nw">{upto(e["ti"][1])}</span></div>{('<div class="dl"><b></b>' + e["ti2"][0] + ', <span class="nw">' + upto(e["ti2"][1]) + '</span></div>') if e.get("ti2") else ""}<div class="dl"><b>న</b>{e["na"][0]}, <span class="nw">{upto(e["na"][1])}</span></div>{('<div class="dl"><b></b>' + e["na2"][0] + ', <span class="nw">' + upto(e["na2"][1]) + '</span></div>') if e.get("na2") else ""}
{va}</div></div>''')
    # empty cells -> key-days box (largest vertical run) and decor cells
    empt = [(c, r) for c in range(5) for r in range(7) if (c, r) not in cells]
    cols = {}
    for c, r in empt: cols.setdefault(c, []).append(r)
    best = max(cols.items(), key=lambda kv: len(kv[1]))
    for c, rs in cols.items():
        x = X0 + c*(colw+gap)
        if c == best[0] and len(rs) >= 3:
            r0, r1 = min(rs), max(rs)
            yy = Y0 + r0*(rowh+gap); hh = (r1-r0+1)*(rowh+gap)-gap
            items = "".join(f'<div class="ki"><b{" class=hl" if d in info.get("hol", []) else ""}>{d}</b><span>{nm}</span></div>' for d, nm in info["fest"])
            h.append(f'<div class="key" data-rh="{rowh+gap:.3f}" data-n="{r1-r0+1}" style="left:{x:.2f}mm;top:{yy:.2f}mm;width:{colw:.2f}mm;height:{hh:.2f}mm"><div class="kh">పండుగలు</div>{items}</div>')
            for r in rs:
                tmv = info.get("tm", "").split(" · ")
                kmh = "<br>".join(tmv)
                orn = '<svg class="ko" viewBox="0 0 30 6" width="16mm" height="3.2mm"><path d="M1 3 H11 M19 3 H29" stroke="#e9ad12" stroke-width=".6"/><path d="M15 .4 L17.6 3 L15 5.6 L12.4 3Z" fill="#e9ad12"/><circle cx="15" cy="3" r=".9" fill="#fff"/><circle cx="10.2" cy="3" r=".7" fill="#e9ad12"/><circle cx="19.8" cy="3" r=".7" fill="#e9ad12"/></svg>'
                h.append(f'<div class="emp kemp" data-k="{r-r0}" style="display:none;left:{x:.2f}mm;top:{Y0 + r*(rowh+gap):.2f}mm;width:{colw:.2f}mm;height:{rowh:.2f}mm"><div class="kf">{orn}<b class="kt">{TEL_MON[m-1]}</b><span class="ke">{ENG_MON[m-1]}<br><em>{y}</em></span><i class="kd"></i><span class="km">{kmh}</span>{orn.replace('class="ko"','class="ko kb"')}</div></div>')
        else:
            for r in rs:
                yy = Y0 + r*(rowh+gap)
                h.append(f'<div class="emp" style="left:{x:.2f}mm;top:{yy:.2f}mm;width:{colw:.2f}mm;height:{rowh:.2f}mm"><span>{TEL_MON[m-1]}<br>{y}</span></div>')
    return "".join(h)

CSS = FONTS + '''
@page{size:290mm 440mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{width:290mm;height:440mm;position:relative;font-family:NST,sans-serif;color:#1f2466;overflow:hidden;
 background:radial-gradient(ellipse at 50% 40%,#33479f,#2a3d92 45%,#232768)}
.bd{position:absolute;left:0;top:0}.wd{clip-path:inset(.5mm .7mm round 1.4mm)}.key{clip-path:inset(.5mm .6mm round 1.2mm)}
.panel{position:absolute;left:14.75mm;top:20.05mm;width:260.5mm;height:419.95mm;background:#f7f8fd;box-shadow:none}
.hd{position:absolute;height:17mm;border-radius:2mm;background:linear-gradient(90deg,#2b2f7d,#2a3d92 60%,#3a56b8);color:#fff;
 display:flex;align-items:center;justify-content:space-between;padding:0 4mm;border-bottom:.9mm solid #f2b705}
.hd .m1{font-size:22pt;font-weight:700;line-height:1;color:#ffd24a}
.hd .m2{font-size:12pt;font-weight:700;letter-spacing:.6mm;line-height:1.1;text-align:right}
.hd .m3{font-size:8pt;font-weight:600;color:#dfe5ff;text-align:right;margin-top:.6mm}
.yr{position:absolute;height:17mm;border-radius:2mm;background:linear-gradient(180deg,#e01b22,#b8141a);color:#fff;display:flex;flex-direction:column;
 align-items:center;justify-content:center;border-bottom:.9mm solid #f2b705}
.yr.bdg{background:none !important;border:none !important;box-shadow:none !important}.yr b{font-size:22pt;line-height:1;font-family:sans-serif;font-weight:900}.yr span{font-size:5.4pt;font-weight:700;color:#ffd24a;text-align:center;line-height:1.15;margin-top:.5mm}
.wd{position:absolute;border-radius:1.4mm;background:linear-gradient(180deg,#2a3d92,#2b2f7d);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}
.wd.sun{background:linear-gradient(180deg,#e01b22,#b8141a)}
.wd{justify-content:flex-start;padding-top:1.8mm}.wd b{font-size:16.5pt;line-height:.98}.wd span{font-size:11.5pt;font-weight:800;color:#ffd24a;letter-spacing:.3mm;font-family:sans-serif;line-height:1;margin-top:.4mm}.wt{margin-top:.6mm;width:100%;padding:0 1.2mm 0 1.5mm;padding-top:.6mm}.wt div{font-size:7pt;font-weight:600;line-height:1.2;white-space:nowrap;color:#fff;letter-spacing:-.05mm}.wt div.dc{margin-top:-.75mm}.wt i{font-style:normal;display:inline-block;width:7.3mm;color:#ffd24a;font-weight:700}
.cell{position:absolute;background:#fff;border:.13mm solid #cdd5ee;border-radius:0;padding:.8mm 1.4mm;overflow:hidden}
.cell.eka{background:#e6f5ea;border:.45mm solid #5fb67a}.cell.eka .fe{color:#13703a}.cell.fes{background:#fffaea;border-color:#f2d27a}.cell.hol{background:#fdecec;border-color:#f3a5a8}
.dn{font-size:26pt;font-weight:700;line-height:.95;color:#2b2f7d;font-family:sans-serif;letter-spacing:-.3mm}.dn.red{color:#e01b22}
.fe.fm{flex-direction:column;gap:.5mm}.mn{flex:none;width:3.6mm;height:3.6mm;border-radius:50%;display:block}
.mn.full{background:radial-gradient(circle at 35% 35%,#fff6c8,#f2b705);box-shadow:0 0 0 .25mm #d49a00}
.mn.new{background:#1f2466;box-shadow:0 0 0 .25mm #8a93c9}
.fe{position:absolute;left:12.2mm;right:1.1mm;top:.9mm;height:10mm;display:flex;align-items:center;justify-content:center;gap:.7mm;text-align:center;
 font-size:7.4pt;font-weight:700;color:#e01b22;line-height:1.28}
.dt{position:absolute;left:1.5mm;right:1.1mm;bottom:1.3mm}.dl.tn{font-weight:700;color:#1f2466}.dl.tt{color:#4a4f86}.dl.va{color:#1f6b3a}.cell.dense .dl{line-height:1.18}.nw{white-space:nowrap}.dl.va b{color:#1f6b3a}
.dl{font-size:6.9pt;letter-spacing:-.05mm;font-weight:600;line-height:1.28;white-space:nowrap;color:#2a2f6b}
.dl{position:relative;padding-left:3.3mm}.dl b{position:absolute;left:0;top:0;color:#e01b22;font-weight:700}.dl b.w{width:6.4mm}.dl.sn b:not(.w){width:auto}.dl.ind{padding-left:6.4mm}.dl.sn{color:#6a5200}.dl.sn b{color:#b07a00}
.key{position:absolute;background:#fff6dc;border:.3mm solid #f2b705;border-left:1.3mm solid #2a3d92;border-radius:1.4mm;padding:2.2mm 1.6mm 2mm 1.8mm}
.kh{font-size:9.5pt;font-weight:700;color:#e01b22;line-height:1.15;text-align:center;margin-bottom:2mm;padding-bottom:1.4mm;border-bottom:.3mm solid #f2b705}
.ki{display:flex;align-items:baseline;gap:.9mm;font-size:6.9pt;font-weight:600;line-height:1.3;color:#2b2f7d;margin-bottom:1.15mm}.ki b{flex:none;width:3.4mm;text-align:right;color:#2a3d92;font-weight:700;font-family:sans-serif;font-size:1em;line-height:inherit}.ki b.hl{color:#e01b22}
.emp{position:absolute;border-radius:0;border:.13mm solid #cdd5ee;background:#f1f3fb;display:flex;align-items:center;justify-content:center;text-align:center}
.emp.kemp{background:linear-gradient(180deg,#ffffff,#eef1fb) !important;border:.3mm solid #c9d3ec !important;border-left:1.3mm solid #2a3d92 !important;border-radius:1.4mm !important;clip-path:inset(.5mm .6mm round 1.2mm);box-shadow:none !important}
.emp.kemp::before,.emp.kemp::after{display:none !important}
.kf{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.6mm;text-align:center;padding:2mm 1.4mm;width:100%}
.kf .kt{font-size:15pt;font-weight:700;color:#2a3d92;line-height:1.15}
.kf .ke{font-family:sans-serif;font-size:5.8pt;font-weight:700;letter-spacing:.3mm;white-space:nowrap;line-height:1.5 !important;color:#b07d00;line-height:1}
.kf .ke em{font-style:normal;font-size:8pt;letter-spacing:.5mm;color:#2a3d92}
.kf .kd{display:block;width:16mm;height:.35mm;background:linear-gradient(90deg,rgba(233,173,18,0),#e9ad12,rgba(233,173,18,0))}
.kf .km{font-size:6.4pt;font-weight:600;color:#4a5070;line-height:1.45}
.emp span{font-size:7pt;font-weight:700;color:#b6bfe0;line-height:1.2}
.lg{position:absolute;height:4.6mm;display:flex;align-items:center;justify-content:center;gap:2.6mm;font-size:5.8pt;white-space:nowrap;font-weight:600;color:#2b2f7d;
 background:#eef1fb;border-radius:1.2mm}
.lg b{color:#e01b22}
'''


def border_svg():
    W, H = 290, 440
    g = "#f2b705"
    def corner():
        petals = "".join(f'<ellipse cx="0" cy="-5.2" rx="1.5" ry="3.4" transform="rotate({a})" fill="none" stroke="{g}" stroke-width=".35"/>' for a in range(0, 360, 45))
        return (f'<circle r="9.4" fill="#262c78" stroke="{g}" stroke-width=".5"/><circle r="2" fill="{g}"/><circle r="8.6" fill="none" stroke="{g}" stroke-width=".3"/>{petals}'
                f'<path d="M10.5 0 H20 M0 10.5 V20" stroke="{g}" stroke-width=".45"/>'
                f'<path d="M20 0 l1.6 -1.6 l1.6 1.6 l-1.6 1.6z M0 20 l-1.6 1.6 l1.6 1.6 l1.6 -1.6z" fill="{g}"/>'
                f'<path d="M6.1 6.1 q4 -1 6 -6.1 M6.1 6.1 q-1 4 -6.1 6" fill="none" stroke="{g}" stroke-width=".3"/>')
    cs = ""
    for x, y, sx, sy in [(7.4, 5.0, 1, 1), (W-7.4, 5.0, -1, 1), (7.4, H-5.0, 1, -1), (W-7.4, H-5.0, -1, -1)]:
        cs += f'<g transform="translate({x} {y}) scale({sx*.5} {sy*.5})">{corner()}</g>'
    # side chains of small lotus-diamond motifs
    SB = 437.8; TP = 20.05; CX = 8.45
    chain = ""
    n = 52; stp = (SB - TP - 3) / n; y = TP + 3 + stp / 2
    while y < SB - 3:
        for x in (CX, W - CX):
            chain += (f'<g transform="translate({x} {y:.2f})"><path d="M0 -2.5 L1.45 0 L0 2.5 L-1.45 0Z" fill="none" stroke="{g}" stroke-width=".3"/>'
                      f'<circle r=".55" fill="{g}"/></g>')
            if y + stp/2 < SB - 1.2: chain += f'<circle cx="{x}" cy="{y + stp/2:.2f}" r=".3" fill="{g}" opacity=".7"/>'
        y += stp
    lines = ""
    for s in (1, -1):
        X = (lambda v: v) if s == 1 else (lambda v: W - v)
        lines += (f'<line x1="{X(2.2)}" y1="{TP-.35}" x2="{X(2.2)}" y2="{SB}" stroke="{g}" stroke-width=".6"/>'
                  f'<line x1="{X(3.7)}" y1="{TP+1.2}" x2="{X(3.7)}" y2="{SB}" stroke="{g}" stroke-width=".2"/>'
                  f'<line x1="{X(13.2)}" y1="{TP+1.2}" x2="{X(13.2)}" y2="{SB}" stroke="{g}" stroke-width=".2"/>'
                  f'<line x1="{X(14.45)}" y1="{TP-.7}" x2="{X(14.45)}" y2="{SB}" stroke="{g}" stroke-width=".6"/>'
                  f'<line x1="{min(X(1.9),X(14.75))}" y1="{TP-.35}" x2="{max(X(1.9),X(14.75))}" y2="{TP-.35}" stroke="{g}" stroke-width=".7"/>'
                  f'<line x1="{min(X(3.7),X(13.2))}" y1="{TP+1.2}" x2="{max(X(3.7),X(13.2))}" y2="{TP+1.2}" stroke="{g}" stroke-width=".2"/>')
    # top border: single gold line across the top, joining the side borders
    yb = TP - .35
    pass
    mid = ""
    for yy in (6.1, H - 6.1):
        mid += (f'<g transform="translate({W/2} {yy})"><rect x="-2.4" y="-2.4" width="4.8" height="4.8" transform="rotate(45)" fill="#262c78" stroke="{g}" stroke-width=".4"/>'
                f'<circle r=".9" fill="{g}"/><path d="M-4 0 H-14 M4 0 H14" stroke="{g}" stroke-width=".3"/>'
                f'<circle cx="-15.2" r=".6" fill="{g}"/><circle cx="15.2" r=".6" fill="{g}"/></g>')
    cs = mid + cs
    return f'<svg class="bd" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><defs><linearGradient id="sg"><stop offset="0" stop-color="#32347d"/><stop offset=".5" stop-color="#2a3d92"/><stop offset="1" stop-color="#32347d"/></linearGradient></defs>{lines}{chain}</svg>'


def year_badge(w, h):
    cx, cy = w/2, h/2
    g = "#f2b705"
    # notched plaque path
    n = 2.2; x0, y0, x1, y1 = .6, .9, w-.6, h-.9
    def plaque(x0, y0, x1, y1, n):
        return (f"M{x0+n} {y0} H{x1-n} L{x1} {y0+n} V{y1-n} L{x1-n} {y1} H{x0+n} L{x0} {y1-n} V{y0+n}Z")
    dots = "".join(f'<circle cx="{cx+s*k*2.1:.2f}" cy="{y:.2f}" r=".32" fill="#ffe08a"/>' for y in (2.75, h-2.75) for s in (1,-1) for k in (1,2,3,4))
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".5" stop-color="#f2b705"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<linearGradient id="rB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3262d"/><stop offset="1" stop-color="#9c0f15"/></linearGradient>'
            '<linearGradient id="tB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8d2"/><stop offset=".5" stop-color="#ffd24a"/><stop offset=".55" stop-color="#e9a514"/><stop offset="1" stop-color="#ffe680"/></linearGradient>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy=".5" stdDeviation=".55" flood-color="#1f2466" flood-opacity=".35"/></filter></defs>'
            f'<path d="{plaque(x0,y0,x1,y1,n)}" fill="url(#gB)" filter="url(#sh)"/>'
            f'<path d="{plaque(x0+.9,y0+.9,x1-.9,y1-.9,n-.4)}" fill="url(#rB)"/>'
            f'<path d="{plaque(x0+1.6,y0+1.6,x1-1.6,y1-1.6,n-.7)}" fill="none" stroke="#ffd24a" stroke-width=".18" stroke-dasharray=".6 .45"/>'
            f'<text x="{cx}" y="{cy+3.05}" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="9" letter-spacing=".25" fill="#5c0a0d" opacity=".55" transform="translate(.25 .35)">{YEAR}</text>'
            f'<text x="{cx}" y="{cy+3.05}" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="9" letter-spacing=".25" fill="url(#tB)" stroke="#7a4a00" stroke-width=".12">{YEAR}</text>'
            '</svg>')


def year_badge_oval(w, h):
    import math
    cx, cy = w/2, h/2
    rx, ry = w/2-1.6, h/2-1.0
    sc = ""
    for k in range(26):
        a = 2*math.pi*k/26
        sc += f'<circle cx="{cx+rx*math.cos(a):.2f}" cy="{cy+ry*math.sin(a):.2f}" r="1.05" fill="url(#gO)" stroke="#8a5a00" stroke-width=".12"/>'
    top = (f'<path d="M{cx-4:.2f} 1.4 Q{cx:.2f} -1.2 {cx+4:.2f} 1.4 Q{cx:.2f} .2 {cx-4:.2f} 1.4Z" fill="url(#gO)"/>'
           f'<circle cx="{cx:.2f}" cy=".9" r=".7" fill="#e01b22" stroke="#ffd24a" stroke-width=".2"/>'
           f'<path d="M{cx-4:.2f} {h-1.4:.2f} Q{cx:.2f} {h+1.2:.2f} {cx+4:.2f} {h-1.4:.2f} Q{cx:.2f} {h-.2:.2f} {cx-4:.2f} {h-1.4:.2f}Z" fill="url(#gO)"/>')
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".45" stop-color="#f2b705"/><stop offset="1" stop-color="#b37400"/></linearGradient>'
            '<radialGradient id="rO" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#f0353b"/><stop offset=".7" stop-color="#c8141b"/><stop offset="1" stop-color="#8f0b10"/></radialGradient>'
            '<linearGradient id="sO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".48" stop-color="#e8ecf4"/><stop offset=".52" stop-color="#9aa3b5"/><stop offset="1" stop-color="#f4f6fa"/></linearGradient></defs>'
            f'{sc}<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#gO)"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx-1.1}" ry="{ry-1.0}" fill="url(#rO)" stroke="#ffe27a" stroke-width=".3"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx-1.9}" ry="{ry-1.8}" fill="none" stroke="#ffd24a" stroke-width=".15" stroke-dasharray=".5 .4"/>'
            f'{top}'
            f'<text x="{cx}" y="{cy+2.75}" text-anchor="middle" font-family="Georgia,serif" font-weight="900" font-style="italic" font-size="8.6" fill="url(#sO)" stroke="#5a5f6e" stroke-width=".22" paint-order="stroke">{YEAR}</text>'
            '</svg>')

def year_badge_ribbon(w, h):
    cx, cy = w/2, h/2
    m = "#6b1426"
    tails = (f'<path d="M0.2 {cy-3.6} L4.2 {cy-3.6} L4.2 {cy+3.6} L0.2 {cy+3.6} L1.8 {cy}Z" fill="{m}"/>'
             f'<path d="M{w-0.2} {cy-3.6} L{w-4.2} {cy-3.6} L{w-4.2} {cy+3.6} L{w-0.2} {cy+3.6} L{w-1.8} {cy}Z" fill="{m}"/>')
    rx = cy - 1.0
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<linearGradient id="iR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf4"/><stop offset="1" stop-color="#f6e8c6"/></linearGradient>'
            '<filter id="shR" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#4e0d1b" flood-opacity=".35"/></filter></defs>'
            f'{tails}<rect x="3.2" y="1.0" width="{w-6.4}" height="{h-2.0}" rx="{rx}" fill="url(#gR)" filter="url(#shR)"/>'
            f'<rect x="4.1" y="1.9" width="{w-8.2}" height="{h-3.8}" rx="{rx-.9}" fill="url(#iR)"/>'
            f'<rect x="4.8" y="2.6" width="{w-9.6}" height="{h-5.2}" rx="{rx-1.6}" fill="none" stroke="{m}" stroke-width=".22"/>'
            f'<text x="{cx}" y="{cy+2.9}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="8.6" letter-spacing=".3" fill="{m}">{YEAR}</text>'
            '</svg>')

def year_badge_seal(w, h):
    cx, cy = w/2, h/2
    import math
    r = cy - .3
    pts = " ".join(f"{cx+(r if k%2==0 else r*.9)*math.cos(math.pi*k/16):.2f},{cy+(r if k%2==0 else r*.9)*math.sin(math.pi*k/16):.2f}" for k in range(32))
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<radialGradient id="tS" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#14808f"/><stop offset="1" stop-color="#073f49"/></radialGradient></defs>'
            f'<rect x="1.2" y="{cy-2.9}" width="{w-2.4}" height="5.8" rx="2.9" fill="url(#tS)" stroke="url(#gS)" stroke-width=".55"/>'
            f'<polygon points="{pts}" fill="url(#gS)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.8:.2f}" fill="url(#tS)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.72:.2f}" fill="none" stroke="#ffd24a" stroke-width=".18" stroke-dasharray=".5 .4"/>'
            f'<text x="{cx}" y="{cy+1.85}" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="5.2" fill="#fff">{YEAR}</text>'
            '</svg>')

def year_badge_arch(w, h):
    cx = w/2
    x0, x1, yb = 2.2, w-2.2, h-.6
    path = (f"M{x0} {yb} V7.2 Q{x0} 4.6 {x0+3} 4.2 Q{cx-3.2} 3.6 {cx} .5 Q{cx+3.2} 3.6 {x1-3} 4.2 Q{x1} 4.6 {x1} 7.2 V{yb}Z")
    inner = (f"M{x0+1} {yb-.9} V7.6 Q{x0+1} 5.5 {x0+3.4} 5.1 Q{cx-2.8} 4.6 {cx} 1.9 Q{cx+2.8} 4.6 {x1-3.4} 5.1 Q{x1-1} 5.5 {x1-1} 7.6 V{yb-.9}Z")
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<linearGradient id="sA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8741c"/><stop offset="1" stop-color="#9a3a07"/></linearGradient>'
            '<filter id="shA" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#5a2304" flood-opacity=".35"/></filter></defs>'
            f'<path d="{path}" fill="url(#gA)" filter="url(#shA)"/><path d="{inner}" fill="url(#sA)"/>'
            f'<circle cx="{cx}" cy="4.6" r=".75" fill="#ffd24a"/>'
            f'<line x1="{x0+2.4}" y1="{yb-2.1}" x2="{x1-2.4}" y2="{yb-2.1}" stroke="#ffd24a" stroke-width=".2" stroke-dasharray=".6 .45"/>'
            f'<text x="{cx}" y="{h*0.68:.2f}" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="7.4" letter-spacing=".2" fill="#fff8e1">{YEAR}</text>'
            '</svg>')

def year_badge_hex(w, h):
    cx, cy = w/2, h/2
    def hexp(i):
        x0, x1, y0, y1, k = 1.0+i, w-1.0-i, 1.2+i, h-1.2-i, 3.6
        return f"M{x0} {cy} L{x0+k} {y0} H{x1-k} L{x1} {cy} L{x1-k} {y1} H{x0+k}Z"
    star = lambda x: (f'<path transform="translate({x:.2f} {cy}) scale(.55)" d="M0 -2 L.55 -.55 L2 0 L.55 .55 L0 2 L-.55 .55 L-2 0 L-.55 -.55Z" fill="#ffd24a"/>')
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<linearGradient id="pH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a43aa"/><stop offset="1" stop-color="#341350"/></linearGradient>'
            '<linearGradient id="tH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8d2"/><stop offset=".55" stop-color="#ffd24a"/><stop offset="1" stop-color="#e9a514"/></linearGradient>'
            '<filter id="shH" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#2a0f40" flood-opacity=".35"/></filter></defs>'
            f'<path d="{hexp(0)}" fill="url(#gH)" filter="url(#shH)"/><path d="{hexp(.85)}" fill="url(#pH)"/>'
            f'<path d="{hexp(1.55)}" fill="none" stroke="#ffd24a" stroke-width=".18" stroke-dasharray=".6 .45"/>'
            f'{star(4.6)}{star(w-4.6)}'
            f'<text x="{cx}" y="{cy+2.5}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="7.4" letter-spacing=".3" fill="url(#tH)">{YEAR}</text>'
            '</svg>')

BADGE = "oval"
THEME = None
def build(page, months, infos, top_pdf, bot_pdf, out_pdf, sam, extra):
    import panch
    D = [(y, m, load(m)) for y, m in months]
    VJ = panch.varjyam(D, extra); WR = panch.weekday_ranges(D)
    for y, m, _ in D:   # portal (daily page) varjyam overrides calculation
        fn = os.path.join(DATA_DIR, f"v{m:02d}.txt")
        if os.path.exists(fn):
            for ln in open(fn, encoding="utf-8"):
                d, v = ln.rstrip("\n").split("|")
                VJ[(y, m, int(d))] = [x for x in v.split(";") if x]
    X0, W = 17.75, 254.5; Y0 = 145.75; GAP = 0.0
    WDW = 29.5; colw = (W - WDW - 2*1.2 - 8*GAP) / 10
    HD = 17.0; LG = -1.2
    rows_y = Y0 + HD + 1.6
    rowh = (347.70 - LG - 1.2 - rows_y - 6*GAP) / 7
    xL = X0; xM = X0 + 5*colw + 4*GAP + 1.2; xR = xM + WDW + 1.2
    body = [border_svg(), '<div class="panel"></div>']
    for k, (y, m) in enumerate(months):
        x = xL if k == 0 else xR; inf = infos[k]
        body.append(f'<div class="hd" style="left:{x}mm;top:{Y0}mm;width:{5*colw+4*GAP:.2f}mm"><div class="m1">{TEL_MON[m-1]}</div>'
                    f'<div><div class="m2">{ENG_MON[m-1]} {y}</div><div class="m3">{inf["tm"]}</div></div></div>')
        body.append(month_html(y, m, inf, x, colw, GAP, rows_y, rowh, VJ))
    body.append(f'<div class="yr bdg" style="left:{xM:.2f}mm;top:{Y0}mm;width:{WDW}mm">{({'plate': year_badge_plate, 'stamp': year_badge_stamp, 'temple': year_badge_temple, 'peacock': year_badge_peacock, 'oval': year_badge_oval, 'ribbon': year_badge_ribbon, 'seal': year_badge_seal, 'arch': year_badge_arch, 'hex': year_badge_hex}.get(BADGE, year_badge))(WDW, 17.0)}</div>')
    for r, (t, e) in enumerate(WD):
        body.append(f'<div class="wd{" sun" if r==0 else ""}" style="left:{xM:.2f}mm;top:{rows_y + r*(rowh+GAP):.2f}mm;width:{WDW}mm;height:{rowh:.2f}mm"><b>{t}</b><span>{e}</span><div class="wt">'
                    + f'<div><i>రాహు</i>{WR[r]["ra"][0]}</div><div><i>యమ</i>{WR[r]["ya"][0]}</div>'
                    + "".join(f'<div{"" if k==0 else " class=dc"}><i>{"దు.ము" if k==0 else ""}</i>{v}</div>' for k, v in enumerate(WR[r]["du"])) + '</div></div>')

    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(body)}</body></html>"
    if THEME: html = THEME(html)
    _hp = os.path.join(TMP, f"calpage{page}.html"); open(_hp, "w", encoding="utf-8").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto(__import__("pathlib").Path(_hp).as_uri()); pg.wait_for_timeout(1200)
        shr = pg.evaluate("""()=>{let n=0,mn=99,hist={};document.querySelectorAll('.dense .dl').forEach(e=>{e.style.whiteSpace='nowrap';e.querySelectorAll('.nw').forEach(s=>s.style.whiteSpace='nowrap')});document.querySelectorAll('.dl').forEach(e=>{if(e.closest('.dense')){let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth+.5&&f>7.3){f-=.1;e.style.fontSize=f+'px'}if(e.scrollWidth>e.clientWidth+.5){e.style.whiteSpace='normal'}return}let f=parseFloat(getComputedStyle(e).fontSize);const W=e.parentElement.clientWidth;
          if(e.classList.contains('va')){while(e.scrollWidth>e.clientWidth+.5&&f>8.1){f-=.1;e.style.fontSize=f+'px'} if(e.scrollWidth>e.clientWidth+.5){e.style.whiteSpace='normal';e.style.lineHeight='1.25'}}else{while(e.scrollWidth>e.clientWidth+.5&&f>8.1){f-=.1;e.style.fontSize=f+'px';n++} if(e.scrollWidth>e.clientWidth+.5){e.style.whiteSpace='normal';e.style.lineHeight='1.25';n+=1000}} if(f<mn)mn=f;const k=f.toFixed(1);hist[k]=(hist[k]||0)+1;});
          document.querySelectorAll('.fe').forEach(e=>{let s=e.querySelector('span');let f=parseFloat(getComputedStyle(e).fontSize);while((s.scrollWidth>e.clientWidth-(e.classList.contains('fm')?0:0)+.5||e.scrollHeight>e.clientHeight+.5||s.getBoundingClientRect().width>e.clientWidth+.5)&&f>6){f-=.1;e.style.fontSize=f+'px'}});document.querySelectorAll('.cell').forEach(c=>{const dn=c.querySelector('.dn'),dt=c.querySelector('.dt');let g=0,h=0;const ovl=()=>dt.getBoundingClientRect().top<dn.getBoundingClientRect().bottom-2;let q=0;while(ovl()&&q<12){q++;dt.querySelectorAll('.dl').forEach(e=>{const f=parseFloat(getComputedStyle(e).fontSize);if(f>7.6)e.style.fontSize=(f-.1)+'px'})}while(ovl()&&h<13){h++;dn.style.setProperty('font-size',(parseFloat(getComputedStyle(dn).fontSize)*.95)+'px','important')}while(dt.getBoundingClientRect().top<dn.getBoundingClientRect().bottom-2&&g<30){g++;dt.querySelectorAll('.dl').forEach(e=>{e.style.fontSize=(parseFloat(getComputedStyle(e).fontSize)-.1)+'px'})}});document.querySelectorAll('.key').forEach(k=>{let f=parseFloat(getComputedStyle(k.querySelector('.ki')).fontSize),g=0;while(k.scrollHeight>k.clientHeight+.5&&g<40){g++;f-=.1;k.querySelectorAll('.ki').forEach(e=>{e.style.fontSize=f+'px';e.style.marginBottom=(f*.13)+'px'})}});document.querySelectorAll('.key').forEach(k=>{const mm=k.getBoundingClientRect().height/parseFloat(k.style.height);const rh=parseFloat(k.dataset.rh)*mm,n=+k.dataset.n,gp=(parseFloat(k.dataset.rh)-0)*0;const H0=k.style.height;k.style.height='auto';const need=k.scrollHeight;let r=Math.max(1,Math.ceil((need+1)/rh-.02));if(r>=n){k.style.height=H0;return}const kh=need+2;k.style.height=kh+'px';const kt=k.offsetTop,full=parseFloat(H0)*mm;let s=k.nextElementSibling;let first=true;while(s&&s.classList.contains('kemp')){if(first){s.style.display='flex';s.style.top=(kt+kh+1.0*mm)+'px';s.style.height=(full-kh-1.0*mm)+'px';first=false}s=s.nextElementSibling}});document.querySelectorAll('.kemp').forEach(k=>{if(k.style.display=='flex'){const hh=k.getBoundingClientRect().height;if(hh<40*3.7795)k.querySelectorAll('.ko').forEach(e=>e.style.display='none');if(hh<28*3.7795)k.querySelectorAll('.km,.kd').forEach(e=>e.style.display='none');if(hh<14*3.7795)k.querySelectorAll('.ke').forEach(e=>e.style.display='none')}});let ov=[];document.querySelectorAll('.cell').forEach(c=>{const d=c.querySelector('.dt').getBoundingClientRect(),dn=c.querySelector('.dn').getBoundingClientRect();if(d.top<dn.bottom-1)ov.push(c.querySelector('.dn').textContent)});return [n,mn,ov,hist]}""")
        print("shrink", shr)
        pg.pdf(path=os.path.join(TMP, f"calbase{page}.pdf"), width="290mm", height="440mm", print_background=True); b.close()
    mm = 72/25.4
    base = Pdf.open(os.path.join(TMP, f"calbase{page}.pdf")); pp = Page(base.pages[0]); H = float(pp.mediabox[3])
    X = 14.75*mm
    t = Pdf.open(top_pdf); bt = Pdf.open(bot_pdf)
    pp.add_overlay(Page(t.pages[0]), pikepdf.Rectangle(X, H-(20.05+124)*mm, X+260.5*mm, H-20.05*mm))
    pp.add_overlay(Page(bt.pages[0]), pikepdf.Rectangle(X, 0, X+260.5*mm, H-350*mm))
    # gold edge bars drawn on top so the sections meet the side borders with no hairline gap
    def R(x0, y0, x1, y1): return f"{x0*mm:.3f} {H-y1*mm:.3f} {(x1-x0)*mm:.3f} {(y1-y0)*mm:.3f} re f "
    import subprocess
    from PIL import Image as _I
    subprocess.run(["pdftoppm","-r","100","-png","-singlefile","-x","12","-y","1700","-W","8","-H","8",os.path.join(TMP, f"calbase{page}.pdf"),os.path.join(TMP, "smp")],check=True)
    cr, cgc, cb = [v/255 for v in _I.open(os.path.join(TMP, "smp.png")).convert("RGB").getpixel((4,4))]
    bgc = f"{cr:.3f} {cgc:.3f} {cb:.3f} rg "
    pp.contents_add(base.make_stream(("q " + bgc + R(0, 0, 290, 440) + "Q").encode()), prepend=True)
    ops = "q " + bgc + R(0, 438.1, 290, 440.5) + "Q "
    ops += "q 0.949 0.718 0.020 rg " + R(14.15, 19.4, 15.25, 437.5) + R(274.75, 19.4, 275.85, 437.5) + R(2.2, 19.4, 288.3, 20.0) + R(2.2, 437.5, 288.3, 438.1)
    ops += "Q"
    pp.contents_add(base.make_stream(ops.encode()), prepend=False)
    base.save(out_pdf)


def year_badge_temple(w, h):
    """Page 3: maroon ticket plaque, gold frame, lotus crest – max size year."""
    cx, cy = w/2, h/2
    def ticket(i, r):
        x0, y0, x1, y1 = .5+i, 1.6+i, w-.5-i, h-1.6-i
        return (f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 0 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 0 {x1-r} {y1} "
                f"H{x0+r} A{r} {r} 0 0 0 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 0 {x0+r} {y0}Z")
    lotus = lambda y, s: (f'<g transform="translate({cx} {y}) scale(1 {s})">'
        '<path d="M0 -1.9 C.9 -1 .9 .2 0 .9 C-.9 .2 -.9 -1 0 -1.9Z" fill="url(#gT)" stroke="#7a4a00" stroke-width=".1"/>'
        '<path d="M-.2 .8 C-1.6 .5 -2.6 -.4 -2.9 -1.3 C-1.8 -1.1 -.8 -.4 -.2 .8Z" fill="url(#gT)" stroke="#7a4a00" stroke-width=".1"/>'
        '<path d="M.2 .8 C1.6 .5 2.6 -.4 2.9 -1.3 C1.8 -1.1 .8 -.4 .2 .8Z" fill="url(#gT)" stroke="#7a4a00" stroke-width=".1"/></g>')
    tw = w - 5.0
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<linearGradient id="mT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e2238"/><stop offset="1" stop-color="#4e0d1b"/></linearGradient>'
            '<linearGradient id="yT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe0"/><stop offset=".5" stop-color="#ffd24a"/><stop offset=".56" stop-color="#e9a514"/><stop offset="1" stop-color="#ffe27a"/></linearGradient>'
            '<filter id="shT" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#4e0d1b" flood-opacity=".4"/></filter></defs>'
            f'<path d="{ticket(0,2.2)}" fill="url(#gT)" filter="url(#shT)"/>'
            f'<path d="{ticket(.8,1.6)}" fill="url(#mT)"/>'
            f'<path d="{ticket(1.4,1.2)}" fill="none" stroke="#ffd24a" stroke-width=".16" stroke-dasharray=".55 .4"/>'
            f'{lotus(1.55,1)}{lotus(h-1.55,-1)}'
            f'<text x="{cx}" y="{cy+3.75}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Georgia,serif" font-weight="700" font-size="11.2" fill="#2a0610" opacity=".6" transform="translate(.25 .35)">{YEAR}</text>'
            f'<text x="{cx}" y="{cy+3.75}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Georgia,serif" font-weight="700" font-size="11.2" fill="url(#yT)" stroke="#7a4a00" stroke-width=".1">{YEAR}</text>'
            '</svg>')


def year_badge_peacock(w, h):
    """Page 4: teal capsule, gold rim, peacock-eye crests – max size year."""
    cx, cy = w/2, h/2
    eye = lambda y, s: (f'<g transform="translate({cx} {y}) scale(1 {s})">'
        '<ellipse cx="0" cy="0" rx="2.6" ry="1.55" fill="url(#gP)" stroke="#7a4a00" stroke-width=".1"/>'
        '<ellipse cx="0" cy=".1" rx="1.8" ry="1.05" fill="#0a6b5a"/>'
        '<ellipse cx="0" cy=".2" rx="1.1" ry=".72" fill="#1f5fbf"/>'
        '<ellipse cx="0" cy=".25" rx=".5" ry=".38" fill="#0b1f4a"/></g>')
    r = (h-3.0)/2
    tw = w - 6.0
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#e9ad12"/><stop offset="1" stop-color="#a86b00"/></linearGradient>'
            '<radialGradient id="tP" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#17909f"/><stop offset=".7" stop-color="#0b5d69"/><stop offset="1" stop-color="#063840"/></radialGradient>'
            '<linearGradient id="wP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#fff4c8"/><stop offset="1" stop-color="#ffd24a"/></linearGradient>'
            '<filter id="shP" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#04323a" flood-opacity=".4"/></filter></defs>'
            f'<rect x=".5" y="1.5" width="{w-1}" height="{h-3}" rx="{r}" fill="url(#gP)" filter="url(#shP)"/>'
            f'<rect x="1.3" y="2.3" width="{w-2.6}" height="{h-4.6}" rx="{r-.8}" fill="url(#tP)"/>'
            f'<rect x="1.9" y="2.9" width="{w-3.8}" height="{h-5.8}" rx="{r-1.4}" fill="none" stroke="#ffd24a" stroke-width=".16"/>'
            f'{eye(1.5,1)}{eye(h-1.5,-1)}'
            f'<text x="{cx}" y="{cy+3.55}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="10" fill="#02252b" opacity=".55" transform="translate(.25 .35)">{YEAR}</text>'
            f'<text x="{cx}" y="{cy+3.55}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="10" fill="url(#wP)" stroke="#8a5a00" stroke-width=".1">{YEAR}</text>'
            '</svg>')


def year_badge_stamp(w, h):
    """Page 4 alt: gold scalloped stamp plate, teal frame, deep-teal year."""
    cx, cy = w/2, h/2
    x0, y0, x1, y1 = 1.0, 1.4, w-1.0, h-1.4
    sc = ""
    n = 11; step = (x1-x0)/n
    for k in range(n+1):
        for y in (y0, y1):
            sc += f'<circle cx="{x0+k*step:.2f}" cy="{y}" r="{step*.5:.2f}"/>'
    m = 5; vs = (y1-y0)/m
    for k in range(m+1):
        for x in (x0, x1):
            sc += f'<circle cx="{x}" cy="{y0+k*vs:.2f}" r="{step*.5:.2f}"/>'
    tw = w - 6.6
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gS2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4b8"/><stop offset=".45" stop-color="#f2c12e"/><stop offset="1" stop-color="#c88a00"/></linearGradient>'
            '<linearGradient id="tS2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#127a88"/><stop offset="1" stop-color="#053a43"/></linearGradient>'
            '<filter id="shS2" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".5" stdDeviation=".5" flood-color="#04323a" flood-opacity=".4"/></filter></defs>'
            f'<g fill="url(#gS2)" filter="url(#shS2)">{sc}<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></g>'
            f'<rect x="{x0+1.2}" y="{y0+1.2}" width="{x1-x0-2.4}" height="{y1-y0-2.4}" rx=".6" fill="none" stroke="url(#tS2)" stroke-width=".55"/>'
            f'<rect x="{x0+1.95}" y="{y0+1.95}" width="{x1-x0-3.9}" height="{y1-y0-3.9}" rx=".4" fill="none" stroke="#0b5d69" stroke-width=".15"/>'
            + "".join(f'<path transform="translate({x:.2f} {y:.2f})" d="M0 -.9 L.9 0 L0 .9 L-.9 0Z" fill="#0b5d69"/>' for x in (x0+1.2, x1-1.2) for y in (y0+1.2, y1-1.2)) +
            f'<text x="{cx}" y="{cy+3.5}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="10" fill="#fff6d0" transform="translate(-.2 -.25)">{YEAR}</text>'
            f'<text x="{cx}" y="{cy+3.5}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="10" fill="url(#tS2)">{YEAR}</text>'
            '</svg>')


def year_badge_plate(w, h):
    """Page 4: refined ivory plate, gold rim, teal hairline, ornament rules."""
    cx, cy = w/2, h/2
    x0, y0, x1, y1 = .7, 1.2, w-.7, h-1.2
    orn = lambda y: (f'<line x1="{cx-7}" y1="{y}" x2="{cx-1.3}" y2="{y}" stroke="#c9930a" stroke-width=".25"/>'
                     f'<line x1="{cx+1.3}" y1="{y}" x2="{cx+7}" y2="{y}" stroke="#c9930a" stroke-width=".25"/>'
                     f'<path transform="translate({cx} {y})" d="M0 -.5 L.65 0 L0 .5 L-.65 0Z" fill="#c9930a"/>')
    tw = w - 6.4
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="gPl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe7a1"/><stop offset=".5" stop-color="#d9a21b"/><stop offset="1" stop-color="#a87300"/></linearGradient>'
            '<linearGradient id="iPl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f3efe2"/></linearGradient>'
            '<linearGradient id="tPl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11798a"/><stop offset="1" stop-color="#063f49"/></linearGradient>'
            '<linearGradient id="gL"><stop offset="0" stop-color="#c9930a" stop-opacity="0"/><stop offset="1" stop-color="#c9930a"/></linearGradient>'
            '<linearGradient id="gR2"><stop offset="0" stop-color="#c9930a"/><stop offset="1" stop-color="#c9930a" stop-opacity="0"/></linearGradient>'
            '<filter id="shPl" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy=".45" stdDeviation=".55" flood-color="#04323a" flood-opacity=".28"/></filter></defs>'
            f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="1.6" fill="url(#gPl)" filter="url(#shPl)"/>'
            f'<rect x="{x0+.75}" y="{y0+.75}" width="{x1-x0-1.5}" height="{y1-y0-1.5}" rx="1.1" fill="url(#iPl)"/>'
            f'<rect x="{x0+1.45}" y="{y0+1.45}" width="{x1-x0-2.9}" height="{y1-y0-2.9}" rx=".7" fill="none" stroke="#0b5d69" stroke-width=".2"/>'
            f'{orn(y0+2.3)}{orn(y1-2.3)}'
            f'<text x="{cx}" y="{cy+3.3}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="9.4" fill="#e5b53a" opacity=".55" transform="translate(.22 .3)">{YEAR}</text>'
            f'<text x="{cx}" y="{cy+3.3}" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="9.4" fill="url(#tPl)">{YEAR}</text>'
            '</svg>')


