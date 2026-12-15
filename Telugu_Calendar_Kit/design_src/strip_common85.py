import base64, footer_e
from playwright.sync_api import sync_playwright

def b64(p): return ("data:image/jpeg;base64," if p.endswith(".jpg") else "data:image/png;base64,") + base64.b64encode(open(p,'rb').read()).decode()
A = {"brinda": b64("assets/brinda_logo_t.png"), "ssdc": b64("assets/ssdc_logo.png"), "pp": b64("assets/doc_crop2.png"), "knee": b64("assets/knee_photo_fade.png"), "qr": b64("assets/qr_brinda.png"), "bdg": b64("assets/badge247.png")}
FONTS = "".join(
    f"@font-face{{font-family:'NST';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'fonts/{p}-{w}.woff2','rb').read()).decode()}) format('woff2');unicode-range:{ur};}}"
    for w in (400,600,700) for p,ur in (("st","U+0C00-0C7F,U+200C-200D,U+1CDA,U+25CC"),("sl","U+0000-00FF,U+2000-206F,U+20AC,U+2212")))
PH = footer_e.PHONE.replace("translate(4.2 4.2) scale(.65)","translate(3 3) scale(.75)")
PIN = '<svg viewBox="0 0 24 24" class="pin"><path fill="#e01b22" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
EXP = ["ACL / PCL లిగమెంట్ శస్త్రచికిత్స","మోకాలు &amp; తుంటి మార్పిడి","ఎముకల విరుగుడు &amp; ఆర్థరైటిస్ చికిత్స","క్రీడా గాయాలు &amp; ఆర్థ్రోస్కోపీ"]

BODY = f'''<div class="S">
<div class="knee"><img src="{A["knee"]}"></div>
<div class="hc big b1"><img src="{A["brinda"]}" class="blogo">
 <div class="ad">{PIN}<div>అన్నా శ్రీనివాసరావు కళ్యాణ మండపం రోడ్, కొత్తపేట, గుంటూరు, ఆంధ్రప్రదేశ్ - 522001.<small>Puvada vari Street, Near Anna<br>Srinivasarao Kalyana Mandapam,<br>Kothapeta, Guntur - 522001</small></div></div>
 <div class="phr"><div class="ph">{PH}<span>+91 9581333363<br>+91 9642333363</span></div>
 <div class="qr"><img class="bdg" src="{A["qr"]}"><img class="b247" src="{A["bdg"]}"></div></div></div>
<div class="vline"></div>
<div class="doc">
 <div class="dn0">డాక్టర్. మూలగొండ్ల</div>
 <div class="dn1">హర్ష వర్ధన్ రెడ్డి</div>
 <div class="qual">MBBS, MS Ortho (AIIMS)</div>
 <div class="q1">కన్సల్టెంట్ ఆర్థోపెడిక్, జాయింట్ రీప్లేస్‌మెంట్<br>&amp; ఆర్థ్రోస్కోపీ సర్జన్</div>
 <div class="q1e">Consultant Orthopaedic, Joint Replacement<br>&amp; Arthroscopy Surgeon</div>
</div>

<div class="combo"><div class="aib">ఇప్పుడు మన గుంటూరు (కొత్తపేట)లో <b>AIIMS</b> స్పెషలిస్ట్ సేవలు..</div>
<div class="svb"><div class="svh">మా సేవలు</div><div class="svi"><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>మోకాలి మార్పిడి</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>తుంటి మార్పిడి</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>ACL &amp; PCL లిగమెంట్ సర్జరీ</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>ఆర్థ్రోస్కోపీ</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>క్రీడా గాయాలు</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>ఫ్రాక్చర్ &amp; ట్రామా కేర్</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>కీళ్ల నొప్పులు &amp; ఆర్థరైటిస్</span><span><svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#f2b705"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2" stroke="#2b2f7d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>భుజం నొప్పి చికిత్స</span></div></div></div>
<div class="kar"><svg viewBox="0 0 24 24" class="kpin"><path fill="#e01b22" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg><b>ప్రతి ఆదివారం</b> – శ్రీ కార్తికేయ క్లినిక్, చిన్న మసీదు వెనుక, కొప్పరావూరి వీధి, <span class="stp">సత్తెనపల్లి</span></div>
<div class="pp"><img src="{A["pp"]}"></div>
<div class="strip">అత్యవసర సేవలకు సంప్రదించవలసిన సెల్ : <b>+91 9154XXX183</b> &nbsp;||&nbsp; ఇ-మెయిల్ : harsha.healthdesk@gmail.com</div>
</div>'''

