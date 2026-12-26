#!/usr/bin/env python3
"""Builds feedback-draft.html: the short 2027 draft as HTML for Google Docs import.
Drive converts it to a native Google Doc (headings, tables, lists) for the team to comment on."""
import html, pathlib

BLUE = "#0149AB"; SKY = "#EAF1FD"; SKY2 = "#D6E4FB"; INK = "#0B1630"; MUTED = "#55627F"
HEAD = "font-family:'Bricolage Grotesque';"
BODY = "font-family:Geist;"
MONO = "font-family:'Geist Mono';"
e = html.escape

out = []
def w(s): out.append(s)

def h1(t, sub=None):
    w(f'<h1 style="{HEAD}color:{INK};font-size:30pt;font-weight:800;margin:0 0 4pt 0">{t}</h1>')
def h2(num, t):
    w(f'<h2 style="{HEAD}color:{BLUE};font-size:18pt;font-weight:700;margin:22pt 0 6pt 0">'
      f'<span style="{MONO}font-size:11pt;color:{MUTED};font-weight:400">{num}&nbsp;&nbsp;</span>{t}</h2>')
def h3(t, kicker=None):
    k = f'<span style="{MONO}font-size:9pt;color:{BLUE};font-weight:400">{kicker}&nbsp;&nbsp;</span>' if kicker else ""
    w(f'<h3 style="{HEAD}color:{INK};font-size:13.5pt;font-weight:700;margin:16pt 0 4pt 0">{k}{t}</h3>')
def p(t, size=10.5, color=INK, extra=""):
    w(f'<p style="{BODY}font-size:{size}pt;color:{color};line-height:1.45;margin:0 0 6pt 0;{extra}">{t}</p>')
def label(t):
    w(f'<p style="{MONO}font-size:8.5pt;color:{BLUE};letter-spacing:1px;margin:10pt 0 3pt 0">{t.upper()}</p>')
def ul(items):
    w(f'<ul style="{BODY}font-size:10.5pt;color:{INK};margin:0 0 6pt 0">')
    for i in items: w(f'<li style="margin:0 0 2pt 0">{i}</li>')
    w('</ul>')

def cell(t, bg=None, color=INK, bold=False, size=10, font=BODY, width=None, pad="6pt 8pt"):
    st = f"{font}font-size:{size}pt;color:{color};padding:{pad};vertical-align:top;border:1px solid {SKY2};"
    if bg: st += f"background-color:{bg};"
    if bold: st += "font-weight:700;"
    if width: st += f"width:{width};"
    return f'<td style="{st}">{t}</td>'
def table(rows):
    w(f'<table style="border-collapse:collapse;width:100%;margin:4pt 0 8pt 0">')
    for r in rows: w("<tr>" + "".join(r) + "</tr>")
    w("</table>")
def band(title, text, bg=BLUE, color="#FFFFFF", sub=None):
    inner = f'<p style="{MONO}font-size:8.5pt;color:{SKY2};margin:0 0 3pt 0">{sub}</p>' if sub else ""
    inner += f'<p style="{HEAD}font-size:15pt;font-weight:700;color:{color};margin:0 0 4pt 0">{title}</p>'
    inner += f'<p style="{BODY}font-size:10.5pt;color:{color};line-height:1.45;margin:0">{text}</p>'
    w(f'<table style="border-collapse:collapse;width:100%;margin:6pt 0 10pt 0"><tr>'
      f'<td style="background-color:{bg};padding:12pt 14pt;border:1px solid {bg}">{inner}</td></tr></table>')

def track(no, name, group, body, output, when, partners):
    h3(name, f"TRACK {no:02d}")
    p(body)
    table([
        [cell("Group", SKY, BLUE, True, 9, MONO, "22%"), cell(group)],
        [cell("Output", SKY, BLUE, True, 9, MONO), cell(output)],
        [cell("When", SKY, BLUE, True, 9, MONO), cell(when)],
        [cell("With", SKY, BLUE, True, 9, MONO), cell(partners)],
        [cell("Lead", SKY, BLUE, True, 9, MONO), cell("To be assigned", color=MUTED)],
    ])


# ---------- Short feedback doc ----------
w('<html><head><meta charset="utf-8"><title>2027 Draft for feedback</title></head>'
  f'<body style="{BODY}color:{INK}">')
w(f'<p style="{MONO}font-size:9pt;color:{BLUE};letter-spacing:1.5px;margin:0 0 4pt 0">'
  'INTERNAL · SHORT DRAFT FOR FEEDBACK · 16 DECEMBER 2026</p>')
w(f'<p style="{HEAD}font-size:13pt;color:{BLUE};font-weight:700;margin:0 0 2pt 0">2027 · Medinn × TinkerHub × IEDC CMC</p>')
h1('Healthcare scene <span style="font-family:\'Noto Sans Malayalam\';color:#0149AB">മാറ്റൽ</span>')
p('Thirteen tracks, one goal: <b>indigenous medical devices and health tech, built in Kerala</b> by doctors, engineers and makers, '
  'and turned into <b>startups, products and solutions that work</b>. Ideas, then validate, fund, pilot and produce.', 11)
band("What we need from you",
     "Read the tracks below, then comment on any line (select it, then Insert, Comment). Answer the questions at the end, "
     "and tell us which track you would like to lead or support.", bg=SKY, color=INK)

