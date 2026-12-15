#!/usr/bin/env python3
"""
Check the calendar data files against text copied from the portal month pages.

1. For each month save the portal values to  portal/<YEAR>/MM.txt  one line per day:
       DAY | tithi + end time | nakshatram + end time | rahu kalam | durmuhurtham | festivals
   (two values in one field are separated by ';', e.g. two tithis on one day)
   Example line:
       1 శుక్ర | నవమి మ. 1:10 వరకు | చిత్త సా. 5:29 వరకు | ఉ. 10:56 – మ. 12:20 | ఉ. 9:00 – 9:44; మ. 12:42 – 1:26 | నూతన సంవత్సరం
2. Run:  python tools/verify_against_portal.py config_2028.py
   It prints every day where tithi / nakshatram / rahu / durmuhurtham / festival differ.
"""
import importlib.util, os, re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "engine"))
import calpage

def times(s): return re.findall(r"\d{1,2}:\d{2}", s)

def main(cfgfile):
    spec = importlib.util.spec_from_file_location("c", cfgfile); cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
    calpage.DATA_DIR = str(HERE / cfg.DATA_DIR)
    pdir = HERE / "portal" / str(cfg.YEAR)
    total = 0
    for m in range(1, 13):
        f = pdir / f"{m:02d}.txt"
        if not f.exists(): print(f"{m:02d}: no portal file {f}"); continue
        D = calpage.load(m)
        for ln in f.read_text(encoding="utf-8").splitlines():
            p = [x.strip() for x in ln.split("|")]
            if len(p) < 6: continue
            d = int(p[0].split()[0]); e = D[d]; issues = []
            for lab, fld, keys in (("tithi", p[1], ("ti", "ti2")), ("nakshatram", p[2], ("na", "na2"))):
                mine = " ".join(f"{e[k][0]} {e[k][1]}" for k in keys if e.get(k))
                for part in fld.split(";"):
                    w = [x for x in part.split() if x not in ("బహుళ", "శుక్ల")]
                    if not w: continue
                    t = times(part)
                    if w[0] not in mine: issues.append(f"{lab} name: portal '{part.strip()}' / calendar '{mine}'")
                    elif t and t[0] not in mine and not ("(" in part and "రోజంతా" in mine):
                        issues.append(f"{lab} time: portal '{part.strip()}' / calendar '{mine}'")
            if times(p[3]) != times(e["ra"]): issues.append(f"rahu: portal {p[3]} / calendar {e['ra']}")
            pd, md = times(p[4]), times(" ".join(e["du"]))
            if sorted(pd) != sorted(md) and not (len(pd) == 4 and pd[1] == pd[2] and md == [pd[0], pd[3]]):
                issues.append(f"durmuhurtham: portal {p[4]} / calendar {e['du']}")
            pf = "" if p[5] in ("-", "") else p[5]
            if bool(pf) != bool(e["fe"]): issues.append(f"festival: portal '{pf or '—'}' / calendar '{e['fe'] or '—'}'")
            for i in issues: print(f"{cfg.YEAR}-{m:02d}-{d:02d}  {i}")
            total += len(issues)
    print("differences:", total, "(festival text may be shortened on purpose — check those by eye)")

if __name__ == "__main__":
    main(sys.argv[1])
