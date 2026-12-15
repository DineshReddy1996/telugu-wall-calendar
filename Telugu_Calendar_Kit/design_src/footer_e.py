PHONE = '<svg viewBox="0 0 24 24" class="pi"><circle cx="12" cy="12" r="12" fill="currentColor"/><path transform="translate(4.2 4.2) scale(.65)" fill="#fff" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>'
BIGPHONE = '<svg viewBox="0 0 24 24" class="bpi"><path fill="#fff" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/><path d="M15 2.5a7 7 0 0 1 6.5 6.5M15 5.8a3.8 3.8 0 0 1 3.2 3.2" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'
CHK = '<svg viewBox="0 0 20 20" class="ck"><circle cx="10" cy="10" r="10" fill="#2a3d92"/><path d="M5.5 10.3l3 3 6-6.3" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
VDIV = '<div class="vdiv"></div>'
HDIV = '<div class="hdiv"><span></span></div>'
WAVE = '''<svg viewBox="0 0 297 152" preserveAspectRatio="none" class="wave">
<path d="M0 124 C70 116 150 130 215 124 C250 121 278 116 297 113 L297 152 L0 152Z" fill="#f2b705"/>
<path d="M0 126.5 C70 118.5 150 132.5 215 126.5 C250 123.5 278 118.5 297 115.5 L297 152 L0 152Z" fill="#2a3d92"/>
<path d="M0 143 L297 143 L297 152 L0 152Z" fill="#0a2457"/>
<path d="M0 143 L297 143" stroke="#f2b705" stroke-width=".6"/>
</svg>'''

EXP = [("Knee &amp; Hip Replacement","మోకాలు &amp; తుంటి మార్పిడి"),("Sports Injury &amp; Arthroscopy","క్రీడా గాయాలు &amp; ఆర్థ్రోస్కోపీ"),
       ("ACL / PCL Ligament Surgery","ACL / PCL లిగమెంట్ శస్త్రచికిత్స"),("Fracture &amp; Arthritis Care","ఎముకల విరుగుడు &amp; ఆర్థరైటిస్ చికిత్స")]

def html(A):
    ex = "".join(f"<li>{CHK}{t}</li>" for e,t in EXP)
    return f'''<div class="fe">
<div class="bgl"></div>
<img class="fdoc" src="{A["doctor_half"]}">
{WAVE}
<div class="fc">
  <div class="n0">డాక్టర్. మూలగొండ్ల</div>
  <div class="n1">హర్ష వర్ధన్ రెడ్డి</div>
  <div class="rg">Reg No : APMC/FMR/116063</div>
  <div class="dt">కన్సల్టెంట్ ఆర్థోపెడిక్, జాయింట్ రీప్లేస్‌మెంట్<br>&amp; ఆర్థ్రోస్కోపీ సర్జన్</div>
  <div class="qu">MBBS, MS Ortho (AIIMS), DNB Ortho,<br>PDCC – Joint Replacement &amp; Adult Joint Arthroscopy (AIIMS)</div>
  <div class="exw"><div class="eh">నైపుణ్య విభాగాలు</div>
  <ul class="eg">{ex}</ul></div>
</div>
{VDIV}
<div class="fr">
  <div class="h1"><img src="{A["brinda_logo"]}" class="blg"><div class="hen">BRINDA NEURO CENTRE</div></div>
  <div class="ae">Puvada vari Street, Near Anna Srinivasarao Kalyana<br>Mandapam, Kothapeta, Guntur - 522001.</div>
  <div class="at">అన్నా శ్రీనివాసరావు కళ్యాణ మండపం రోడ్, కొత్తపేట, గుంటూరు.</div>
  <div class="hp">{PHONE}+91 9581333363, +91 9642333363</div>
  <div class="hm">ప్రతి రోజు అందుబాటులో ఉంటారు</div>
  {HDIV}
  <div class="h2"><img src="{A["ssdc_logo"]}" class="slg"><div><div class="st">శ్రీ శంకర మల్టీస్పెషాలిటీ హాస్పిటల్</div><div class="sen">SRI SHANKARA MULTI SPECIALITY HOSPITAL</div></div></div>
  <div class="ae">Venugopala Swamy Temple Road,<br>NGO Colony, Guntur - 522004.</div>
  <div class="at">వేణుగోపాల స్వామి టెంపుల్ రోడ్, NGO కాలనీ, గుంటూరు - 522004.</div>
  <div class="hp">{PHONE}+91 9492086832</div>
  <div class="hm">ప్రతిరోజూ సాయంత్రం 7:00 – 9:30 వరకు</div>
</div>
<div class="bk"><div class="bk1">Book Your <span>Appointment</span></div><div class="bk2">{BIGPHONE}+91 9154XXX183</div></div>
<div class="br"><div class="em">అత్యవసర కేసులకు సంప్రదించవలసిన సెల్ : +91 9154XXX183</div><div class="ml">ఇ-మెయిల్ : harsha.healthdesk@gmail.com</div></div>
</div>'''

