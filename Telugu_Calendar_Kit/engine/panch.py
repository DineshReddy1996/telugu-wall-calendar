"""Varjyam computation + weekday min-max ranges from the monthly data files."""
import datetime as dt

TYAJYA = {"అశ్విని":[50],"భరణి":[24],"కృత్తిక":[30],"రోహిణి":[40],"మృగశిర":[14],"ఆర్ద్ర":[21],"పునర్వసు":[30],"పుష్యమి":[20],
"ఆశ్లేష":[32],"మఖ":[30],"పుబ్బ":[20],"ఉత్తర":[18],"హస్త":[21],"చిత్త":[20],"స్వాతి":[14],"విశాఖ":[14],"అనూరాధ":[10],
"జ్యేష్ఠ":[14],"మూల":[20,56],"పూర్వాషాఢ":[24],"ఉత్తరాషాఢ":[20],"శ్రవణం":[10],"ధనిష్ఠ":[10],"శతభిషం":[18],
"పూర్వాభాద్ర":[16],"ఉత్తరాభాద్ర":[24],"రేవతి":[30]}

def parse_t(t, day, sunrise=None):
    """'రా.12:15' on date day -> datetime"""
    p, hm = t.split(".", 1); h, m = map(int, hm.split(":"))
    base = dt.datetime.combine(day, dt.time())
    if p == "ఉ": H = h % 12
    elif p == "మ": H = 12 if h == 12 else h + 12
    elif p == "సా": H = h + 12
    elif p == "రా": H = h + 12 if 7 <= h <= 11 else (24 if h == 12 else 24 + h)
    elif p == "తె": H = 24 + h
    else: raise ValueError(t)
    r = base + dt.timedelta(hours=H, minutes=m)
    if sunrise and r < sunrise: r += dt.timedelta(days=1)
    return r

def pfx(d):
    h = d.hour
    if 3 <= h < 6: return "తె."
    if 6 <= h < 12: return "ఉ."
    if 12 <= h < 16: return "మ."
    if 16 <= h < 19: return "సా."
    return "రా."

def hm(d):
    return f"{(d.hour % 12) or 12}:{d.minute:02d}"

def rng(a, b):
    a = (a + dt.timedelta(seconds=30)).replace(second=0, microsecond=0); b = (b + dt.timedelta(seconds=30)).replace(second=0, microsecond=0)
    pa, pb = pfx(a), pfx(b)
    return f"{pa}{hm(a)}–{hm(b)}" if pa == pb else f"{pa}{hm(a)}–{pb}{hm(b)}"

def varjyam(months_data, extra_bounds):
    """months_data: list of (y,m,data) ; data[d] has na=(name,time), sr.
    extra_bounds: list of (name, end_datetime) outside the months.
    Returns {(y,m,d): [text,...]}"""
    bounds = list(extra_bounds)
    srs = {}
    for y, m, data in months_data:
        for d, e in sorted(data.items()):
            day = dt.date(y, m, d)
            h, mi = map(int, e["sr"].split(":"))
            sr = dt.datetime.combine(day, dt.time(h, mi)); srs[day] = sr
            for nt in (e["na"], e.get("na2")):
                if not nt: continue
                n, t = nt
                if t == "రోజంతా": continue
                bounds.append((n, parse_t(t, day, sr)))
    bounds = sorted(set(bounds), key=lambda x: x[1])
    out = {}
    days = sorted(srs)
    for i in range(1, len(bounds)):
        n, end = bounds[i]; start = bounds[i-1][1]
        dur = (end - start).total_seconds() / 60
        for g in TYAJYA.get(n, []):
            vs = start + dt.timedelta(minutes=dur * g / 60); ve = vs + dt.timedelta(minutes=dur * 4 / 60)
            # assign to Telugu day (sunrise to next sunrise)
            for k, day in enumerate(days):
                nxt = srs[days[k+1]] if k + 1 < len(days) else srs[day] + dt.timedelta(days=1)
                if srs[day] <= vs < nxt:
                    out.setdefault((day.year, day.month, day.day), []).append(rng(vs, ve)); break
    return out

def _p(s):
    h, m = map(int, s.split(":")); return h, m

def weekday_ranges(months_data):
    """min start - max end per weekday for rahu, yama, durmuhurtham slots"""
    acc = {}
    for y, m, data in months_data:
        for d, e in data.items():
            wd = (dt.date(y, m, d).weekday() + 1) % 7
            items = [("ra", 0, e["ra"]), ("ya", 0, e["ya"])] + [("du", k, v) for k, v in enumerate(e["du"])]
            for key, k, v in items:
                a, b = v.split("–")
                (h1, m1), (h2, m2) = _p(a), _p(b)
                night = (key == "du" and wd == 2 and k == 1)
                H1 = h1 + 12 if ((1 <= h1 <= 5 and not (h1 == 5 and m1 >= 40)) or night) else h1
                s = H1 * 60 + m1
                e2 = None
                for H in (h2, h2 + 12, h2 + 24):
                    if s < H * 60 + m2 <= s + 200: e2 = H * 60 + m2; break
                acc.setdefault((wd, key, k), []).append((s, e2))
    res = {}
    base = dt.datetime(2000, 1, 1)
    for (wd, key, k), v in acc.items():
        s = min(x[0] for x in v); e = max(x[1] for x in v)
        res.setdefault(wd, {}).setdefault(key, []).append((k, rng(base + dt.timedelta(minutes=s), base + dt.timedelta(minutes=e))))
    for wd in res:
        for key in res[wd]: res[wd][key] = [t for _, t in sorted(res[wd][key])]
    return res
