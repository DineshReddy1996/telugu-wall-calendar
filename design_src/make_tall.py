import re,base64,io
from PIL import Image, ImageOps
D=4.832; H=115+D; k=H/115
def sy(path):
    # scale every y coordinate (second number of each pair) in arch/clip paths
    toks=re.findall(r'[A-Za-z]|-?\d*\.?\d+',path); out=[];cmd='';nums=[]
    res='';i=0
    # simple: handle M x y, H x, C x y x y x y, L x y, Z
    j=0
    while j<len(toks):
        t=toks[j]
        if re.match(r'[A-Za-z]',t):
            cmd=t;res+=t;j+=1;continue
        if cmd=='H': res+=f'{t} ';j+=1;continue
        if cmd=='V': res+=f'{float(t)*k:.3f} ';j+=1;continue
        x=toks[j];y=toks[j+1];res+=f'{x} {float(y)*k:.3f} ';j+=2
    return res.strip()
for i in range(1,7):
    s=open(f'top_p{i}.html',encoding='utf-8').read()
    s=s.replace('viewBox="0 0 250 115"',f'viewBox="0 0 250 {H:.3f}"').replace('height="115mm"',f'height="{H:.3f}mm"').replace('size:250mm 115mm',f'size:250mm {H:.3f}mm')
    for p in ["M0 0 H90.8 C116.8 30 116.8 85 82.8 115 H0Z","M90.6 0 H93 C119 30 119 85 85 115 H82.6 C116.6 85 116.6 30 90.6 0Z","M93 0 H97 C123 30 123 85 89 115 H85 C119 85 119 30 93 0Z"]:
        assert p in s,(i,p); s=s.replace(p,sy(p))
    s=s.replace('<clipPath id="ck"><path d="M80 0 H250 V115 H70Z"/>',f'<clipPath id="ck"><path d="M80 0 H250 V{H:.3f} H70Z"/>')
    a=s.index('<path d="M81.5 115'); b=s.index('</svg>',a)
    s=s[:a]+f'<g transform="translate(0 {D})">'+s[a:b]+'</g>'+s[b:]
    if i in (2,5):
        m=list(re.finditer(r'<image href="data:image/jpeg;base64,([A-Za-z0-9+/=]+)" x="0" y="0" width="118" height="115" preserveAspectRatio="none"/>',s))
        assert len(m)==1
        im=Image.open(io.BytesIO(base64.b64decode(m[0].group(1)))).convert('RGB')
        w,h=im.size; ext=round(h*D/115)
        new=Image.new('RGB',(w,h+ext)); new.paste(im,(0,0)); new.paste(ImageOps.flip(im.crop((0,h-ext,w,h))),(0,h))
        bio=io.BytesIO(); new.save(bio,'JPEG',quality=95)
        tag=f'<image href="data:image/jpeg;base64,{base64.b64encode(bio.getvalue()).decode()}" x="0" y="0" width="118" height="{115*(h+ext)/h:.3f}" preserveAspectRatio="none"/>'
        s=s[:m[0].start()]+tag+s[m[0].end():]
    open(f'../design/top_p{i}_t.html','w',encoding='utf-8').write(s)  # used by build_calendar.py
    print(i,'ok')
