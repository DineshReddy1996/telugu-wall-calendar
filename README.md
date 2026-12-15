# 🗓️ Telugu Wall Calendar Generator

**Print-ready Telugu wall calendar (290 × 440 mm, 6 pages, 2 months per page) with full panchangam:
tithi, nakshatram, varjyam, rahu kalam, yamagandam, durmuhurtham and festivals. It comes with 6 colour themes.**

It was built for **Dr. Mulagondla Harsha Vardhan Reddy**, MBBS, MS Ortho (AIIMS), Consultant Orthopaedic,
Joint Replacement & Arthroscopy Surgeon, at **Brinda Multi Speciality Hospital, Kothapeta, Guntur**. It produced the 2027 edition.
You can use it to make your own calendar for any year.

---

## ✨ Features

- **Six themed pages:** Royal Navy Gold, Emerald Heritage, Maroon Temple, Peacock Teal,
  Saffron Sunrise and Royal Purple. Each page has its own colours, header style, year badge and border motif.
- **Full panchangam in every date box:**
  - తి = tithi, with end time
  - న = nakshatram, with end time
  - వ = varjyam
  - Two tithis or two nakshatrams in one day, and రోజంతా (whole-day) values, are handled automatically.
- **Weekday column:** the earliest-to-latest range of రాహుకాలం, యమగండం and దుర్ముహూర్తం for each weekday of the month.
- **Festivals and holidays:**
  - Festivals are highlighted in the date boxes, and Ekadashi days get their own colour.
  - Holidays are printed in red.
  - A పండుగలు (festivals) card lists the month's festivals.
  - New moon and full moon icons are shown on those days.
- **Automatic text fitting:** long festival names and busy days shrink to fit their box, so nothing overflows.
- **Print-ready output:**
  - vector PDFs, so text and borders stay sharp at any size
  - optional flattened 600 dpi and 900 dpi PDFs
  - JPG previews
- **Easy next year:** change one config file, add the year's data, and rebuild.

---

## 🖼️ Top sections (one per page)

Each page starts with a devotional image next to a health message:

![Top sections of all six pages](Telugu_Calendar_Kit/docs/images/top_sections.jpg)

| Page | God | Health topic |
|---|---|---|
| 1 · Jan–Feb | శ్రీ గణేశ | మోకాలి మార్పిడి (knee replacement) |
| 2 · Mar–Apr | శివ పార్వతి కుటుంబం | క్రీడా గాయాలు / ఆర్థ్రోస్కోపీ (sports injuries / arthroscopy) |
| 3 · May–Jun | శ్రీ సరస్వతి | భుజం శస్త్రచికిత్స (shoulder surgery) |
| 4 · Jul–Aug | శ్రీ రామ పట్టాభిషేకం | ఎముకల విరుగుళ్లు / ట్రామా (fractures / trauma) |
| 5 · Sep–Oct | శ్రీ హనుమాన్ | మెడ & నడుము నొప్పి (neck and back pain) |
| 6 · Nov–Dec | శ్రీ లక్ష్మి | పిల్లల ఎముకల చికిత్స (children's fractures) |

## 🏥 Bottom section (the same on every page)

This section shows the hospital, doctor, services, Sunday clinic and emergency contact. It is recoloured to match each page's theme.

![Bottom section](Telugu_Calendar_Kit/docs/images/bottom_section.jpg)

---

## 🚀 How to use

### 1. Install (one time)

```bash
git clone https://github.com/<your-username>/telugu-wall-calendar.git
cd telugu-wall-calendar
pip install -r requirements.txt
playwright install chromium
```

You also need **Poppler** (`pdftoppm`):

| System | How to install |
|---|---|
| Windows | Download Poppler and add its `bin` folder to PATH |
| macOS | `brew install poppler` |
| Linux | `sudo apt install poppler-utils` |

### 2. Build the calendar

```bash
python build_calendar.py config_2027.py                  # all 6 pages
python build_calendar.py config_2027.py --pages 1,4      # only pages 1 and 4
python build_calendar.py config_2027.py --dpi 600,900    # also flattened 600 / 900 dpi PDFs
```

The output is saved in `output/2027/`:

```
Calendar_2027_Page1_Jan_Feb.pdf … Calendar_2027_Page6_Nov_Dec.pdf   ← send these to the printer
Calendar_2027_All_6_Pages.pdf                                        ← all pages in one file
preview/*.jpg                                                        ← quick previews
dpi600/  dpi900/                                                     ← only if you used --dpi
```

### 3. Make next year's calendar (for example 2028)

```bash
python tools/new_year.py 2028
```

This creates `data/2028/` with one line per date to fill in, and a `config_2028.py`.

**a) Fill in the data from the panchangam portal.** The month pages are at
`https://telugusampada.com/calendar/2028/january`, and the day pages are at
`https://telugusampada.com/calendar/day/2028-01-01`.