h2("01", "The thirteen tracks")
TR = [
 ("12", "Malabar roundtables", "<b>The heart of it all.</b> Regular roundtables with KOLs, founders, decision makers and pharma; every track starts and ends here.", "Feb, then every two months"),
 ("7", "February launch roundtable", "Closed launch at TinkerHub with KOLs, decision leaders, medical innovators and healthcare people. Not a pitch event.", "Feb"),
 ("1", "Health Hack series", "Kerala Science Congress edition, night of 29–30 January (50 people, 10 teams of 5), then North, Central and South zonal hacks with KUHS, IMA-MSN and anchor hospitals, and a state finale.", "29–30 Jan; Jul–Oct"),
 ("6", "Hospital immersion", "Inside KMCT, BMH and the public system, to see the gaps first-hand.", "Mar, Jul"),
 ("11", "Medical Repair Cafés", "Repair devices, learn why they fail; a report to health authorities and a device care manual.", "Apr, Aug, Dec"),
 ("13", "Reimagining care at IPM", "TinkerSpace Calicut operates at the Institute of Palliative Medicine. Design-thinking workshops on palliative care and the care stack with IPM's international fellows.", "With each IPM cohort"),
 ("2", "Design for care spaces", "Patient-friendly, accessible hospitals and care environments.", "Apr, Nov"),
 ("3", "Rethinking conventional devices", "Better design, sensors and AI; design patents.", "Apr, Oct"),
 ("4", "Medical AI consensus &amp; benchmarking", "Consensus on AI in public healthcare; System 1 and System 2 benchmarks; climate impact.", "May, Sep"),
 ("5", "NLP for health &amp; medico-legal work", "Documentation, autopsy writing and patient communication; a tool on AWS Bedrock.", "May, Aug"),
 ("8", "Open validation channel", "Calicut doctors network validates ideas up the TRL ladder; pitch to the doctors angel network.", "Jan–Jun; pitch day Jun"),
 ("9", "Pilot, build and produce", "Pilots in Kozhikode hospitals; devices and SaaS with TinkerHub and IEDC CMC; open-source devices to manufacturers.", "All year"),
 ("10", "Collaborations", "Clinical, research, MedTech, AI, open-source and medical-body partners, including IMA's innovation wing.", "All year"),
]
rows=[[cell("#", BLUE, "#FFFFFF", True, 8.5, MONO, "6%"), cell("Track", BLUE, "#FFFFFF", True, 8.5, MONO, "24%"),
       cell("In one line", BLUE, "#FFFFFF", True, 8.5, MONO), cell("When", BLUE, "#FFFFFF", True, 8.5, MONO, "17%")]]
for n,t,d,wh in TR:
    rows.append([cell(n, SKY, BLUE, True, 9.5, HEAD, pad="4pt 6pt"), cell(f"<b>{t}</b>", size=9.5, pad="4pt 6pt"),
                 cell(d, size=9, pad="4pt 6pt"), cell(wh, size=9, color=MUTED, pad="4pt 6pt")])
table(rows)

h2("02", "Support we are seeking")
table([[cell("<b>From</b><br>AI model companies (Claude, Qwen and others) · MedTech companies · Pharma · Hospitals · "
             "Entrepreneurs, healthcare founders and companies", BLUE, "#FFFFFF", size=9.5, width="58%"),
        cell("<b>What they get</b><br>Visibility and outreach across every track: Health Hacks in three zones, roundtables, "
             "Repair Cafés and demo day.", SKY, size=9.5)]])

h2("03", "Key dates")
table([[cell(f'<span style="{HEAD}font-size:11pt;font-weight:700;color:{BLUE}">{m}</span><br>{t}', SKY, size=9, pad="5pt 6pt")
        for m,t in [("29–30 Jan","Health Hack at the Kerala Science Congress, overnight"),("Feb","Launch roundtable at TinkerHub"),
                    ("Jun","Angel pitch day; six-month review"),("Jul–Oct","Zonal Health Hacks and state finale"),
                    ("Dec","Demo day and plan for 2028")]]])

h2("04", "Questions for you")
w(f'<ol style="{BODY}font-size:10.5pt;color:{INK};margin:0 0 6pt 0">')
for q in ["What is missing, and what should we drop or merge?",
          "Which track would you like to lead, and which would you support?",
          "Who should be in the room at the February launch roundtable?",
          "Which anchor hospital should host each zonal Health Hack?",
          "Which companies, founders, pharma or hospitals can you introduce as supporters?",
          "Which IPM cohorts and dates should Track 13 plan around?",
          "Anything else: timing, names, risks or ideas."]:
    w(f'<li style="margin:0 0 3pt 0">{q}</li>')
w('</ol>')
p(f'<span style="color:{MUTED}">The full plan, with every track, the zones, collaborations and the month-by-month timeline, is in the 2027 plan PDF. '
  'Contact: Dr. Sidharth Narayanan · +91 94005 13128 · medinnnetworking@gmail.com · medinn.in</span>', 9.5)
w("</body></html>")
pathlib.Path(__file__).with_name("feedback-draft.html").write_text("\n".join(out), encoding="utf-8")
print("ok")
