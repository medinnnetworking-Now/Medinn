#!/usr/bin/env python3
"""Builds programme-draft.html: the 2027 programme draft as HTML for Google Docs import.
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

# ---------- Cover ----------
w('<html><head><meta charset="utf-8"><title>2027 Programme Draft</title></head>'
  f'<body style="{BODY}color:{INK}">')
w(f'<p style="{MONO}font-size:9pt;color:{BLUE};letter-spacing:1.5px;margin:0 0 6pt 0">'
  'INTERNAL · PROGRAMME DRAFT FOR COMMENTS · v1 · 16 DECEMBER 2026</p>')
w(f'<p style="{HEAD}font-size:14pt;color:{BLUE};font-weight:700;margin:0 0 2pt 0">2027 · Medinn × TinkerHub × IEDC CMC</p>')
h1('Healthcare scene <span style="font-family:\'Noto Sans Malayalam\';color:#0149AB">മാറ്റൽ</span>')
p('A year of building healthcare in Kerala, by Kerala: <b>indigenous medical devices and health tech</b>, '
  'made by <b>doctors, engineers, makers</b> and the talent of the state, and turned into '
  '<b>startups, products and working solutions</b>.', 12)

band("How to use this draft",
     "This is the whole 2027 programme in one place, for the internal team only. Select any line and add a comment "
     "(Insert, Comment, or Ctrl+Alt+M) with questions, corrections, names, dates or ideas. "
     "Leads for each track are still to be assigned: say so in a comment if you want to take one on.",
     bg=SKY, color=INK)

table([[cell(f'<span style="{HEAD}font-size:22pt;font-weight:800;color:{BLUE}">{n}</span><br>{t}', SKY, INK, size=9.5, pad="8pt 10pt")
        for n, t in [("12", "tracks of work"), ("3", "zones across Kerala, with KUHS"),
                     ("12", "months, January to December"), ("1", "pipeline from idea to production")]]])

# ---------- 1. About ----------
h2("01", "What 2027 is about")
table([
    [cell("<b>Public health challenges</b><br>Start from what is not working for the people of Kerala.", SKY),
     cell("<b>Medical devices &amp; MedTech</b><br>Rethink conventional devices; build new ones with sensors and AI.", SKY)],
    [cell("<b>Made in Kerala</b><br>Indigenous devices and tech, piloted and produced here.", SKY),
     cell("<b>The right people</b><br>Makers, doctors, engineers, researchers and investors together.", SKY)],
])

label("One pipeline for the whole year")
steps = [("01 · Ideas", "Hacks &amp; immersion", "Health Hacks, roundtables, Repair Cafés and immersion surface real needs."),
         ("02 · Validate", "Doctors' check", "The Calicut doctors network validates and moves ideas up the TRL ladder."),
         ("03 · Fund", "Angel pitch", "Ready ideas pitch to the doctors angel network of Kerala."),
         ("04 · Pilot", "Real hospitals", "Piloted with GMC Kozhikode and Kozhikode hospitals."),
         ("05 · Produce", "Products &amp; open source", "Co-built devices and SaaS; open designs taken up by manufacturers.")]
table([[cell(f'<span style="{MONO}font-size:8pt;color:#FFFFFF">{a.upper()}</span>', BLUE, "#FFFFFF") for a, _, _ in steps],
       [cell(f"<b>{b}</b><br>{c}", size=9.5) for _, b, c in steps]])

label("Who is building this")
table([[cell("<b>Medinn</b><br>Curation and direction, led by Dr. Sidharth Narayanan.", SKY),
        cell("<b>TinkerSpace by TinkerHub</b><br>The makers community of engineers and designers.", SKY),
        cell("<b>IEDC CMC</b><br>The innovation unit of Government Medical College, Kozhikode.", SKY)]])

# ---------- 2. Heart ----------
h2("02", "The heart: Malabar roundtables")
band("Track 12 · Malabar roundtables",
     "It launches in February, and every track starts here and comes back here. Regular roundtables across Malabar "
     "with key opinion leaders, founders, decision makers, pharma, doctors and makers, on how we can do better for "
     "healthcare in Kerala.", sub="EVERY TRACK STARTS HERE AND COMES BACK HERE")
p("<b>How the tracks are grouped</b>", 10.5)
table([
    [cell("Find the problems", BLUE, "#FFFFFF", True, 9.5, MONO, "30%"), cell("Track 1 Health Hack series · Track 6 Hospital immersion · Track 11 Medical Repair Cafés")],
    [cell("Build the solutions", BLUE, "#FFFFFF", True, 9.5, MONO), cell("Track 2 Design for care spaces · Track 3 Rethinking conventional devices · Track 4 Medical AI consensus &amp; benchmarking · Track 5 NLP for health &amp; medico-legal work")],
    [cell("Take it to people", BLUE, "#FFFFFF", True, 9.5, MONO), cell("Track 8 Open validation channel · Track 9 Pilot, build and produce")],
    [cell("Holding it together", BLUE, "#FFFFFF", True, 9.5, MONO), cell("Track 7 February launch roundtable · Track 10 Collaborations · Track 12 Malabar roundtables")],
])

# ---------- 3. Tracks ----------
h2("03", "The twelve tracks")
track(1, "Health Hack series", "Find the problems",
      "Hosting, curating and setting the template for overnight Health Hacks on public health challenges. It starts at the "
      "39th Kerala Science Congress (the night of 29–30 January; 50 participants in 10 teams of 5), then goes state-wide as <b>zonal Health "
      "Hacks with the Kerala University of Health Sciences, IMA-MSN and anchor hospitals</b>: North, Central and South zones, "
      "ending in a state finale, just like the Arts Fest. Domains: public health education, obstetric care, paediatric care, geriatrics.",
      "The Health Hack playbook (run sheet, problem shells, judging), a white paper per edition for the district, and teams that move into the pipeline.",
      "Jan: Kerala Science Congress edition · Feb: outcomes shared · Mar: white paper to the District Collector · Jul: North Zone · Aug: Central Zone · Sep: South Zone · Oct: state finale",
      "TinkerHub, IEDC CMC, KUHS, IMA-MSN, anchor hospitals")
track(2, "Design for care spaces", "Build the solutions",
      "Architecture meets health: patient-friendly, people-friendly hospitals and health systems. Rethinking existing hospital "
      "infrastructure and making care environments accessible to the people of Kerala.",
      "Redesign proposals for real wards and OP areas; an accessibility checklist.",
      "Apr: design for care spaces studio · Nov: care-space redesigns presented to hospitals", "Partner hospitals")
track(3, "Rethinking conventional devices", "Build the solutions",
      "Design thinking on devices in daily use. Added innovation in design and utility, added sensors and AI integration across "
      "clinical workflows, and design patenting of new healthcare devices.",
      "Redesigned prototypes and design and patent filings.",
      "Apr: device teardown and redesign sprint · Oct: design and patent filings", "TinkerHub, IEDC CMC")
track(4, "Medical AI consensus &amp; benchmarking", "Build the solutions",
      "Building consensus on AI use in healthcare settings, especially public healthcare. Benchmarking System 1 and System 2 models, "
      "advocating APIs over large, heavy open-source models, and weighing the climate impact.",
      "An expert consensus statement and an open benchmark.",
      "May: medical AI consensus roundtable and benchmark sprint · Sep: consensus statement published", "AI collaborators (see Track 10)")
track(5, "NLP for health &amp; medico-legal work", "Build the solutions",
      "Expert consensus and benchmarking of NLP tools where healthcare meets medico-legal work: autopsy writing, patient "
      "communication and documentation. Building a wearable or tool on AWS Bedrock for AI-assisted documentation.",
      "A working documentation tool and an evaluation report.",
      "May: build programme begins · Aug: AWS Bedrock documentation tool in pilot", "AWS Bedrock; clinical and forensic experts")
track(6, "Hospital immersion", "Find the problems",
      "Visiting private hospitals including KMCT and BMH, and an end-to-end understanding of the public healthcare system and the "
      "gaps in private care. An immersive workshop inside a private hospital, building for hospitals.",
      "A list of real needs from inside hospitals, feeding every build track.",
      "Mar: cohort 1 (BMH, KMCT, GMC Kozhikode) · Jul: cohort 2", "KMCT, BMH, GMC Kozhikode")
track(7, "February launch roundtable", "Holding it together",
      "A closed gathering at TinkerHub, in the spirit of Bangalore's health community summits. <b>KOLs, decision leaders, medical "
      "innovators and healthcare people</b> come together for the launch of what we are working on in 2027. This is not a pitch "
      "event: the angel pitch stays in June.",
      "The 2027 plan launched with the people who can carry it; the first roundtable conversation.",
      "Feb", "TinkerHub")
track(8, "Open validation channel", "Take it to people",
      "An open channel for validating ideas and prototypes, taking innovators to higher technology readiness levels with the "
      "<b>doctors network of Calicut</b>, and a pipeline to pitch to the <b>doctors angel network of Kerala</b>. "
      "Steps: intake, monthly triage, doctors' validation, TRL stage gates, angel pitch.",
      "Ideas validated and moved up the TRL ladder; ready ideas pitched to angels.",
      "Always on, Jan–Jun · Jun: angel network pitch day", "Calicut doctors network, doctors angel network of Kerala")
track(9, "Pilot, build and produce", "Take it to people",
      "<b>Pilot:</b> a direct channel with researchers and alumni of GMC Kozhikode and Kozhikode hospitals. "
      "<b>Build:</b> medical devices and SaaS co-developed with TinkerHub and IEDC CMC. "
      "<b>Produce:</b> open-source devices for the people of Kerala, taken up by those with the means of production.",
      "Pilots in Kozhikode hospitals; co-built devices and SaaS; open-source devices with manufacturers.",
      "All year · Jun: first pilots begin · Nov: open-source devices to manufacturers", "GMC Kozhikode researchers and alumni, Kozhikode hospitals, TinkerHub, IEDC CMC")
track(10, "Collaborations", "Holding it together",
      "Collaborative projects across clinical, research, MedTech, AI, open-source and medical-body partners. The full list is in section 05.",
      "Joint projects with each partner group.", "All year", "See section 05")
track(11, "Medical Repair Cafés", "Find the problems",
      "Building on India's first medical Repair Café: <b>repair, learn</b>, and see why devices fail in care settings. With biomedical "
      "engineering students and firms, the Biomedical wing of GMC Kozhikode, BMH Kozhikode and the upcoming medical devices museum "
      "with Dr. Sreejayan, it becomes the bedrock for <b>indigenous biomedical device design and new patents</b>.",
      "A report to public health authorities on why devices fail and how to care for them; a biomedical pharmacopoeia (care manual and support system) with Blesson and team.",
      "Apr, Aug: Repair Cafés · Jun: report to health authorities · Dec: device care manual, first edition",
      "Biomedical wing of GMC Kozhikode, BMH Kozhikode, biomedical students and firms, Dr. Sreejayan, Blesson and team")
track(12, "Malabar roundtables", "Holding it together",
      "Launched in February, then <b>regular roundtables across Malabar</b> with key opinion leaders, founders, decision makers and "
      "pharma, on how we can do better for healthcare in Kerala.",
      "Shared priorities, introductions and insights that feed every track.",
      "Every two months: Feb, Apr, Jun, Aug, Oct, Dec", "KOLs, founders, decision makers, pharma")

# ---------- 4. Zones ----------
h2("04", "Zonal Health Hacks with KUHS, IMA-MSN &amp; anchor hospitals")
p("Like the Arts Fest: <b>every zone holds its own Health Hack</b>, run with the Kerala University of Health Sciences and IMA-MSN "
  "and hosted with an <b>anchor hospital</b> in the zone. The best teams from each meet at a state finale.")
table([
    [cell("Zone", BLUE, "#FFFFFF", True, 9, MONO, "18%"), cell("Districts", BLUE, "#FFFFFF", True, 9, MONO),
     cell("When", BLUE, "#FFFFFF", True, 9, MONO, "17%"), cell("Anchor hospital", BLUE, "#FFFFFF", True, 9, MONO, "22%")],
    [cell("<b>North</b>", SKY), cell("Kasaragod, Kannur, Wayanad, Kozhikode, Malappuram"), cell("July"), cell("To be confirmed", color=MUTED)],
    [cell("<b>Central</b>", SKY), cell("Palakkad, Thrissur, Ernakulam, Idukki"), cell("August"), cell("To be confirmed", color=MUTED)],
    [cell("<b>South</b>", SKY), cell("Kottayam, Alappuzha, Pathanamthitta, Kollam, Thiruvananthapuram"), cell("September"), cell("To be confirmed", color=MUTED)],
    [cell("<b>State finale</b>", SKY), cell("Top teams from all three zones, with KUHS, IMA-MSN and the anchor hospitals. Winners go straight into the validation channel and the angel pitch."), cell("October"), cell("To be confirmed", color=MUTED)],
])

# ---------- 5. Collaborations ----------
h2("05", "Collaborations (Track 10)")
table([[cell(a, SKY, BLUE, True, 9.5, MONO, "28%"), cell(b)] for a, b in [
    ("Clinical", "Baby Memorial Hospital · KMCT Medical College · GMC Kozhikode"),
    ("Research", "Koita Centre for Digital Health, Ashoka · IIT Madras · NIT Calicut"),
    ("MedTech &amp; incubation", "Kerala Medical Technology Consortium · IPTIF · IIM Kozhikode"),
    ("AI", "Anthropic (Claude) · Anthropic for Health · OpenAI"),
    ("Open source", "Open Healthcare Network"),
    ("Medical bodies &amp; universities", "A close relationship with IMA and its innovation wing (a parallel IEDC being built) · IMA-MSN · KUHS · Anchor hospitals"),
]])

# ---------- 6. Timeline ----------
h2("06", "2027, month by month")
months = [
    ("January", [("Health Hack at the Kerala Science Congress, night of 29–30 January, Devagiri", "T1"), ("Open validation channel opens", "T8")]),
    ("February", [("Launch roundtable at TinkerHub: KOLs, decision leaders, innovators", "T7"), ("Health Hack outcomes shared", "T1"), ("Malabar roundtable", "T12")]),
    ("March", [("Hospital immersion, cohort 1: BMH, KMCT, GMC Kozhikode", "T6"), ("Health Hack white paper to the District Collector, Kozhikode", "T1")]),
    ("April", [("Device teardown and redesign sprint", "T3"), ("Design for care spaces studio", "T2"), ("Medical Repair Café", "T11"), ("Malabar roundtable", "T12")]),
    ("May", [("Medical AI consensus roundtable and benchmark sprint", "T4"), ("NLP and medico-legal build programme begins", "T5")]),
    ("June", [("Angel network pitch day", "T8"), ("First pilots begin in Kozhikode hospitals", "T9"), ("Report to health authorities: why devices fail", "T11"), ("Malabar roundtable", "T12"), ("Six-month review", "All")]),
    ("July", [("North Zone Health Hack, KUHS · IMA-MSN", "T1"), ("Hospital immersion, cohort 2", "T6")]),
    ("August", [("Central Zone Health Hack", "T1"), ("AWS Bedrock documentation tool in pilot", "T5"), ("Medical Repair Café", "T11"), ("Malabar roundtable", "T12")]),
    ("September", [("South Zone Health Hack", "T1"), ("Medical AI consensus statement published", "T4")]),
    ("October", [("State finale, KUHS · IMA-MSN", "T1"), ("Design and patent filings from the device track", "T3"), ("Malabar roundtable", "T12")]),
    ("November", [("Open-source devices to manufacturers", "T9"), ("Care-space redesigns presented to hospitals", "T2")]),
    ("December", [("2027 demo day and year report", "All"), ("Device care manual, first edition", "T11"), ("Malabar roundtable", "T12"), ("Plan for 2028", "All")]),
]
rows = [[cell("Month", BLUE, "#FFFFFF", True, 9, MONO, "16%"), cell("What happens", BLUE, "#FFFFFF", True, 9, MONO),
         cell("Track", BLUE, "#FFFFFF", True, 9, MONO, "10%")]]
for m, items in months:
    rows.append([cell(f"<b>{m}</b>", SKY),
                 cell("<br>".join(i for i, _ in items)),
                 cell("<br>".join(t for _, t in items), color=BLUE, font=MONO, size=9)])
table(rows)

label("Running all year")
table([[cell(a, SKY, BLUE, True, 9.5, MONO, "38%"), cell(b)] for a, b in [
    ("T8 · Validation channel", "January to June"),
    ("T9 · Pilot, build, produce", "January to December"),
    ("T10 · Collaborations", "January to December"),
    ("T11 · Repair Cafés", "April, August, December"),
    ("T12 · Roundtables", "February, April, June, August, October, December"),
]])

# ---------- 7. Outcomes ----------
h2("07", "By December 2027")
ul(["<b>A Health Hack playbook</b> that any college can run",
    "<b>Five Health Hacks</b>: the Congress edition, three zones and a state finale",
    "<b>White papers</b> presented to the District Collector",
    "<b>A medical AI consensus</b> and an open benchmark",
    "<b>A documentation tool</b> on AWS Bedrock, evaluated and piloted",
    "<b>Design and patent filings</b> on rethought devices",
    "<b>Ideas pitched</b> to the doctors angel network",
    "<b>Pilots running</b> in Kozhikode hospitals",
    "<b>Open-source devices</b> in the hands of manufacturers",
    "<b>A device failure report</b> and care manual for public health",
    "<b>Roundtables across Malabar</b> with KOLs, founders and pharma",
    "<b>A close partnership</b> with IMA's innovation wing"])

# ---------- 8. Annex: Health Hack ----------
h2("08", "Annex: Health Hack at the Kerala Science Congress")
p(f'<span style="{MONO}font-size:9pt;color:{BLUE}">39TH KERALA SCIENCE CONGRESS · NIGHT OF 29–30 JANUARY 2027 · ST. JOSEPH\'S COLLEGE, DEVAGIRI, KOZHIKODE</span>')
p("<b>One night. Fifty minds. Real health problems turned into startups, products and solutions that work.</b> "
  "Curated by Dr. Sidharth Narayanan (House Surgeon, GMC Kozhikode) with TinkerHub Foundation, a makers community of engineers "
  "and designers, and IEDC CMC, the Innovation &amp; Entrepreneurship Development Centre of Government Medical College, Kozhikode.")

h3("The idea")
p("Health care is mostly designed by the people who deliver it. The people it serves, and the scientists and makers who see it from "
  "outside, rarely get a say. <b>Health Hack puts them in one room for one night</b> with one question: what isn't working for the "
  "public in health care, and how would we fix it?")
p("The Congress brings biologists, biotechnologists, polymer and materials scientists and biomedical researchers to Kozhikode. "
  "Health Hack adds makers through TinkerHub and doctors and medical students through IEDC CMC. The Congress has papers and posters; "
  "Health Hack adds the step from idea to a thing that works, with the energy of a startup.")
table([[cell(f'<span style="{HEAD}font-size:18pt;font-weight:800;color:{BLUE}">{n}</span><br>{t}', SKY, size=9.5, pad="8pt 10pt")
        for n, t in [("50", "participants, by application"), ("10 × 5", "mixed teams of five"),
                     ("4", "health domains"), ("1 night", "from 6 PM to morning")]]])

h3("Who is in the room")
table([[cell("<b>Health &amp; medicine</b><br>Doctors and medical students who know where care breaks down on the ground.", SKY),
        cell("<b>Core sciences</b><br>Biotech, life sciences, polymer and biomedical researchers from the Congress.", SKY),
        cell("<b>Makers</b><br>Engineers, developers and designers, joining through a short open call.", SKY)]])

h3("How the night works")
night = [("From 6 PM", "Micro sessions", "Short talks that set context, with views from outside medicine."),
         ("2 hours", "Talk &amp; team up", "Interdisciplinary conversations, steered by the event coordinator."),
         ("Up front", "Know your tools", "Tools and workshops are announced before teams commit."),
         ("Overnight", "Build", "A prototype, model or simulation of the solution."),
         ("Morning", "Show", "Teams present what they made and what they learned.")]
table([[cell(f'<span style="{MONO}font-size:8pt;color:#FFFFFF">{a.upper()}</span>', BLUE, "#FFFFFF") for a, _, _ in night],
       [cell(f"<b>{b}</b><br>{c}", size=9.5) for _, b, c in night]])

h3("Four domains, starting questions")
p("These questions set context. The organisers turn them into <b>problem shells</b>, specific problem statements that teams choose from or reshape. "
  "Elder health and maternal health can be explored through any of the four domains.")
domains = [
    ("01", "Public perception &amp; experience of care", "Trust, patient experience, communication, misinformation",
     ["How does a family decide whether to trust a public health facility?",
      "Where between first symptom and treatment does trust break down?",
      "How can patients' feedback reach the people who can change things?"]),
    ("02", "Paediatric growth &amp; development", "Growth monitoring, early screening, nutrition, parent support",
     ["How can parents track a child's growth and development between clinic visits?",
      "Which early signs of developmental delay get missed, and how could they be noticed sooner?",
      "How can a low-cost tool help a health worker measure something reliably?"]),
    ("03", "Learning practices &amp; health education", "Public education on illnesses, good health practices, habit change",
     ["Which health messages are widely known but not practised, and why?",
      "How can an idea like how infection spreads be taught to a child, a farmer or an older adult?",
      "How would we know a health message actually worked?"]),
    ("04", "Viral illness &amp; containment", "Early warning, isolation, containment, community response",
     ["How can a community recognise early that something unusual is happening?",
      "What does a family need to know and have in the first hours of a suspected infection?",
      "How can information move fast between a household, a health worker and a hospital?"]),
]
for n, t, sub, qs in domains:
    p(f'<span style="{MONO}font-size:8.5pt;color:{BLUE}">DOMAIN {n}</span>&nbsp;&nbsp;<b>{t}</b><br>'
      f'<span style="color:{MUTED}">{sub}</span>', 10.5, extra="margin-top:6pt")
    ul(qs)

h3("What every team delivers by morning")
table([[cell("<b>A problem statement</b><br>A specific problem, for a specific group of people.", SKY),
        cell("<b>A working artefact</b><br>Prototype, model or simulation of the solution.", SKY)],
       [cell("<b>Assumptions &amp; limits</b><br>An honest note on what it cannot yet do.", SKY),
        cell("<b>A next step</b><br>What it would take to pilot or build it.", SKY)]])

h3("After the night")
p("<b>White paper to the District Collector, Kozhikode.</b> What the right mix of people found:")
ul(["Who took part, and the mix of disciplines", "Key observations by domain", "Challenges identified",
    "What teams proposed, and how it helps", "Limits, and recommended pilots"])
p("<b>Pilots in Kozhikode's public health system.</b> A panel of clinicians, makers and a health-system representative shortlists the "
  "strongest solutions. Each is reviewed for safety, data privacy and fit with real workflows, then piloted with a named partner in the system.")
p("<b>Startups and products.</b> Teams that want to go further continue with mentoring from TinkerHub and IEDC CMC, which works within "
  "the Kerala Startup Mission network. Ownership and credit are agreed on the application form.")

h3("Principles")
ul(["<b>Public first.</b> Start from what is not working for people.",
    "<b>Many disciplines.</b> No team solves its problem from one field.",
    "<b>Make something.</b> A rough working thing beats a polished idea.",
    "<b>Honest data.</b> No patient data and no invented statistics."])

h3("The curators have done this before")
ul(["<b>Build for CMC</b> (5–6 Sep 2026): an overnight medical and surgical intervention hackathon at TinkerSpace Calicut with IEDC CMC, the first medical hackathon at the college.",
    "<b>India's first medical Repair Café</b> (18 Oct 2026): medical students and engineers opened up condemned hospital devices together at GMC Kozhikode."])

# ---------- Contact ----------
band("Dr. Sidharth Narayanan",
     "House Surgeon, GMC Kozhikode · Founder, Medinn<br>+91 94005 13128 · medinnnetworking@gmail.com · medinn.in",
     sub="CONTACT")
w("</body></html>")

pathlib.Path(__file__).with_name("programme-draft.html").write_text("\n".join(out), encoding="utf-8")
print("ok", sum(len(x) for x in out))
