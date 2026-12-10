"""Gera as demonstrações visuais do portfólio em EN, PT e ES (dados 100% fictícios).

Uso: python tools/build_visuals.py   -> assets/projects/<nome>.<idioma>.svg
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from visuals.core import (C, Svg, arrow, card, check, donut, fmt, frame, hbars, kpi, legend, node,  # noqa: E402
                          pill, status_dot, est_width)
from visuals.strings import TR  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "assets" / "projects"
LANGS = ("en", "pt", "es")
MONTHS = {"en": "JFMAMJJASOND", "pt": "JFMAMJJASOND", "es": "EFMAMJJASOND"}


class Ctx:
    def __init__(self, lang):
        self.lang = lang

    def __call__(self, s):
        if self.lang == "en":
            return s
        if s not in TR:
            raise KeyError(f"tradução ausente: {s!r}")
        return TR[s][0 if self.lang == "pt" else 1]


def base(_, app, view, sub=None):
    svg = Svg(_(view), _("Conceptual demonstration with fictional data. Not a real system screen."))
    frame(svg, _(app), _(view), _("Demo · fictional data"), _(sub) if sub else None)
    return svg


# ======================= VEÍCULOS (Chassis) =======================

def vehicle_summary(_):
    s = base(_, "Vehicle operations", "Traceability summary", "Updated today, 09:00")
    card(s, 80, 182, 640, 300, C["white"])
    s.text(108, 222, _("Vehicle"), 14, C["muted"], bold=True, upper=True, spacing=1)
    s.text(108, 278, "VEH-00042", 50, C["ink"], serif=True)
    pill(s, 692, 270, _("In transit"), C["rose"], C["magenta"], 16, anchor="end")
    s.text(108, 312, _("Heavy tractor 6x2 · 2021"), 18, C["muted"])
    for i, (lab, val) in enumerate([("Current location", "North Yard"), ("Destination", "West Partner"),
                                    ("Responsible", "Operations team")]):
        x = 108 + i * 202
        card(s, x, 342, 186, 108)
        s.text(x + 18, 376, _(lab), 13, C["muted"], bold=True, upper=True, spacing=0.6, max_w=152)
        s.text(x + 18, 420, _(val), 20, C["ink"], bold=True, max_w=152)
    card(s, 740, 182, 380, 300, C["white"])
    s.text(766, 222, _("Documents"), 14, C["muted"], bold=True, upper=True, spacing=1)
    donut(s, 930, 340, 82, [(3, C["teal2"]), (1, C["mist"])], "75%", _("3 of 4 checks"), width=26)
    steps = [("Received", "Day 1", "done"), ("Inspected", "Day 2", "done"), ("In transit", "Day 3", "now"),
             ("Delivered", "Next", "todo")]
    s.line(150, 560, 1050, 560, C["line"], 4)
    s.line(150, 560, 750, 560, C["teal2"], 4)
    for i, (lab, day, st) in enumerate(steps):
        x = 150 + i * 300
        col = {"done": C["teal2"], "now": C["magenta"], "todo": C["white"]}[st]
        s.circle(x, 560, 18, col, stroke=C["teal2"] if st == "todo" else None, sw=3)
        if st == "done":
            s.path(f"M{x - 7} 560l5 5 9-10", stroke=C["white"], sw=3)
        s.text(x, 612, _(lab), 19, C["ink"] if st != "todo" else C["muted"], bold=True, anchor="middle", max_w=250)
        s.text(x, 640, _(day), 15, C["muted"], anchor="middle")
    return s


def vehicle_search(_):
    s = base(_, "Vehicle operations", "Search and consultation")
    s.rect(80, 180, 1040, 66, C["paper"], rx=33, stroke=C["teal2"], sw=2)
    s.circle(122, 213, 12, stroke=C["teal2"], sw=3)
    s.line(131, 222, 140, 231, C["teal2"], 3)
    s.text(160, 221, "VEH-000", 22, C["ink"], bold=True)
    s.text(1090, 220, _("Search by vehicle ID, model or location"), 16, C["muted"], anchor="end", max_w=700)
    x = 80
    for i, f in enumerate(["All", "In yard", "In transit", "Delivered", "Under review"]):
        w = pill(s, x, 292, _(f), C["teal"] if i == 0 else C["mist"], C["white"] if i == 0 else C["ink"], 15)
        x += w + 12
    cols = [96, 290, 560, 790, 980]
    s.rect(80, 318, 1040, 50, C["teal"], rx=12)
    for cx, h in zip(cols, ["Vehicle ID", "Model", "Location", "Status", "Updated"]):
        s.text(cx, 350, _(h), 14, C["white"], bold=True, upper=True, spacing=0.8, max_w=180)
    rows = [("VEH-00042", "Heavy tractor 6x2", "North Yard", "In transit", "Today 09:00"),
            ("VEH-00038", "Rigid truck 8x4", "South Yard", "In yard", "Today 08:42"),
            ("VEH-00031", "Heavy tractor 6x4", "West Partner", "Delivered", "Yesterday"),
            ("VEH-00027", "Medium truck 4x2", "North Yard", "In yard", "Yesterday"),
            ("VEH-00019", "Rigid truck 6x2", "Workshop", "Under review", "2 days ago")]
    colors = {"In transit": (C["rose"], C["magenta"]), "In yard": (C["mist"], C["teal2"]),
              "Delivered": ("#d7ebe5", C["teal"]), "Under review": (C["amber"], "#8a5a00")}
    for i, r in enumerate(rows):
        y = 368 + i * 56
        if i % 2:
            s.rect(80, y, 1040, 56, C["soft"])
        s.text(cols[0], y + 35, r[0], 18, C["ink"], bold=True)
        s.text(cols[1], y + 35, _(r[1]), 17, C["ink"], max_w=250)
        s.text(cols[2], y + 35, _(r[2]), 17, C["ink"], max_w=210)
        bg, fg = colors[r[3]]
        pill(s, cols[3], y + 36, _(r[3]), bg, fg, 14)
        s.text(cols[4], y + 35, _(r[4]), 16, C["muted"], max_w=130)
    return s


def vehicle_timeline(_):
    s = base(_, "Vehicle operations", "Transfer and event history")
    card(s, 80, 182, 460, 460, C["paper"])
    s.text(108, 222, _("Transfer"), 14, C["muted"], bold=True, upper=True, spacing=1)
    s.circle(140, 280, 16, C["teal2"])
    s.text(172, 276, _("Origin"), 13, C["muted"], bold=True, upper=True)
    s.text(172, 300, _("North Yard"), 22, C["ink"], bold=True)
    s.line(140, 300, 140, 420, C["teal2"], 3, dash="6 8")
    s.circle(140, 360, 10, C["magenta"])
    s.text(172, 366, _("In transit · Day 3"), 16, C["magenta"], bold=True)
    s.circle(140, 440, 16, C["white"], stroke=C["teal2"], sw=3)
    s.text(172, 436, _("Destination"), 13, C["muted"], bold=True, upper=True)
    s.text(172, 460, _("West Partner"), 22, C["ink"], bold=True)
    for i, (lab, val) in enumerate([("Requested by", "Commercial team"), ("Expected arrival", "Day 4"),
                                    ("Route", "Regional")]):
        y = 520 + i * 38
        s.text(108, y, _(lab), 15, C["muted"])
        s.text(512, y, _(val), 16, C["ink"], bold=True, anchor="end", max_w=200)
    s.text(580, 222, _("Event history"), 14, C["muted"], bold=True, upper=True, spacing=1)
    events = [("Day 3 · 08:10", "Transfer started", C["magenta"]), ("Day 2 · 16:30", "Inspection completed", C["teal2"]),
              ("Day 2 · 09:15", "Documents checked", C["teal2"]), ("Day 1 · 14:00", "Vehicle received", C["teal2"]),
              ("Day 1 · 13:20", "Stock entry recorded", C["teal2"])]
    s.line(604, 262, 604, 618, C["line"], 3)
    for i, (when, what, col) in enumerate(events):
        y = 262 + i * 89
        s.circle(604, y, 11, col)
        card(s, 632, y - 30, 488, 66, C["white"])
        s.text(652, y - 4, _(what), 19, C["ink"], bold=True, max_w=300)
        s.text(652, y + 22, _(when), 14, C["muted"])
    return s


def vehicle_documents(_):
    s = base(_, "Vehicle operations", "Document follow-up")
    card(s, 80, 182, 380, 400, C["paper"])
    donut(s, 270, 350, 100, [(3, C["teal2"]), (1, C["amber"])], "3/4", _("Checks complete"), width=30)
    legend(s, 120, 540, [(_("Done"), C["teal2"]), (_("Pending"), C["amber"])], size=15)
    items = [("Registration data reviewed", True), ("Inspection scheduled", True), ("Transfer form issued", True),
             ("Final validation", False)]
    for i, (lab, ok) in enumerate(items):
        y = 182 + i * 100
        card(s, 490, y, 630, 84, C["white"])
        check(s, 530, y + 42, ok, 16)
        s.text(562, y + 49, _(lab), 21, C["ink"], bold=True, max_w=360)
        pill(s, 1096, y + 50, _("Done") if ok else _("Pending"),
             "#d7ebe5" if ok else C["amber"], C["teal"] if ok else "#8a5a00", 15, anchor="end")
    s.rect(80, 600, 1040, 46, C["mist"], rx=12)
    s.text(100, 630, _("Generic component: no official documents or real records are shown."), 16, C["muted"],
           max_w=1000)
    return s


# ======================= KAIZEN =======================

def kaizen_overview(_):
    s = base(_, "Kaizen portfolio", "Portfolio overview", "Year 2026 · fictional values")
    for i, (lab, val, col) in enumerate([("Initiatives", "24", C["ink"]), ("Completed", "15", C["teal2"]),
                                         ("In progress", "6", C["magenta"]), ("Awaiting validation", "3", C["gold"])]):
        kpi(s, 80 + i * 265, 182, 245, 120, _(lab), val, col)
    card(s, 80, 324, 640, 322, C["white"])
    s.text(106, 364, _("By focus area"), 15, C["muted"], bold=True, upper=True, spacing=1)
    hbars(s, 106, 412, 200, 300, [(_("Customer"), 7, C["teal2"]), (_("People"), 6, C["sage"]),
                                  (_("Process"), 8, C["magenta"]), (_("Sustainability"), 3, C["gold"])], 8, row=58,
          size=18)
    card(s, 740, 324, 380, 322, C["teal"])
    s.text(766, 364, _("By Kaizen type"), 15, "#d8e5e1", bold=True, upper=True, spacing=1)
    donut(s, 930, 488, 86, [(14, C["sage"]), (10, C["rose"])], "24", _("Initiatives"), width=26,
          center_color=C["white"], sub_color="#d8e5e1")
    legend(s, 790, 620, [(_("Quick"), C["sage"]), (_("Standard"), C["rose"])], size=15)
    s.parts[-1] = s.parts[-1].replace(C["muted"], "#d8e5e1")
    s.parts[-3] = s.parts[-3].replace(C["muted"], "#d8e5e1")
    return s


def kaizen_map(_):
    s = base(_, "Kaizen portfolio", "Initiative selection and contribution map")
    card(s, 80, 182, 330, 462, C["paper"])
    s.text(104, 220, _("Initiatives"), 14, C["muted"], bold=True, upper=True, spacing=1)
    names = ["Digital handover checklist", "Shared colour reference", "Faster quote follow-up",
             "Archive digitalisation", "Partner instruction guide", "Yard visit routine"]
    for i, n in enumerate(names):
        y = 244 + i * 64
        sel = i == 2
        s.rect(96, y, 298, 52, C["teal"] if sel else C["white"], rx=10, stroke=None if sel else C["line"])
        status_dot(s, 118, y + 26, C["magenta"] if sel else C["sage"])
        s.text(136, y + 32, _(n), 16, C["white"] if sel else C["ink"], bold=sel, max_w=245)
    pillars = ["Customer", "People", "Process", "Sustainability"]
    dims = ["Quality", "Speed", "Cost", "Engagement"]
    x0, y0, cw, rh = 590, 250, 132, 92
    for j, p in enumerate(pillars):
        s.text(x0 + j * cw + cw / 2, 222, _(p), 15, C["ink"], bold=True, anchor="middle", max_w=cw - 8)
    vals = [[3, 1, 4, 0], [2, 4, 3, 1], [0, 2, 3, 2], [4, 3, 1, 1]]
    hi = {(1, 0), (1, 2), (0, 2)}
    for i, d in enumerate(dims):
        y = y0 + i * rh
        s.text(x0 - 18, y + rh / 2 + 6, _(d), 16, C["muted"], bold=True, anchor="end", max_w=150)
        for j in range(4):
            x = x0 + j * cw
            s.rect(x + 4, y + 4, cw - 8, rh - 8, C["soft"], rx=10)
            v = vals[i][j]
            if v:
                col = C["magenta"] if (i, j) in hi else C["sage"]
                s.circle(x + cw / 2, y + rh / 2, 8 + v * 7, col)
    legend(s, 440, 650, [(_("Selected initiative"), C["magenta"]), (_("Portfolio"), C["sage"])], size=14)
    return s


def kaizen_diagnosis(_):
    s = base(_, "Kaizen portfolio", "Diagnosis and improvement narrative")
    cols = [("Before", "Information spread across e-mails and spreadsheets", C["rose"], C["magenta"]),
            ("Improvement", "Single checklist with clear owners and steps", C["mist"], C["teal2"]),
            ("Result", "Faster, traceable and standard handover", "#d7ebe5", C["teal"])]
    for i, (lab, body, bg, fg) in enumerate(cols):
        x = 80 + i * 356
        s.rect(x, 182, 328, 230, bg, rx=18)
        s.text(x + 26, 224, _(lab), 15, fg, bold=True, upper=True, spacing=1.2)
        words, line, lines = _(body).split(), "", []
        for w in words:
            if est_width(line + " " + w, 24, True) > 280:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        lines.append(line)
        for k, ln in enumerate(lines[:4]):
            s.text(x + 26, 272 + k * 34, ln, 24, C["ink"], bold=True)
        if i < 2:
            arrow(s, x + 332, 297, x + 352, 297)
    metrics = [("Handover lead time", "5", "2", "days"), ("Rework per month", "6", "1", "cases")]
    for i, (lab, a, b, unit) in enumerate(metrics):
        x = 80 + i * 530
        card(s, x, 436, 510, 120, C["white"])
        s.text(x + 24, 472, _(lab), 15, C["muted"], bold=True, upper=True, spacing=0.8, max_w=460)
        s.text(x + 24, 530, a, 44, C["magenta"], bold=True)
        arrow(s, x + 80, 516, x + 150, 516)
        s.text(x + 166, 530, b, 44, C["teal2"], bold=True)
        s.text(x + 220, 530, _(unit), 20, C["muted"])
    s.text(80, 590, _("Illustrative values for demonstration only."), 15, C["muted"], italic=True)
    x = 80
    for step in ["Plan", "Do", "Check", "Act"]:
        w = pill(s, x, 636, _(step), C["teal"], C["white"], 16)
        x += w + 14
    return s


def kaizen_pipeline(_):
    s = base(_, "Kaizen portfolio", "Improvement pipeline")
    lanes = [("Planned", C["muted"], ["Yard visit routine", "Supplier feedback loop"]),
             ("In development", C["magenta"], ["Faster quote follow-up", "Partner instruction guide",
                                               "Digital handover checklist"]),
             ("Awaiting validation", C["gold"], ["Shared colour reference", "Visit report template"]),
             ("Completed", C["teal2"], ["Archive digitalisation", "Weekly KPI review", "Onboarding guide"])]
    owners = ["A.R.", "M.T.", "J.L.", "C.S.", "P.O.", "R.N.", "L.M.", "E.F.", "D.V.", "S.K."]
    k = 0
    for i, (lab, col, cards) in enumerate(lanes):
        x = 80 + i * 265
        s.rect(x, 182, 245, 464, C["soft"], rx=16)
        s.rect(x, 182, 245, 6, col, rx=3)
        s.text(x + 20, 222, _(lab), 15, C["ink"], bold=True, upper=True, spacing=0.6, max_w=170)
        s.text(x + 225, 222, str(len(cards)), 18, col, bold=True, anchor="end")
        for j, c in enumerate(cards):
            y = 244 + j * 128
            card(s, x + 14, y, 217, 112, C["white"])
            words, line, lines = _(c).split(), "", []
            for w in words:
                if est_width(line + " " + w, 15, True) > 190:
                    lines.append(line)
                    line = w
                else:
                    line = (line + " " + w).strip()
            lines.append(line)
            for m, ln in enumerate(lines[:3]):
                s.text(x + 30, y + 30 + m * 20, ln, 15, C["ink"], bold=True)
            s.circle(x + 44, y + 88, 13, col)
            s.text(x + 44, y + 93, owners[k % len(owners)][0], 13, C["white"], bold=True, anchor="middle")
            s.text(x + 66, y + 93, owners[k % len(owners)], 14, C["muted"])
            k += 1
    return s


# ======================= ANALYTICS =======================

def analytics_performance(_):
    s = base(_, "Commercial analytics", "Performance overview", "Last 12 months · fictional")
    lang = _.lang
    kp = [("Revenue index", "112", C["teal2"], _("+8% vs target")),
          ("Leads", fmt(1240, lang), C["ink"], _("+12% vs last year")),
          ("Conversion", fmt(18.4, lang, 1) + "%", C["magenta"], "+" + fmt(1.6, lang, 1) + " p.p."),
          ("NPS", "72", C["gold"], _("Customer satisfaction"))]
    for i, (lab, val, col, note) in enumerate(kp):
        kpi(s, 80 + i * 265, 182, 245, 132, _(lab), val, col, note)
    card(s, 80, 334, 680, 312, C["white"])
    s.text(106, 372, _("Actual vs target"), 15, C["muted"], bold=True, upper=True, spacing=1)
    legend(s, 470, 372, [(_("Actual"), C["teal2"]), (_("Target"), C["gold"])], size=14)
    act = [62, 66, 64, 70, 73, 71, 76, 79, 77, 83, 86, 90]
    tgt = [65, 66, 67, 68, 70, 71, 73, 74, 76, 78, 80, 82]
    x0, y0, w, h = 120, 410, 600, 190

    def pts(v):
        return " ".join(f"{x0 + i * w / 11:.1f},{y0 + h - (val - 55) / 40 * h:.1f}" for i, val in enumerate(v))
    for g in range(4):
        s.line(x0, y0 + g * h / 3, x0 + w, y0 + g * h / 3, C["mist"], 1)
    s.path("M" + pts(tgt).replace(" ", " L"), stroke=C["gold"], sw=3)
    s.add(f'<polyline points="{pts(act)}" fill="none" stroke="{C["teal2"]}" stroke-width="5" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')
    for i, m in enumerate(MONTHS[lang]):
        s.text(x0 + i * w / 11, y0 + h + 28, m, 14, C["muted"], anchor="middle")
    card(s, 780, 334, 340, 312, C["teal"])
    s.text(806, 372, _("Period comparison"), 15, "#d8e5e1", bold=True, upper=True, spacing=1, max_w=290)
    cats = [("Region A", 58, 71), ("Region B", 64, 62), ("Region C", 40, 55)]
    for i, (c, a, b) in enumerate(cats):
        y = 418 + i * 72
        s.text(806, y, _(c), 16, C["white"], bold=True)
        s.rect(806, y + 12, 280 * a / 75, 14, "#5f8f8a", rx=7)
        s.rect(806, y + 32, 280 * b / 75, 14, C["rose"], rx=7)
    legend(s, 806, 628, [(_("Previous"), "#5f8f8a"), (_("Current"), C["rose"])], size=14)
    s.parts[-1] = s.parts[-1].replace(C["muted"], "#d8e5e1")
    s.parts[-3] = s.parts[-3].replace(C["muted"], "#d8e5e1")
    return s


def analytics_leads(_):
    s = base(_, "Commercial analytics", "Lead flow, channels and regions")
    lang = _.lang
    card(s, 80, 182, 500, 464, C["white"])
    s.text(106, 220, _("Lead funnel"), 15, C["muted"], bold=True, upper=True, spacing=1)
    stages = [("Leads", 1240, C["teal"]), ("Qualified", 610, C["teal2"]), ("Proposal", 290, C["sage"]),
              ("Won", 128, C["magenta"])]
    for i, (lab, v, col) in enumerate(stages):
        y = 248 + i * 96
        w = 420 - i * 80
        x = 330 - w / 2
        s.path(f"M{x} {y}h{w}l-40 80h{-w + 80}z", fill=col)
        s.text(330, y + 38, _(lab), 17, C["white"], bold=True, anchor="middle")
        s.text(330, y + 64, fmt(v, lang), 20, C["white"], bold=True, anchor="middle")
    card(s, 600, 182, 520, 220, C["paper"])
    s.text(626, 220, _("By channel"), 15, C["muted"], bold=True, upper=True, spacing=1)
    hbars(s, 626, 256, 150, 250, [(_("Website"), 420, C["teal2"]), (_("Events"), 310, C["sage"]),
                                  (_("Partners"), 280, C["magenta"]), (_("Referrals"), 230, C["gold"])], 420,
          row=38, size=15, value_fmt=lambda v: fmt(v, lang))
    card(s, 600, 422, 520, 224, C["paper"])
    s.text(626, 460, _("By region"), 15, C["muted"], bold=True, upper=True, spacing=1)
    regs = [("North", 180), ("South", 340), ("East", 260), ("West", 290), ("Centre", 170)]
    for i, (r, v) in enumerate(regs):
        x = 640 + i * 94
        hh = v / 340 * 120
        s.rect(x, 600 - hh, 54, hh, C["magenta"] if v == 340 else C["teal2"], rx=8)
        s.text(x + 27, 594 - hh, fmt(v, lang), 14, C["ink"], bold=True, anchor="middle")
        s.text(x + 27, 626, _(r), 14, C["muted"], anchor="middle", max_w=88)
    return s


def analytics_segments(_):
    s = base(_, "Commercial analytics", "Segmentation and campaign engagement")
    lang = _.lang
    card(s, 80, 182, 420, 464, C["white"])
    s.text(106, 220, _("Customer segments"), 15, C["muted"], bold=True, upper=True, spacing=1)
    segs = [("Fleet", 38, C["teal"]), ("Regional", 27, C["sage"]), ("Owner-operator", 21, C["magenta"]),
            ("Public sector", 14, C["gold"])]
    donut(s, 290, 380, 96, [(v, c) for _l, v, c in segs], "4", _("segments"), width=34)
    for i, (lab, v, col) in enumerate(segs):
        y = 540 + (i // 2) * 40
        x = 110 + (i % 2) * 200
        s.rect(x, y - 12, 14, 14, col, rx=4)
        s.text(x + 22, y, f"{_(lab)} {v}%", 15, C["ink"], max_w=170)
    card(s, 520, 182, 600, 464, C["paper"])
    s.text(546, 220, _("Campaign engagement"), 15, C["muted"], bold=True, upper=True, spacing=1)
    cols = [546, 770, 880, 1000]
    s.rect(536, 240, 568, 46, C["teal"], rx=10)
    for x, h in zip(cols, ["Campaign", "Reach", "Engagement", "Conversion"]):
        s.text(x, 270, _(h), 13, C["white"], bold=True, upper=True, spacing=0.5, max_w=100 if x > 546 else 210)
    rows = [("Spring service", 12400, 6.1, 1.9), ("Fleet renewal", 8900, 7.4, 2.6), ("Parts offer", 15200, 4.8, 1.2),
            ("Webinar series", 3600, 11.2, 3.4), ("Dealer open day", 5100, 9.0, 2.9)]
    for i, (c, r, e, cv) in enumerate(rows):
        y = 286 + i * 68
        if i % 2 == 0:
            s.rect(536, y, 568, 68, C["white"], rx=8)
        s.text(cols[0], y + 41, _(c), 17, C["ink"], bold=True, max_w=210)
        s.text(cols[1], y + 41, fmt(r, lang), 17, C["ink"])
        s.rect(cols[2], y + 28, 80, 14, C["mist"], rx=7)
        s.rect(cols[2], y + 28, 80 * e / 12, 14, C["teal2"], rx=7)
        s.text(cols[3], y + 41, fmt(cv, lang, 1) + "%", 17, C["magenta"], bold=True)
    return s


def analytics_decision(_):
    s = base(_, "Commercial analytics", "Target, actual and next actions")
    card(s, 80, 182, 640, 464, C["white"])
    s.text(106, 220, _("Achievement vs target"), 15, C["muted"], bold=True, upper=True, spacing=1)
    cats = [("Category A", 96), ("Category B", 104), ("Category C", 81), ("Category D", 112)]
    for i, (c, v) in enumerate(cats):
        y = 270 + i * 92
        s.text(106, y, _(c), 18, C["ink"], bold=True)
        s.text(694, y, f"{v}%", 20, C["magenta"] if v < 90 else C["teal2"], bold=True, anchor="end")
        s.rect(106, y + 16, 588, 26, C["mist"], rx=6)
        s.rect(106, y + 16, 588 * min(v, 120) / 120, 26, C["magenta"] if v < 90 else C["teal2"], rx=6)
        tx = 106 + 588 * 100 / 120
        s.line(tx, y + 8, tx, y + 50, C["ink"], 3)
    s.text(106 + 588 * 100 / 120, 630, _("Target"), 14, C["ink"], bold=True, anchor="middle")
    card(s, 740, 182, 380, 464, C["teal"])
    s.text(766, 220, _("Insights and actions"), 15, "#d8e5e1", bold=True, upper=True, spacing=1, max_w=330)
    ins = [("Category C below target for 3 periods", "Review follow-up cadence"),
           ("Category D above target", "Share the practice with other teams"),
           ("Region B leads growing", "Reinforce partner coverage")]
    for i, (a, b) in enumerate(ins):
        y = 250 + i * 128
        s.rect(760, y, 340, 112, "#1d4b49", rx=12)
        n = s.wrap(780, y + 30, _(a), 16, 300, 2, 21, color=C["white"], bold=True)
        s.wrap(780, y + 34 + n * 21, "→ " + _(b), 15, 300, 2, 19, color=C["rose"], bold=True)
    return s


# ======================= PREÇOS =======================

PRICE_MODELS = ["Tractor A 6x2", "Tractor B 6x4", "Rigid C 8x4", "Rigid D 6x2", "Medium E 4x2"]


def pricing_overview(_):
    s = base(_, "Pricing intelligence", "Price positioning by model", "Reference month · fictional")
    lang = _.lang
    for i, (lab, val, col) in enumerate([("Models monitored", "48", C["ink"]),
                                         ("Market listings", fmt(1860, lang), C["teal2"]),
                                         ("Network sales", "214", C["gold"]),
                                         ("Gap vs reference", "−" + fmt(4.2, lang, 1) + "%", C["magenta"])]):
        kpi(s, 80 + i * 265, 182, 245, 120, _(lab), val, col)
    card(s, 80, 322, 700, 324, C["white"])
    s.text(106, 360, _("Average price by model (thousand)"), 15, C["muted"], bold=True, upper=True, spacing=0.8,
           max_w=400)
    legend(s, 106, 392, [(_("Market"), C["teal2"]), (_("Reference table"), C["gold"]), (_("Network sales"),
                                                                                         C["magenta"])], size=14)
    vals = [(520, 545, 505), (610, 600, 590), (480, 470, 455), (430, 450, 420), (260, 270, 255)]
    base_y, top = 600, 410
    for g in range(3):
        y = base_y - g * 60
        s.line(106, y, 760, y, C["mist"], 1)
    for i, (m, trio) in enumerate(zip(PRICE_MODELS, vals)):
        x = 126 + i * 128
        for k, (v, col) in enumerate(zip(trio, (C["teal2"], C["gold"], C["magenta"]))):
            hh = (v / 640) * (base_y - top)
            s.rect(x + k * 30, base_y - hh, 26, hh, col, rx=5)
        s.text(x + 42, base_y + 26, _(m), 13, C["ink"], bold=True, anchor="middle", max_w=124)
    card(s, 800, 322, 320, 324, C["teal"])
    s.text(824, 360, _("Market vs reference"), 15, "#d8e5e1", bold=True, upper=True, spacing=0.8, max_w=280)
    gaps = [-4.6, 1.7, 2.1, -4.4, -3.7]
    for i, (m, g) in enumerate(zip(PRICE_MODELS, gaps)):
        y = 404 + i * 50
        s.text(824, y, _(m), 16, C["white"], max_w=170)
        sign = "+" if g > 0 else "−"
        pill(s, 1100, y + 1, f"{sign}{fmt(abs(g), lang, 1)}%", C["rose"] if g < 0 else "#cfe6e0",
             C["magenta"] if g < 0 else C["teal"], 14, anchor="end")
    return s


def pricing_matching(_):
    s = base(_, "Pricing intelligence", "Model standardisation")
    lang = _.lang
    cols = [96, 470, 700, 860]
    s.rect(80, 180, 1040, 48, C["teal"], rx=10)
    for x, h in zip(cols, ["Raw listing title", "Standard model", "Score", "Result"]):
        s.text(x, 210, _(h), 14, C["white"], bold=True, upper=True, spacing=0.6, max_w=220)
    rows = [("TRACTOR-A 460 6X2 2021 SLEEPER", "Tractor A 6x2", 0.93, "Matched"),
            ("TRACT A 6x2 CAB 21 LOW KM", "Tractor A 6x2", 0.88, "Matched"),
            ("RIGID C 8X4 TIPPER 2019", "Rigid C 8x4", 0.91, "Matched"),
            ("RIGID D 2018 CHASSIS", "Rigid D 6x2", 0.71, "Review: missing axle"),
            ("TRUCK 6X2 2020 GOOD CONDITION", "—", 0.64, "Review: unclear model"),
            ("TRAILER 3 AXLE 2017", "—", 0.41, "No match")]
    styles = {"Matched": ("#d7ebe5", C["teal"]), "No match": (C["mist"], C["muted"])}
    for i, (raw, std, sc, res) in enumerate(rows):
        y = 228 + i * 50
        if i % 2:
            s.rect(80, y, 1040, 50, C["soft"])
        s.text(cols[0], y + 32, raw, 15, C["ink"], max_w=360, weight=600)
        s.text(cols[1], y + 32, _(std) if std != "—" else "—", 17, C["ink"], bold=True, max_w=210)
        col = C["teal2"] if sc >= 0.85 else (C["gold"] if sc >= 0.6 else C["muted"])
        s.rect(cols[2], y + 20, 90, 12, C["mist"], rx=6)
        s.rect(cols[2], y + 20, 90 * sc, 12, col, rx=6)
        s.text(cols[2] + 100, y + 31, fmt(sc, lang, 2), 14, C["ink"], bold=True)
        bg, fg = styles.get(res, (C["amber"], "#8a5a00"))
        pill(s, cols[3], y + 33, _(res), bg, fg, 14)
    s.rect(80, 544, 1040, 102, C["mist"], rx=14)
    s.text(104, 574, _("Matching rules"), 14, C["teal"], bold=True, upper=True, spacing=1)
    rules = ["Score ≥ 0.85 with clear margin → match", "Missing axle, year or body → review", "Score < 0.60 → no match"]
    for i, r in enumerate(rules):
        txt = _(r).replace("0.85", fmt(0.85, lang, 2)).replace("0.60", fmt(0.6, lang, 2))
        s.wrap(104 + i * 340, 606, txt, 16, 310, 2, 21, color=C["ink"], bold=True)
    return s


def pricing_pipeline(_):
    s = base(_, "Pricing intelligence", "From sources to decisions")
    srcs = ["Online marketplaces", "Network sales reports", "Reference price table", "Model catalogue"]
    for i, t in enumerate(srcs):
        y = 182 + i * 92
        node(s, 80, y, 250, 74, _(t), fill=C["white"], size=17)
        arrow(s, 334, y + 37, 392, 330)
    s.rect(396, 210, 250, 300, C["teal"], rx=18)
    s.text(521, 252, _("Python routines"), 20, C["white"], bold=True, anchor="middle", max_w=220)
    for i, t in enumerate(["Collect", "Standardise", "Consolidate", "Quote"]):
        pill(s, 521, 298 + i * 48, f"{i + 1} · {_(t)}", "#2a5654", C["white"], 16, anchor="middle")
    s.text(521, 492, _("checkpoints · validation"), 14, "#cfe0dc", anchor="middle", max_w=220)
    chain = [("Versioned bases", "history · atomic replacement"), ("Semantic model", "Power Query · DAX"),
             ("Power BI dashboard", "Deneb visuals")]
    for i, (t, sub) in enumerate(chain):
        y = 190 + i * 112
        node(s, 720, y, 290, 84, _(t), _(sub), fill=C["paper"], size=18)
        if i:
            arrow(s, 865, y - 26, 865, y - 2)
    arrow(s, 650, 330, 716, 232)
    node(s, 720, 530, 290, 84, _("Pricing decisions"), fill=C["magenta"], title_color=C["white"], stroke=C["magenta"],
         size=20)
    arrow(s, 865, 500, 865, 526)
    x = 80
    for t in ["Pause and resume", "Previous version archived", "Shared folder publication"]:
        w = pill(s, x, 640, _(t), C["mist"], C["teal"], 14)
        x += w + 12
    return s


def pricing_comparison(_):
    s = base(_, "Pricing intelligence", "Market vs reference by model year")
    lang = _.lang
    card(s, 80, 182, 720, 464, C["white"])
    s.text(106, 220, _("Tractor A 6x2 · listings by model year"), 15, C["muted"], bold=True, upper=True,
           spacing=0.6, max_w=660)
    x0, y0, w, h = 140, 250, 620, 330
    years = list(range(2016, 2024))
    ref = [330, 360, 395, 430, 470, 545, 600, 660]

    def X(i):
        return x0 + i * w / 7

    def Y(v):
        return y0 + h - (v - 250) / 480 * h
    band_top = " ".join(f"{X(i):.1f},{Y(r * 1.1):.1f}" for i, r in enumerate(ref))
    band_bot = " ".join(f"{X(i):.1f},{Y(r * 0.9):.1f}" for i, r in reversed(list(enumerate(ref))))
    s.add(f'<polygon points="{band_top} {band_bot}" fill="{C["amber"]}" opacity="0.55"/>')
    for g in range(5):
        s.line(x0, y0 + g * h / 4, x0 + w, y0 + g * h / 4, C["mist"], 1)
    s.add(f'<polyline points="{" ".join(f"{X(i):.1f},{Y(r):.1f}" for i, r in enumerate(ref))}" fill="none" '
          f'stroke="{C["gold"]}" stroke-width="4" stroke-dasharray="10 8"/>')
    offs = [-0.12, -0.05, 0.02, 0.08, -0.09, 0.04, -0.02, 0.11, -0.07]
    for i, r in enumerate(ref):
        for k in range(5):
            o = offs[(i * 3 + k) % len(offs)]
            s.circle(X(i) + (k - 2) * 7, Y(r * (1 + o)), 6, C["teal2"])
        if i in (3, 5, 6):
            yy = Y(r * 0.95)
            s.path(f"M{X(i)} {yy - 10}l10 10-10 10-10-10z", fill=C["magenta"])
    for i, yv in enumerate(years):
        s.text(X(i), y0 + h + 30, str(yv), 14, C["muted"], anchor="middle")
    legend(s, 140, 632, [(_("Market listing"), C["teal2"]), (_("Reference"), C["gold"]),
                         (_("±10% band"), C["amber"]), (_("Network sale"), C["magenta"])], size=14, gap=20)
    card(s, 820, 182, 300, 464, C["teal"])
    s.text(844, 220, _("Selected year: 2021"), 15, "#d8e5e1", bold=True, upper=True, spacing=0.6, max_w=250)
    stats = [("Market median", "512"), ("Reference", "545"), ("Network sales avg.", "505"), ("Listings", "38")]
    for i, (lab, v) in enumerate(stats):
        y = 270 + i * 74
        s.text(844, y, _(lab), 15, "#cfe0dc", max_w=250)
        s.text(844, y + 34, v + ("" if lab == "Listings" else " k"), 30, C["white"], bold=True)
    pill(s, 970, 600, _("6% below reference"), C["rose"], C["magenta"], 15, anchor="middle")
    return s


# ======================= TORRE DE CONTROLE =======================

TOWER_ITEMS = ["Pricing update", "Kaizen portfolio", "Vehicle location sync", "Dashboard refresh",
               "Listing publication", "Listing photos"]


def tower_interface(_):
    s = base(_, "Automation control tower", "All automations in one place", "Self-test: all launchers found")
    states = [("Running", C["magenta"], "Step 3 of 4 · checkpoint saved", True),
              ("Idle", C["teal2"], "Last run: yesterday 16:40", False),
              ("Finished", C["teal2"], "Scheduled run: today 09:00", False),
              ("Idle", C["teal2"], "Last run: today 07:30", False),
              ("Attention", C["gold"], "Review pending items", False),
              ("Idle", C["teal2"], "Last run: Monday 11:15", False)]
    for i, (name, (st, col, info, pause)) in enumerate(zip(TOWER_ITEMS, states)):
        x = 80 + (i % 3) * 353
        y = 182 + (i // 3) * 236
        card(s, x, y, 333, 216, C["paper"] if st != "Running" else "#fbf1f5")
        status_dot(s, x + 28, y + 34, col)
        s.text(x + 44, y + 39, _(st), 14, col, bold=True, upper=True, spacing=1, max_w=200)
        s.text(x + 24, y + 82, _(name), 22, C["ink"], bold=True, serif=True, max_w=290)
        s.text(x + 24, y + 116, _(info), 15, C["muted"], max_w=290)
        bx = x + 24
        for b in (["Run", "Logs", "Pause"] if pause else ["Run", "Logs", "Help"]):
            primary = b == "Run"
            bw = est_width(_(b), 15, True) + 30
            s.rect(bx, y + 152, bw, 40, C["teal"] if primary else C["white"], rx=8,
                   stroke=None if primary else C["teal2"])
            s.text(bx + bw / 2, y + 177, _(b), 15, C["white"] if primary else C["teal"], bold=True, anchor="middle")
            bx += bw + 10
    return s


def tower_architecture(_):
    s = base(_, "Automation control tower", "One entry point, shared safeguards")
    node(s, 470, 250, 260, 120, _("Control tower"), _("launch · monitor · help"), fill=C["teal"],
         title_color=C["white"], sub_color="#cfe0dc", stroke=C["teal"], size=24)
    for i, t in enumerate(TOWER_ITEMS):
        left = i < 3
        x = 80 if left else 860
        y = 182 + (i % 3) * 104
        node(s, x, y, 260, 80, _(t), fill=C["white"], size=17)
        if left:
            arrow(s, 466, 310, 344, y + 40)
        else:
            arrow(s, 734, 310, 856, y + 40)
    s.rect(80, 512, 1040, 134, C["mist"], rx=18)
    s.text(106, 550, _("Shared safeguards"), 15, C["teal"], bold=True, upper=True, spacing=1)
    chips = ["Confirmation before writing", "One run at a time", "Checkpoints and resume", "Logs and run reports",
             "Test mode without effects"]
    x, y = 106, 600
    for c in chips:
        w = est_width(_(c), 15, True) + 26
        if x + w > 1100:
            x, y = 106, y + 40
        pill(s, x, y, _(c), C["white"], C["teal"], 15)
        x += w + 12
    return s


def tower_lifecycle(_):
    s = base(_, "Automation control tower", "Run lifecycle and recovery")
    main = [("Ready", C["white"], C["ink"]), ("Confirmed", C["white"], C["ink"]), ("Running", C["magenta"], C["white"]),
            ("Finished", C["teal2"], C["white"])]
    for i, (t, fill, tc) in enumerate(main):
        x = 80 + i * 272
        sub = _("Checkpoint saved at each step") if t == "Running" else None
        node(s, x, 210, 220, 86, _(t), sub, fill=fill, title_color=tc, sub_color="#f6dbe6",
             stroke=fill if fill != C["white"] else None, size=21)
        if i < 3:
            arrow(s, x + 224, 253, x + 268, 253)
    node(s, 450, 410, 220, 86, _("Paused"), _("safe point"), fill=C["amber"], stroke=C["gold"], size=20)
    node(s, 800, 410, 240, 86, _("Attention"), _("error or uncertain result"), fill="#f6dbe6", stroke=C["magenta"],
         size=20)
    arrow(s, 600, 300, 560, 406)
    arrow(s, 540, 406, 580, 300, dash="6 6")
    s.text(470, 360, _("Resume"), 15, C["teal2"], bold=True, anchor="end")
    arrow(s, 660, 300, 880, 406)
    node(s, 800, 552, 240, 80, _("Review logs"), _("then run again"), fill=C["white"], size=19)
    arrow(s, 920, 500, 920, 548)
    s.rect(80, 410, 300, 222, C["teal"], rx=18)
    s.text(104, 450, _("Built-in protection"), 15, "#cfe0dc", bold=True, upper=True, spacing=0.8, max_w=250)
    for i, t in enumerate(["One run at a time", "Writes only after confirmation", "Previous data preserved",
                           "Every run leaves a log"]):
        check(s, 118, 492 + i * 36, True, 11)
        s.text(140, 498 + i * 36, _(t), 15, C["white"], max_w=225)
    return s


def tower_standards(_):
    s = base(_, "Automation control tower", "One standard for every automation")
    cols = ["Launcher", "User manual", "Logs", "Test mode", "Safe stop"]
    rows = [("Pricing update", [1, 1, 1, 1, 1]), ("Kaizen portfolio", [1, 1, 1, 1, 0]),
            ("Vehicle location sync", [1, 1, 1, 1, 1]), ("Dashboard refresh", [1, 1, 0, 1, 0]),
            ("Listing publication", [1, 1, 1, 1, 0])]
    x0, cw = 420, 140
    s.rect(80, 182, 1040, 56, C["teal"], rx=12)
    s.text(104, 217, _("Automation"), 14, C["white"], bold=True, upper=True, spacing=0.8)
    for j, c in enumerate(cols):
        s.text(x0 + j * cw + cw / 2, 217, _(c), 13, C["white"], bold=True, upper=True, anchor="middle",
               spacing=0.4, max_w=cw - 10)
    for i, (r, vals) in enumerate(rows):
        y = 238 + i * 66
        if i % 2 == 0:
            s.rect(80, y, 1040, 66, C["soft"])
        s.text(104, y + 40, _(r), 18, C["ink"], bold=True, max_w=300)
        for j, v in enumerate(vals):
            check(s, x0 + j * cw + cw / 2, y + 33, bool(v), 14)
    s.rect(80, 586, 1040, 60, C["mist"], rx=14)
    check(s, 112, 616, True, 11)
    s.text(134, 622, _("Available"), 15, C["ink"], bold=True)
    check(s, 260, 616, False, 11)
    s.text(282, 622, _("Not applicable or planned"), 15, C["ink"], bold=True)
    s.text(1096, 622, _("Every automation: purpose, how to run, logs, common errors."), 15, C["muted"],
           anchor="end", max_w=500)
    return s


# ======================= PUBLICAÇÃO =======================

def pub_reconciliation(_):
    s = base(_, "Listing publication", "Reconciliation between systems")
    node(s, 80, 230, 280, 170, "42", _("listings on the brand website"), fill=C["white"], size=56)
    node(s, 840, 230, 280, 170, "38", _("ads on the listing portal"), fill=C["white"], size=56)
    arrow(s, 364, 315, 410, 315)
    arrow(s, 836, 315, 790, 315)
    res = [("Matched", "35", "#d7ebe5", C["teal"]), ("Ready to publish", "4", C["rose"], C["magenta"]),
           ("Needs review", "2", C["amber"], "#8a5a00"), ("Uncertain · blocked", "1", C["mist"], C["muted"])]
    for i, (lab, v, bg, fg) in enumerate(res):
        x = 420 + (i % 2) * 186
        y = 196 + (i // 2) * 128
        s.rect(x, y, 170, 112, bg, rx=16)
        s.text(x + 85, y + 58, v, 40, fg, bold=True, anchor="middle")
        s.text(x + 85, y + 90, _(lab), 14, fg, bold=True, anchor="middle", max_w=150)
    s.rect(80, 470, 1040, 176, C["teal"], rx=18)
    s.text(110, 512, _("Safety rules"), 15, "#cfe0dc", bold=True, upper=True, spacing=1)
    for i, t in enumerate(["Presence only counts when the reconciliation is complete",
                           "A vehicle registered before is never published again",
                           "Uncertain attempts are never repeated automatically"]):
        check(s, 124, 552 + i * 34, True, 11)
        s.text(146, 558 + i * 34, _(t), 17, C["white"], bold=True, max_w=940)
    return s


def pub_approval(_):
    s = base(_, "Listing publication", "Approval rules before publishing")
    cols = ["Vehicle", "Brand", "Approved", "Data valid", "Not published before", "Result"]
    xs = [104, 300, 420, 550, 700, 880]
    s.rect(80, 182, 1040, 56, C["teal"], rx=12)
    for x, c in zip(xs, cols):
        s.text(x, 216, _(c), 13, C["white"], bold=True, upper=True, spacing=0.4, max_w=160 if x < 880 else 220)
    rows = [("VEH-10021", [1, 1, 1, 1], "Eligible", ("#d7ebe5", C["teal"])),
            ("VEH-10022", [1, 0, 1, 1], "Waiting approval", (C["amber"], "#8a5a00")),
            ("VEH-10023", [1, 1, 0, 1], "Fix data first", (C["amber"], "#8a5a00")),
            ("VEH-10024", [1, 1, 1, 0], "Blocked: history", (C["rose"], C["magenta"]))]
    for i, (v, flags, res, (bg, fg)) in enumerate(rows):
        y = 238 + i * 70
        if i % 2 == 0:
            s.rect(80, y, 1040, 70, C["soft"])
        s.text(104, y + 43, v, 18, C["ink"], bold=True)
        for x, f in zip(xs[1:5], flags):
            check(s, x + 30, y + 36, bool(f), 14)
        pill(s, 880, y + 44, _(res), bg, fg, 14)
    s.rect(80, 540, 1040, 106, C["mist"], rx=16)
    s.text(104, 576, _("Typed confirmation before any change"), 15, C["teal"], bold=True, upper=True, spacing=0.8,
           max_w=600)
    s.rect(104, 592, 560, 40, C["white"], rx=8, stroke=C["teal2"], sw=2)
    s.text(122, 619, _("CONFIRM PUBLICATION"), 17, C["ink"], bold=True, max_w=520)
    s.rect(684, 592, 150, 40, C["teal"], rx=8)
    s.text(759, 618, _("Confirm"), 16, C["white"], bold=True, anchor="middle")
    s.text(1096, 618, _("Default answer: No"), 15, C["muted"], anchor="end", max_w=240)
    return s


def pub_flow(_):
    s = base(_, "Listing publication", "Four operations, one control workbook")
    steps = [("1", "Update", "Read-only: collect listings and portal inventory", C["teal2"]),
             ("2", "Publish approved", "Typed confirmation required", C["magenta"]),
             ("3", "Send photos", "Order and integrity checked", C["magenta"]),
             ("4", "Manage ads", "Pause or remove by decision", C["magenta"])]
    for i, (n, t, sub, col) in enumerate(steps):
        x = 80 + i * 265
        s.rect(x, 182, 245, 210, C["white"], rx=16, stroke=C["line"])
        s.circle(x + 44, 228, 24, col)
        s.text(x + 44, 236, n, 22, C["white"], bold=True, anchor="middle")
        s.text(x + 24, 292, _(t), 21, C["ink"], bold=True, serif=True, max_w=200)
        words, line, lines = _(sub).split(), "", []
        for w in words:
            if est_width(line + " " + w, 15) > 200:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        lines.append(line)
        for k, ln in enumerate(lines[:3]):
            s.text(x + 24, 326 + k * 22, ln, 15, C["muted"])
        arrow(s, x + 122, 396, 600, 460)
    s.rect(330, 464, 540, 110, C["teal"], rx=18)
    s.text(600, 506, _("Control workbook"), 22, C["white"], bold=True, anchor="middle", serif=True)
    s.text(600, 540, _("decisions · pending items · history"), 16, "#cfe0dc", anchor="middle", max_w=480)
    legend(s, 80, 620, [(_("Read-only"), C["teal2"]), (_("Writes to the portal"), C["magenta"])], size=15)
    s.text(1120, 622, _("Uncertain attempts are never repeated automatically."), 15, C["muted"], anchor="end",
           italic=True, max_w=560)
    return s


IMAGES = {
    "vehicle-summary": vehicle_summary, "vehicle-search": vehicle_search, "vehicle-timeline": vehicle_timeline,
    "vehicle-documents": vehicle_documents,
    "kaizen-overview": kaizen_overview, "kaizen-map": kaizen_map, "kaizen-diagnosis": kaizen_diagnosis,
    "kaizen-pipeline": kaizen_pipeline,
    "analytics-performance": analytics_performance, "analytics-leads": analytics_leads,
    "analytics-segments": analytics_segments, "analytics-decision": analytics_decision,
    "pricing-overview": pricing_overview, "pricing-matching": pricing_matching, "pricing-pipeline": pricing_pipeline,
    "pricing-comparison": pricing_comparison,
    "tower-interface": tower_interface, "tower-architecture": tower_architecture, "tower-lifecycle": tower_lifecycle,
    "tower-standards": tower_standards,
    "publication-reconciliation": pub_reconciliation, "publication-approval": pub_approval,
    "publication-flow": pub_flow,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    for name, fn in IMAGES.items():
        for lang in LANGS:
            svg = fn(Ctx(lang))
            (OUT / f"{name}.{lang}.svg").write_text(svg.render(), encoding="utf-8")
            n += 1
    print(f"{n} SVGs gerados em {OUT}")


if __name__ == "__main__":
    main()