CSS = '''
.fe{position:absolute;left:0;bottom:0;width:297mm;height:152mm;overflow:hidden;background:linear-gradient(180deg,#f4f9ff 0%,#e3effd 55%,#d6e8fc 100%);font-family:'NST',sans-serif}
.fe .bgl{position:absolute;left:-30mm;top:-10mm;width:140mm;height:140mm;border-radius:50%;background:radial-gradient(circle,#ffffff 0%,rgba(255,255,255,0) 68%)}
.fe .fdoc{position:absolute;left:-14mm;top:6mm;height:130mm;z-index:1;filter:drop-shadow(0 1mm 2mm rgba(43,47,125,.2))}
.fe .wave{position:absolute;left:0;top:0;width:100%;height:100%;z-index:2}
.fe .fc{position:absolute;left:86mm;top:6mm;width:94mm;z-index:3;text-align:center;color:#2b2f7d}
.fe .n1{font-size:36pt;font-weight:700;line-height:1.15;white-space:nowrap;color:#2b2f7d}
.fe .n2{display:none}.fe .n2 span{color:#e01b22}
.fe .rg{display:inline-block;margin-top:2mm;background:#e01b22;color:#fff;font-size:10.6pt;font-weight:700;border-radius:1.2mm;padding:.4mm 5mm;letter-spacing:.2mm}
.fe .qu{margin-top:2.2mm;font-size:8.9pt;font-weight:600;line-height:1.45;color:#4a4870;white-space:nowrap}
.fe .dt{margin-top:3.2mm;font-size:11.6pt;font-weight:700;line-height:1.45}
.fe .eh{position:absolute;left:50%;top:0;transform:translate(-50%,-50%);white-space:nowrap;font-size:11pt;font-weight:700;color:#fff;background:#e01b22;border-radius:4mm;padding:.3mm 6mm}
.fe .eg{list-style:none;display:grid;grid-template-columns:auto;row-gap:.4mm;justify-content:center;text-align:left}
.fe .eg li{display:flex;align-items:center;gap:1.8mm;font-size:11.6pt;font-weight:700;line-height:1.75;white-space:nowrap;color:#2b2f7d}
.fe .n0{font-size:15pt;font-weight:700;color:#2a3d92;line-height:1.25;letter-spacing:.2mm}
.fe .hdiv span{position:absolute;left:50%;top:50%;width:2.4mm;height:2.4mm;background:#f2b705;border:.5mm solid #2b2f7d;border-radius:50%;transform:translate(-50%,-50%)}
.fe .ck{width:4.2mm;height:4.2mm;flex:none}
.fe .vdiv{position:absolute;left:183mm;top:8mm;width:.6mm;height:104mm;z-index:3;background:linear-gradient(180deg,rgba(43,47,125,0),#2a3d92 15%,#2b2f7d 50%,#2a3d92 85%,rgba(43,47,125,0))}
.fe .fr{position:absolute;left:188mm;top:6mm;width:103mm;z-index:3;text-align:center;color:#2b2f7d}
.fe .blg{height:21mm;max-width:100%;object-fit:contain}
.fe .hen{font-size:12pt;font-weight:700;color:#2a3d92;line-height:1.2;letter-spacing:.3mm}
.fe .ae{margin-top:1.2mm;font-size:9.4pt;font-weight:700;line-height:1.35;color:#2b2f7d}
.fe .at{font-size:9pt;font-weight:700;line-height:1.5;color:#2b2f7d}
.fe .hp{margin-top:1mm;display:flex;align-items:center;justify-content:center;gap:1.8mm;font-size:14.5pt;font-weight:700;color:#2b2f7d}
.fe .pi{width:5.2mm;height:5.2mm;color:#2b2f7d;flex:none}
.fe .hm{display:inline-block;margin-top:1mm;background:#fff3cf;border:.3mm solid #f2b705;border-radius:4mm;padding:.3mm 4mm;font-size:9.6pt;font-weight:700;color:#7a4a00}
.fe .hdiv{position:relative;width:84mm;height:.6mm;margin:4mm auto 3.4mm;background:linear-gradient(90deg,rgba(43,47,125,0),#2a3d92 20%,#2b2f7d 50%,#2a3d92 80%,rgba(43,47,125,0))}
.fe .h2{display:flex;align-items:center;justify-content:center;gap:2mm}
.fe .slg{width:15mm;height:15mm;object-fit:contain}
.fe .st{font-size:15pt;font-weight:700;line-height:1.3;text-align:left}
.fe .sen{font-size:9pt;font-weight:700;color:#2a3d92;letter-spacing:.1mm;text-align:left}
.fe .bk{position:absolute;left:60mm;top:129.5mm;width:166mm;white-space:nowrap;z-index:3;display:flex;align-items:center;justify-content:center;gap:5mm;color:#fff}
.fe .bk1{font-size:14pt;font-weight:700;line-height:1}.fe .bk1 span{color:#ffd24a}
.fe .bk2{display:flex;align-items:center;gap:2mm;font-size:21pt;font-weight:700;line-height:1;letter-spacing:.3mm}
.fe .bpi{width:7.5mm;height:7.5mm}
.fe .br{position:absolute;left:8mm;right:8mm;bottom:0;height:9mm;z-index:3;display:flex;justify-content:space-between;align-items:center}
.fe .em{font-size:10.5pt;font-weight:700;color:#ffd24a}
.fe .ml{font-size:10.5pt;font-weight:700;color:#fff}
.fe .exw{margin:6mm auto 0;width:80mm;border:.4mm solid #d6d0ee;border-radius:3mm;background:rgba(255,255,255,.8);padding:4.6mm 3mm 2.8mm;position:relative;box-shadow:0 .6mm 2mm rgba(43,47,125,.08)}
'''