CSS = FONTS + '''
@page{size:250mm 85mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'NST',sans-serif;color:#2b2f7d;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.S{position:relative;width:298.7mm;height:101.56mm;overflow:hidden;background:linear-gradient(180deg,#ffffff,#eef1f8)}
.S:before{content:"";position:absolute;left:0;top:0;right:0;height:1.2mm;background:linear-gradient(90deg,#2b2f7d,#2a3d92,#f2b705)}
.hc{position:absolute;top:3.6mm;height:55.5mm;background:#fff;border-radius:2mm;border:.3mm solid #c9c2e6;padding:2mm 2.6mm 3.5mm;box-shadow:0 .5mm 1.5mm rgba(43,47,125,.15)}
.hc.big{border:.6mm solid #2a3d92}
.b1{left:41mm;width:66mm}.b2{left:63.5mm;width:56mm}
.blogo{display:block;width:90%;margin:0 auto 2mm}
.sh{display:flex;gap:1.6mm;align-items:center;margin-bottom:1.6mm;min-height:13mm}.slogo{width:10mm;height:10mm;flex:none}
.sn1{font-size:9.4pt;font-weight:700;line-height:1.3}.sn2{font-size:5.4pt;font-weight:700;color:#2a3d92;margin-top:.4mm}
.ad{display:flex;gap:1.4mm;font-size:8.4pt;justify-content:center;font-weight:700;line-height:1.4}.ad small{display:block;font-size:7.2pt;font-weight:500;color:#4a5070;line-height:1.35;margin-top:.5mm}
.pin{width:3.8mm;height:3.8mm;flex:none;margin-top:.4mm}
.ph{position:absolute;left:0;right:0;bottom:2.6mm;display:flex;align-items:center;justify-content:center;gap:1.8mm;font-size:11.6pt;font-weight:700;line-height:1.25}
.ph .pi{width:5mm;height:5mm;color:#2b2f7d;flex:none}
.tm{position:absolute;left:50%;bottom:0;transform:translate(-50%,50%);white-space:nowrap;background:#fff3cf;border:.3mm solid #e0a800;border-radius:3mm;padding:.3mm 5mm;font-size:8.4pt;font-weight:700;color:#7a4a00;box-shadow:0 .4mm 1mm rgba(43,47,125,.18)}
.doc{position:absolute;left:144mm;top:7mm;width:90mm}
.dn0{font-size:12pt;font-weight:700;color:#2a3d92;line-height:1.4}
.dn1{font-size:29pt;font-weight:700;line-height:1.2;margin-top:.6mm;white-space:nowrap}
.qual{margin-top:1.4mm;font-size:10.4pt;font-weight:700;border-left:.9mm solid #f2b705;padding-left:2mm;line-height:1.3}
.q1{margin-top:1.8mm;font-size:9.8pt;font-weight:700;line-height:1.5}
.q1e{font-size:7.6pt;font-weight:600;color:#4a5070;line-height:1.45;margin-top:1.8mm}
.exh{display:inline-block;margin-top:1.8mm;background:#2b2f7d;color:#fff;font-size:8.4pt;font-weight:700;border-radius:3mm;padding:.2mm 3.5mm}
.ex{list-style:none;margin-top:1mm}
.ex li{font-size:9pt;font-weight:700;line-height:1.48;padding-left:4.4mm;position:relative;white-space:nowrap}
.ex li:before{content:"✔";position:absolute;left:0;top:1.2mm;width:3.4mm;height:3.4mm;border-radius:50%;background:#2a3d92;color:#fff;font-size:5pt;text-align:center;line-height:3.4mm}
.knee{position:absolute;left:0;top:1.7mm;width:66mm;height:89mm;}.knee img{width:100%;height:100%;object-fit:contain;object-position:0% 100%;display:block}
.pp{position:absolute;right:-7mm;bottom:11mm;width:77mm;height:86mm;overflow:hidden}
.pp img{width:100%;height:100%;object-fit:cover;object-position:50% 0%}
.hc,.hc.big{border:none !important;background:transparent !important;box-shadow:none !important}
.b1{display:flex;flex-direction:column;justify-content:center;top:3mm !important;height:86mm !important;padding:0 1mm !important;left:62mm !important;width:70mm !important}
.b1 .blogo{width:88% !important;margin:auto auto 2.5mm !important}
.b1 .ad{justify-content:flex-start !important}
.b1 .ph{position:static !important;margin-top:2.4mm;justify-content:flex-start !important;padding-left:0}
.b1 .ad{font-size:10pt !important;line-height:1.45 !important}.b1 .ad small{font-size:8.4pt !important;line-height:1.35 !important;margin-top:.6mm !important}.b1 .pin{width:4mm;height:4mm}
.b1 .phr{display:flex;align-items:center;justify-content:space-between;margin-top:1.8mm}
.b1 .phr .ph{margin-top:0 !important;font-size:13.6pt !important;white-space:nowrap;gap:2mm !important;line-height:1.3 !important}
.b1 .phr .ph .pi{width:6mm !important;height:6mm !important}
.qr{display:flex;flex-direction:column;align-items:center;gap:.6mm}
.qr img{width:16mm;height:16mm;display:block}
.qr span{font-size:5.6pt;font-weight:700;color:#e01b22;white-space:nowrap}
.vline{position:absolute;left:138mm;top:12mm;width:.4mm;height:68mm;background:linear-gradient(180deg,rgba(42,61,146,0),#2a3d92 20%,#2a3d92 80%,rgba(42,61,146,0))}
.ai{margin-top:1.6mm;background:linear-gradient(90deg,#2b2f7d,#2a3d92);color:#fff;border-radius:2mm;padding:1.4mm 3mm;border-left:1.2mm solid #f2b705;display:inline-block}
.ai1{font-size:9pt;font-weight:600;line-height:1.35}
.ai2{font-size:11.5pt;font-weight:700;line-height:1.35}.ai2 b{color:#ffd24a}
.svl{margin-top:1.3mm;font-size:8.2pt;font-weight:700;color:#e01b22;white-space:nowrap}.svl i{font-style:normal;color:#2a3d92;margin:0 .8mm}
.doc .dn0{font-size:13.5pt}.doc .dn1{font-size:33pt}.doc .qual{font-size:11.6pt}.doc .q1{font-size:11pt}.doc .q1e{font-size:8.4pt}.doc .ai1{font-size:10pt}.doc .ai2{font-size:13pt}.doc .svl{font-size:9.6pt}
.b1{justify-content:flex-start !important;padding:3mm 1mm 3mm !important}.b1 .ad{margin-top:0 !important}
.doc .dn1{font-size:35pt}.doc .q1{margin-top:2.6mm}.doc .ai{margin-top:2.6mm}.doc .svl{margin-top:2.2mm}.doc .qual{margin-top:2mm}.b1 .blogo{margin-bottom:3.5mm !important}.b1 .phr{margin-top:3mm !important}
.b1{top:3mm !important;height:72mm !important;justify-content:flex-start !important;padding:2mm 1mm 0 !important}
.b1 .blogo{margin:0 auto 3mm !important}.b1 .phr{margin-top:3mm !important}
.vline{top:8mm !important;height:64mm !important}
.doc{top:5mm !important}
.svb{position:absolute;left:58mm;width:168mm;top:76mm;height:13.5mm;display:flex;align-items:center;gap:3mm;background:linear-gradient(90deg,#eef2fc,#f8f9fe);border:.4mm solid #c9d3ec;border-left:1.6mm solid #f2b705;border-radius:2mm;padding:0 3mm;box-shadow:0 .5mm 1.5mm rgba(43,47,125,.12)}
.svh{flex:none;background:linear-gradient(90deg,#2b2f7d,#2a3d92);color:#ffd24a;font-size:10pt;font-weight:700;border-radius:3mm;padding:.7mm 3.5mm;white-space:nowrap}
.svi{flex:1;display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;column-gap:2mm;row-gap:.8mm;font-size:8.8pt;font-weight:700;color:#2b2f7d;line-height:1.35}
.svi span{white-space:nowrap;display:flex;align-items:center;gap:1.2mm}.svi .ck{width:3.8mm;height:3.8mm;flex:none}
.aib{position:absolute;left:58mm;width:168mm;top:66.3mm;height:8.4mm;display:flex;align-items:center;justify-content:center;background:linear-gradient(90deg,#2b2f7d,#2a3d92 60%,#3a56b8);border-left:1.6mm solid #f2b705;border-radius:2mm;color:#fff;font-size:13pt;font-weight:700;white-space:nowrap;box-shadow:0 .5mm 1.5mm rgba(43,47,125,.2)}
.aib b{color:#ffd24a;margin:0 1.6mm;font-size:14pt}
.b1 .blogo{margin:0 auto 2.4mm !important}.b1 .phr{margin-top:2.2mm !important}.b1{padding-top:1mm !important}
.svb{top:75.8mm !important;height:13.2mm !important}
.vline{height:51mm !important}
.doc .q1{margin-top:2.6mm}.doc .q1e{margin-top:1.8mm}.doc .qual{margin-top:2mm}
.combo{position:absolute;left:58mm;width:168mm;top:66.3mm;height:22.8mm;border:.4mm solid #c9d3ec;border-left:1.6mm solid #f2b705;border-radius:2mm;overflow:hidden;box-shadow:0 .5mm 1.5mm rgba(43,47,125,.15);display:flex;flex-direction:column}
.combo .aib{position:static !important;width:auto !important;height:8.6mm !important;flex:none;border:none !important;border-radius:0 !important;box-shadow:none !important}
.combo .svb{position:static !important;width:auto !important;height:auto !important;flex:1;border:none !important;border-radius:0 !important;box-shadow:none !important}
.doc .dn0{font-size:14.8pt !important}.doc .dn1{font-size:38pt !important}.doc .qual{font-size:12.6pt !important}.doc .q1{font-size:12pt !important}.doc .q1e{font-size:9.4pt !important}
.pp:before{content:'';position:absolute;left:0;top:3mm;bottom:0;width:1mm;z-index:2;background:linear-gradient(180deg,transparent,#32347d 8%,#32347d)}.pp img{padding-left:1mm;box-sizing:border-box}
.combo{top:60.4mm !important;height:26.4mm !important}
.combo .aib{height:7.2mm !important;font-size:12pt !important}.combo .aib b{font-size:13pt !important}
.combo .svb{padding:0 3mm !important}.svi{row-gap:.2mm !important;font-size:8.6pt !important;line-height:1.3 !important}
.kar{height:5.8mm !important;font-size:9.2pt !important}
.doc{top:5.8mm !important}.doc .dn1{font-size:35pt !important;line-height:1.12 !important}.doc .dn0{font-size:14pt !important}
.doc .qual{margin-top:3mm !important;font-size:12pt !important}.doc .q1{margin-top:1.8mm !important;font-size:11.4pt !important;line-height:1.38 !important}.doc .q1e{margin-top:1mm !important;font-size:9pt !important;line-height:1.35 !important}
.b1{top:1.6mm !important}.b1 .blogo{width:80% !important;margin:0 auto 1.6mm !important}.b1 .phr{margin-top:1.4mm !important}.qr img{width:14mm !important;height:14mm !important}.qr{position:relative}.qr img.bdg{position:absolute;left:50%;bottom:calc(100% + .5mm);transform:translateX(-50%);width:13.2mm !important;height:13.2mm !important}.qr img.b247{width:13.5mm !important;height:13.5mm !important;margin:.25mm 0;filter:drop-shadow(0 .3mm .6mm rgba(43,47,125,.25))}
.b1 .ad{font-size:9.6pt !important}.b1 .ad small{font-size:8.2pt !important}.b1 .phr .ph{font-size:13pt !important}.ph .pi{width:7.4mm !important;height:7.4mm !important;color:#2b2f7d !important;overflow:visible;border-radius:50%;box-shadow:0 .4mm 1mm rgba(43,47,125,.3)}
.kar{flex:none;height:6.4mm;display:flex;align-items:center;justify-content:center;gap:1.4mm;background:#fff6dc;border-top:.35mm solid #f2b705;font-size:9.6pt;font-weight:700;color:#2b2f7d;white-space:nowrap}
.kar b{color:#e01b22}.stp{background:linear-gradient(90deg,#2b2f7d,#2a3d92);color:#ffd24a;border-radius:2.4mm;padding:.15mm 2.6mm;font-size:10.2pt;margin-left:.4mm}.combo{height:20.6mm !important}.S>.kar{position:absolute;left:58mm;width:168mm;top:82.4mm;height:6.6mm !important;border:.4mm solid #f2b705;border-left:1.6mm solid #2a3d92;border-radius:2mm;box-shadow:0 .5mm 1.5mm rgba(43,47,125,.15);font-size:9.6pt !important}.kpin{width:4mm;height:4mm;flex:none}
.strip{position:absolute;left:0;right:0;bottom:0;height:11mm;box-sizing:border-box;padding-bottom:2.9mm;background:linear-gradient(90deg,#32347d,#2a3d92,#32347d);border-top:.6mm solid #f2b705;color:#fff;font-size:9.4pt;font-weight:600;display:flex;align-items:center;justify-content:center}
.strip b{color:#ffd24a;font-size:10pt;margin:0 1mm}
'''
html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{BODY}</body></html>"
open('strip_250.html','w',encoding='utf-8').write(html)
open('../design/strip_250.html','w',encoding='utf-8').write(html)  # used by build_calendar.py
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':400},device_scale_factor=4)
    pg.goto(__import__('pathlib').Path('strip_250.html').resolve().as_uri()); pg.wait_for_timeout(800)
    pg.locator('.S').screenshot(path='Bottom_Common_250x85.png')
    pg.pdf(path='Bottom_Common_250x85.pdf',width='250mm',height='85mm',scale=250/298.7,print_background=True)
    b.close()
print('ok')
