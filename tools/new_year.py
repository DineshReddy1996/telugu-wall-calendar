#!/usr/bin/env python3
"""
Start a new year:   python tools/new_year.py 2028

Creates
  data/2028/m01..m12.txt  s01..s12.txt  v01..v12.txt   (one line per date, values to fill in)
  config_2028.py                                     (copy of the latest config with YEAR changed;
                                                       you still must update tm / hol / fest / extra)
Existing files are never overwritten.
"""
import calendar, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent.parent
WD = ["సోమ", "మంగళ", "బుధ", "గురు", "శుక్ర", "శని", "ఆది"]

def main(year):
    d = HERE / "data" / str(year); d.mkdir(parents=True, exist_ok=True)
    for m in range(1, 13):
        n = calendar.monthrange(year, m)[1]
        files = {
            f"m{m:02d}.txt": [f"{i} | TITHI, మ. 0:00 | NAKSHATRAM, సా. 0:00 | 0:00 – 0:00 | 0:00 – 0:00 | -" for i in range(1, n+1)],
            f"s{m:02d}.txt": [f"{i:02d} | 6:00 | 6:00 | 0:00 – 0:00" for i in range(1, n+1)],
            f"v{m:02d}.txt": [f"{i}|" for i in range(1, n+1)],
        }
        for fn, lines in files.items():
            p = d / fn
            if not p.exists(): p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cfgs = sorted(HERE.glob("config_*.py"))
    new = HERE / f"config_{year}.py"
    if cfgs and not new.exists():
        s = cfgs[-1].read_text(encoding="utf-8")
        old = re.search(r"YEAR = (\d{4})", s).group(1)
        s = s.replace(f"YEAR = {old}", f"YEAR = {year}").replace(f'data/{old}', f'data/{year}')
        new.write_text("# TODO: update tm / hol / fest / extra / sam for every page before building!\n" + s, encoding="utf-8")
    print("created", d, "and", new.name)

if __name__ == "__main__":
    main(int(sys.argv[1]))