| File | What goes in it | Example line |
|---|---|---|
| `mMM.txt` | Tithi, nakshatram, rahu kalam, durmuhurtham and the festival text for the date box | `1 \| నవమి, మ. 1:10 \| చిత్త, సా. 5:29 \| 10:56 – 12:20 \| 9:00 – 9:44 · 12:42 – 1:26 \| నూతన సంవత్సరం` |
| `sMM.txt` | Sunrise, sunset and yamagandam | `01 \| 6:46 \| 5:53 \| 3:06 – 4:30` |
| `vMM.txt` | Varjyam (empty = వర్జ్యం లేదు) | `2\|ఉ.8:10–9:51;రా.12:26–2:13` |

How to write the values:

- **Two tithis or nakshatrams in one day:** separate them with `;`.
- **A whole-day tithi or nakshatram:** write `రోజంతా` as the time.
- **Two durmuhurtham slots:** separate them with ` · `.
- **No festival:** write `-`.

**b) Edit `config_2028.py`.** For every page, update these fields:

| Field | What it is |
|---|---|
| `tm` | The Telugu year and masam line under the month name |
| `hol` | Dates printed in red. Sundays are red automatically. |
| `fest` | The పండుగలు list |
| `sam` | Page 1 only: the year name text |

You can also change `theme` and `badge` for any page.

**c) Check the data against the portal (recommended).** Save the portal month values to
`portal/2028/01.txt` … `12.txt`, then run:

```bash
python tools/verify_against_portal.py config_2028.py
```

It lists every date where the data does not match the portal.

**d) Build:**

```bash
python build_calendar.py config_2028.py --dpi 600
```

### 4. Change the top or bottom section (optional)

**Bottom section** (doctor, hospital, phone numbers):

1. Edit `design_src/strip_common85.py`.
2. Run `python strip_common85.py` inside `design_src/`.
3. It rewrites `design/strip_250.html`.

**Top sections** (pictures and messages):

1. Edit `design_src/top_pN.py`.
2. Run it.
3. Run `python make_tall.py`.
4. It rewrites `design/top_pN_t.html`.

---

## 📁 Project structure

```
build_calendar.py        main script: renders sections, builds pages, exports PDFs
config_2027.py           everything that changes each year
engine/calpage.py        page layout: grid, weekday column, festival card, borders, badges, auto-fit
engine/panch.py          weekday ranges and backup varjyam calculation
engine/fonts/            Noto Sans Telugu (embedded in the PDFs)
themes/themeB…F.py       colour themes for pages 2–6 (page 1 = Royal Navy Gold)
design/                  ready-to-use top sections (6) and the common bottom section
design_src/              scripts + images that generate the design/ files
data/2027/               2027 panchangam data (checked against the portal for all 365 days)
portal/2027/             portal month values used for that check
tools/                   new_year.py, verify_against_portal.py
docs/images/             pictures used in this README
```

---

## 📄 Full view: one page

Page 1, January–February 2027 (Royal Navy Gold):

![Page 1 full view](Telugu_Calendar_Kit/docs/images/page1_full.jpg)

## 📚 All six pages

![All six pages](Telugu_Calendar_Kit/docs/images/all_six_pages.jpg)

---

## 📝 Notes

- **Page size and placement:** the page is 290 × 440 mm. The top section is placed at 260 × 124 mm and the bottom section at 260 × 90 mm.
- **Data source:** panchangam data comes from [telugusampada.com](https://telugusampada.com). The times are for Hyderabad. Please check their terms before republishing the data.
- **Festival check:** have a purohit check the festival list before printing.
- **Images:** check the licence of each image before reusing it in your own calendar.

## 🙏 Credits

The calendar was designed for Dr. Mulagondla Harsha Vardhan Reddy, Brinda Multi Speciality Hospital, Guntur.
Phone: +91 9581333363 / +91 9642333363 · Emergency: +91 9154XXX183 · Email: harsha.healthdesk@gmail.com
