#!/usr/bin/env python3
"""Medinn Labs: builds every public page under /labs from labs/data/*.json.

  python3 editorial/labs/build.py           check the data, then write the pages
  python3 editorial/labs/build.py --check   check the data and that the pages on disk are up to date

The build stops if a fact has no source, a source lacks its type, licence, link or date checked, a paper has a
retraction or concern notice, a device has fewer than two independent sources, or an internal link is broken.
Edit the JSON (or the copy below), never the generated HTML."""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'labs' / 'data'
load = lambda n: json.loads((DATA / n).read_text(encoding='utf-8'))
SRC = {s['id']: s for s in load('sources.json')['sources']}
CHECKED = load('sources.json')['checked']
DEV = load('devices.json')['devices']
REVIEWED = load('devices.json')['reviewed']
LABS = load('labs.json')
PROJ = load('projects.json')
FDA = load('openfda.json')
BY = {d['slug']: d for d in DEV}
FLAGGED = {'10.1177/09287329241301665', '10.1177/09287329241291424'}  # expressions of concern: never cite
TYPES = {'paper': 'Research paper', 'guideline': 'Guidance or official page', 'manual': 'Open manual', 'design': 'Open or low-cost design',
         'dataset': 'Public dataset', 'audit': 'Law or audit', 'news': 'News', 'fieldnote': 'Medinn field note'}
DOMAINS = [('user', 'Setup and training'), ('power', 'Power supply'), ('plumbing', 'Tubes and leaks'), ('mechanical', 'Mechanical parts'),
           ('motors', 'Motors and pumps'), ('electrical', 'Electronics')]
GROUPS = ['Emergency', 'Breathing', 'Monitoring', 'Drug and fluid delivery', 'Newborn care', 'Operating theatre', 'Sterilising and laboratory']
MONTHS = 'January February March April May June July August September October November December'.split()
day = lambda iso: f"{int(iso[8:10])} {MONTHS[int(iso[5:7]) - 1]} {iso[:4]}"
e = lambda s: html.escape(str(s), quote=True)
ERR = []


# ---------- checks ----------
def facts(o, path):
    """Yield (path, fact) for every dict that carries a statement and must have a source."""
    if isinstance(o, dict):
        if 'text' in o or 'check' in o:
            yield path, o
        for k, v in o.items():
            yield from facts(v, f'{path}.{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from facts(v, f'{path}[{i}]')


def cited(o):
    return {s for _, f in facts(o, '') for s in f.get('src', [])}


def check_data():
    for s in SRC.values():
        for k in ('type', 'title', 'org', 'year', 'url', 'licence', 'review', 'read', 'region', 'finding', 'limits', 'checked'):
            if not s.get(k):
                ERR.append(f"source {s['id']}: missing {k}")
        if s['type'] not in TYPES:
            ERR.append(f"source {s['id']}: unknown type {s['type']}")
        if s.get('notice') or s.get('doi', '').lower() in FLAGGED:
            ERR.append(f"source {s['id']}: has a retraction or concern notice")
        for d in s['devices']:
            if d not in BY and d not in ('all', 'general'):
                ERR.append(f"source {s['id']}: unknown device {d}")
    for name, group in (('device', DEV), ('project', PROJ['projects'])):
        for item in group:
            key = item.get('slug') or item.get('id')
            for path, f in facts(item, key):
                if not f.get('src'):
                    ERR.append(f'{name} {path}: no source')
                for s in f.get('src', []):
                    if s not in SRC:
                        ERR.append(f'{name} {path}: unknown source {s}')
    for d in DEV:
        own = {SRC[s]['org'] for s in cited(d) if s in SRC and s != 'repaircafe'}
        if len(own) < 2:
            ERR.append(f"device {d['slug']}: fewer than two independent sources")
        if d['checksPerYear'] not in (2, 4):
            ERR.append(f"device {d['slug']}: odd checksPerYear")
        if d['cost'] and not (d['cost'].get('src') and d['cost'].get('year')):
            ERR.append(f"device {d['slug']}: cost without source and year")
        if d['group'] not in GROUPS:
            ERR.append(f"device {d['slug']}: unknown group")
        for f in d['faults']:
            if f['domain'] not in dict(DOMAINS):
                ERR.append(f"device {d['slug']}: unknown fault domain {f['domain']}")
        for o in d['open']:
            if o not in SRC:
                ERR.append(f"device {d['slug']}: unknown open design {o}")
    for l in LABS['labs']:
        if not set(l['src']) <= set(SRC):
            ERR.append(f"lab {l['id']}: unknown source")
    own = [s for s in SRC.values() if s['type'] == 'fieldnote']
    if len(own) * 10 > len(SRC):
        ERR.append('more than a tenth of the sources are Medinn events')
    if len(SRC) < 60:
        ERR.append('fewer than 60 sources')


# ---------- page parts ----------
class Cites:
    """Numbers the sources in the order a page uses them."""
    def __init__(self):
        self.ids = []

    def __call__(self, *ids):
        out = []
        for i in ids:
            if i not in SRC:
                ERR.append(f'page copy: unknown source {i}')
                continue
            if i not in self.ids:
                self.ids.append(i)
            n = self.ids.index(i) + 1
            out.append(f'<a href="#s{n}" aria-label="Source {n}: {e(SRC[i]["title"])}">{n}</a>')
        return '<sup class="ct">' + ' '.join(out) + '</sup>'

    def f(self, fact):
        return e(fact['text']) + self(*fact['src'])

    def html(self):
        rows = []
        for n, i in enumerate(self.ids, 1):
            s = SRC[i]
            where = ', '.join(x for x in (s['org'], s['where'], str(s['year'])) if x)
            pm = ' Found through PubMed.' if s['viaPubMed'] else ''
            rows.append(f'<li id="s{n}"><a href="{e(s["url"])}"{ext(s["url"])}>{e(s["title"])}</a><span>{e(where)}. {e(s["review"])}.{pm}</span><span class="lim">{e(s["limits"])}</span></li>')
        return ('<section class="ch srcs" id="sources"><div class="wrap"><h2>Sources</h2>'
                f'<p class="note">Checked on {day(CHECKED)}. The small line under each source says what it cannot tell you. See the <a href="/labs/evidence">full evidence library</a>.</p><ol>'
                + ''.join(rows) + '</ol></div></section>')


def ext(u):
    return ' rel="noopener"' if u.startswith('http') else ''


NAV = [('/labs/devices', 'Devices'), ('/labs/calibration', 'Calibration'), ('/labs/redesign', 'Redesign'), ('/labs/evidence', 'Evidence'), ('/labs/assistant', 'Assistant')]


def shell(path, title, desc, body, scripts=('/labs/labs.js',), index=True, cites=None, foot=True):
    here = '/labs/devices' if path.startswith('/labs/devices') else path
    nav = ''.join(f'<a href="{u}"{" aria-current=page" if u == here else ""}>{t}</a>' for u, t in NAV)
    js = ''.join(f'<script src="{s}" defer></script>' for s in scripts)
    robots = '' if index else '<meta name="robots" content="noindex, nofollow">\n'
    canon = f'<link rel="canonical" href="https://medinn.in{path}">\n' if index else ''
    share = f'<div class="r"><button class="btn ghost" data-share="{path}" data-title="{e(title)}"><i class="ph ph-share" aria-hidden="true"></i> Share</button></div>' if foot else ''
    subnav = f'<nav class="lnav" aria-label="Medinn Labs"><div class="wrap">{nav}</div></nav>' if foot else ''
    return f'''<!doctype html>
<html lang="en">
<!-- Generated by editorial/labs/build.py from labs/data. Do not edit by hand. -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#05070D">
{robots}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canon}<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://medinn.in/labs/labs-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/medinn-logo.png">
<link rel="preload" href="/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/story.css">
<link rel="stylesheet" href="/labs/labs.css">
</head>
<body class="labs">
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><a class="id" href="/" aria-label="Medinn home"><img src="/medinn-logo.png" alt="Medinn" width="48" height="30"></a><a class="lt" href="/labs">Labs</a>{share}</header>
{subnav}
<main id="main">
{body}
{cites.html() if cites else ''}
</main>
<footer><div class="wrap"><p>Medinn Labs is part of Medinn, the independent practice of Dr. Sidharth Narayanan. General information for learning. It does not replace the maker's manual, your biomedical engineer or clinical judgement.</p><a href="/">medinn.in</a></div></footer>
<script src="/story.js" defer></script>{js}
</body>
</html>
'''


def ring(n, size=64):
    """A year drawn as a ring, split into one arc for each check."""
    import math
    arcs, gap = '', .16
    for i in range(n):
        a, b = (-math.pi / 2 + (i + k) * 2 * math.pi / n + g for k, g in ((0, gap), (1, -gap)))
        arcs += f'<path d="M{32 + 27 * math.cos(a):.1f} {32 + 27 * math.sin(a):.1f}A27 27 0 0 1 {32 + 27 * math.cos(b):.1f} {32 + 27 * math.sin(b):.1f}"/>'
    return f'<svg class="ring" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">{arcs}<text x="32" y="39">{n}</text></svg>'


def head(k, h1, lede, extra=''):
    return f'<section class="lh"><div class="wrap"><p class="k">{k}</p><h1>{h1}</h1><p class="lede">{lede}</p>{extra}</div></section>'


REVIEW = '' if REVIEWED else '<p class="rev"><b>Not yet reviewed by a biomedical engineer.</b> Use this page to learn and to ask better questions. Follow the maker\'s manual first.</p>'


# ---------- pages ----------
def p_home():
    c = Cites()
    share = [('Setup and training', 25), ('Tubes and leaks', 19), ('Electronics', 18), ('Mechanical parts', 18), ('Power supply', 14), ('Motors', 5)]
    bars = ''.join(f'<li><span>{n}</span><i style="--w:{v / 25 * 100:.0f}%"></i><b>{v}%</b></li>' for n, v in share)
    steps = [('Index', 'Know what each device does and how it is checked.', '/labs/devices'), ('Repair', 'Start with simple faults a trained team can fix.', '/labs/devices'),
             ('Learn', 'Record every fault, so patterns show up.', '/labs/evidence'), ('Redesign', 'Pick the weak part and design a better one.', '/labs/redesign'),
             ('Validate', 'Test it against a calibrated reference.', '/labs/calibration'), ('Build', 'Take what works through licensing, in Kerala.', '/labs/redesign#route')]
    loop = ''.join(f'<li><a href="{u}"><span class="n">{i}</span><b>{t}</b><span>{d}</span></a></li>' for i, (t, d, u) in enumerate(steps, 1))
    body = head('Medinn Labs', 'Keep hospital devices working. Then build better ones.',
                f'An open index of {len(DEV)} hospital devices: what they do, how they fail, how to check them, and which ones Kerala could redesign. Built on {len(SRC)} sources, each one linked.',
                '<div class="acts"><a class="btn" href="/labs/devices">Browse the devices <i class="ph ph-arrow-right" aria-hidden="true"></i></a><a class="btn ghost" href="/labs/redesign">See what we want to build</a></div>')
    body += f'''
<section class="ch"><div class="wrap"><h2>Many broken devices could be working.</h2>
<div class="nums">
<div><b>172</b><p>pieces of equipment worth ₹7.28 crore were lying idle in 21 Kerala hospitals when auditors checked. Some had been idle for almost nine years.{c('cag2024')}</p></div>
<div><b>38.3%</b><p>of 112,040 devices in inventories from 16 countries were out of service, in data from 1986 to 2010.{c('perry2011')}</p></div>
<div><b>72%</b><p>of 2,529 broken medical devices were put back into service without importing a single spare part.{c('malkin2010')}</p></div>
</div></div></section>
<section class="ch alt"><div class="wrap cols"><div><h2>What the repairs needed</h2><p class="lede">In that study of 60 hospitals, a quarter of the repairs needed help with setup or training. Electronics came up in fewer than one in five. That is why each device page starts with simple checks.{c('malkin2010')}</p></div>
<figure class="bars"><ul>{bars}</ul><figcaption>Share of repairs by the kind of skill needed. The shares are rounded, so they add up to 99%.</figcaption></figure></div></section>
<section class="ch"><div class="wrap"><h2>How the lab works</h2><ol class="loop">{loop}</ol></div></section>
<section class="ch alt"><div class="wrap"><h2>Where AI and electronics can help</h2><div class="trio">
<div><h3>Finding faults</h3><p>Our <a href="/labs/assistant">fault assistant</a> is limited to the pages here and shows its sources. A similar research prototype suggested the right repair 80% of the time on one ultrasound model.{c('arxivdiag')}</p></div>
<div><h3>Sensing wear early</h3><p>Vibration readings flagged faults in one laboratory analyser before it stopped. We want to try the same on blowers and pumps.{c('shamayleh2020')}</p></div>
<div><h3>Choosing what to check first</h3><p>A model trained on 8,294 devices was right about 79.5% of the time. We make no predictions yet, because that needs good local records first.{c('abdrahman2023')}</p></div>
</div></div></section>
<section class="ch"><div class="wrap"><h2>What exists today</h2><div class="now"><div><h3>Ready</h3><ul><li>The device index, evidence library and redesign briefs</li><li>A guide to calibration and laboratories in Kerala</li><li>A private maintenance tracker, in pilot</li></ul></div>
<div><h3>Not yet</h3><ul><li>Medinn does not issue calibration certificates</li><li>No redesigned device has been built or licensed</li><li>The device pages still need review by a biomedical engineer</li></ul></div></div>
<div class="acts"><a class="btn" href="mailto:medinnnetworking@gmail.com?subject=Medinn%20Labs"><i class="ph ph-envelope" aria-hidden="true"></i> Work with the lab</a><a class="btn ghost" href="/repair-cafe">See the Repair Café</a></div></div></section>'''
    return shell('/labs', 'Medinn Labs | Hospital devices: index, calibration and redesign', f'An open, cited index of {len(DEV)} hospital devices: how they work, how they fail, how to check them, and which ones Kerala could redesign.', body, cites=c)


def p_devices():
    chips = '<button type="button" class="chip" data-g="" aria-pressed="true">All</button>' + ''.join(f'<button type="button" class="chip" data-g="{e(g)}" aria-pressed="false">{e(g)}</button>' for g in GROUPS)
    rows = ''
    for d in sorted(DEV, key=lambda d: d['name'].lower()):
        hay = ' '.join([d['name'], d['group'], *d['aliases'], *[f['sign'] for f in d['faults']]]).lower()
        rows += (f'<li data-g="{e(d["group"])}" data-q="{e(hay)}"><a href="/labs/devices/{d["slug"]}">{ring(d["checksPerYear"], 52)}<span class="t"><b>{e(d["name"])}</b><span>{e(d["does"]["text"])}</span></span>'
                 f'<span class="g">{e(d["group"])}</span></a></li>')
    c = Cites()
    body = head('Device index', f'{len(DEV)} hospital devices, explained', 'Search by name or by what has gone wrong, such as "leak" or "battery".')
    body += f'''<section class="ch tight"><div class="wrap"><div class="find"><label for="q">Search devices and faults</label><input id="q" type="search" autocomplete="off" placeholder="Try: ventilator, leak, battery"><div class="chips" role="group" aria-label="Type of device">{chips}</div></div>
<p class="note" id="count" role="status">{len(DEV)} devices</p><p class="note key">{ring(4, 32)}<span>The number is how many checks a year India's national guide asks for.{c('nhsrc2024')}</span></p>
<ul class="dlist" id="list">{rows}</ul><p class="none" id="none" hidden>No device matches. Try a shorter word, or clear the search.</p></div></section>'''
    return shell('/labs/devices', 'Hospital device index | Medinn Labs', f'{len(DEV)} hospital devices: common faults, user care, checks per year and reference equipment, with sources.', body, ['/labs/labs.js'], cites=c)


def p_device(d):
    c = Cites()
    li = lambda xs: '<ul class="pl">' + ''.join(f'<li>{c.f(x)}</li>' for x in xs) + '</ul>'
    faults = ''
    for key, name in DOMAINS:
        fs = [f for f in d['faults'] if f['domain'] == key]
        if fs:
            faults += f'<div class="dom"><h3>{name}</h3><dl>' + ''.join(f'<div><dt>{e(f["sign"])}</dt><dd>{e(f["check"])}{c(*f["src"])}</dd></div>' for f in fs) + '</dl></div>'
    refs = ', '.join(r['text'][0].lower() + r['text'][1:] if r['text'][:2] not in ('EC', 'Sp', 'pH') else r['text'] for r in d['reference'])
    cost = f'<p>{c.f(d["cost"])}</p>' if d['cost'] else '<p>Cost not verified yet. We found no price from a source we could check.</p>'
    here = [l for l in LABS['labs'] if d['slug'] in l['devices']]
    ker = ''
    if here:
        ker = f'<p>{e(here[0]["name"])} in Thiruvananthapuram says it can calibrate this type of device.{c("stqc")} Ask for its current scope and price before sending anything.</p>'
    else:
        ker = f'<p>We have not found a Kerala laboratory that publicly lists this device. India\'s guide names three calibration laboratories in the state, in Kannur, Thrissur and Aluva, that you can ask.{c("nhsrc2024")}</p>'
    ker += '<p><a class="lnk" href="/labs/calibration#labs">See the Kerala laboratories <i class="ph ph-arrow-right" aria-hidden="true"></i></a></p>'
    opens = ''
    if d['open']:
        opens = '<div class="od">' + ''.join(f'<article><h3><a href="{e(SRC[o]["url"])}"{ext(SRC[o]["url"])}>{e(SRC[o]["title"])}</a></h3><p>{e(SRC[o]["finding"])}{c(o)}</p><p class="lim">{e(SRC[o]["limits"])} Licence: {e(SRC[o]["licence"])}.</p></article>' for o in d['open']) + '</div>'
    pr = [p for p in PROJ['projects'] if d['slug'] in p['devices']]
    prl = ''.join(f'<li><a href="/labs/redesign#{p["id"]}">{e(p["title"])}</a></li>' for p in pr)
    f = FDA['devices'][d['slug']]
    if f['total'] >= 100:
        shared = ' Infusion and syringe pumps share one FDA code, so this count covers both.' if d['slug'] in ('infusion-pump', 'syringe-pump') else ''
        shared += ' A large recall of foam in these machines explains most of the reports.' if d['slug'] == 'bipap-cpap' else ''
        fda = (f'<p>{f["total"]:,} reports reached the US FDA from 2021 to 2025.{c("openfda")}{shared}</p><ul class="tags">' + ''.join(f'<li>{e(t["term"])} <b>{t["count"]:,}</b></li>' for t in f['top'])
               + '</ul><p class="lim">These are unchecked reports, not failure rates. A common device or a recall raises the number. The terms are the FDA\'s own.</p>')
    else:
        fda = f'<p>Only {f["total"]} reports reached the US FDA from 2021 to 2025, too few to show a pattern.{c("openfda")}</p>'
    notes = ''.join(f'<p class="lim">{c.f(n)}</p>' for n in d['notes'])
    gap = f'<p class="gapn"><b>Gap in the evidence.</b> {e(d["gap"])}</p>' if d['gap'] else ''
    pern = f' {e(d["perNote"])}' if d['perNote'] else ''
    first = (f'<div class="ks"><div>{ring(d["checksPerYear"])}<p><b>{d["checksPerYear"]} checks a year</b><span>in India\'s national guide.{c("nhsrc2024")}{pern}</span></p></div>'
             f'<div><p><b>Checked with</b><span>{e(refs)}</span></p></div></div>')
    body = f'''<section class="lh"><div class="wrap"><p class="crumb"><a href="/labs/devices">Device index</a> / {e(d["group"])}</p><h1>{e(d["name"])}</h1><p class="lede">{c.f(d["does"])}</p>{first}{REVIEW}</div></section>
<section class="ch" id="faults"><div class="wrap"><h2>Common faults, simplest first</h2><p class="stop"><b>When to stop</b>{e(d["stop"])}</p><div class="doms">{faults}</div>{gap}
<p><a class="lnk" href="/labs/assistant?device={d["slug"]}">Ask the fault assistant about this device <i class="ph ph-arrow-right" aria-hidden="true"></i></a></p></div></section>
<section class="ch alt" id="care"><div class="wrap cols"><div><h2>Daily care</h2>{li(d["care"])}</div><div><h2>How it works</h2><p>{c.f(d["how"])}</p><h3>Main parts</h3>{li(d["parts"])}</div></div></section>
<section class="ch" id="checks"><div class="wrap cols"><div><h2>Tests and calibration</h2>{li(d["qc"])}<h3>Reference equipment</h3>{li(d["reference"])}</div><div><h2>Cost</h2>{cost}{notes}<h2>Doing it from Kerala</h2>{ker}</div></div></section>
<section class="ch alt" id="redesign"><div class="wrap"><h2>How it could be better</h2><p class="lede">{c.f(d["redesign"])}</p>{opens}{'<h3>Our redesign briefs</h3><ul class="pl">' + prl + '</ul>' if prl else ''}</div></section>
<section class="ch" id="reports"><div class="wrap"><h2>Problems reported in the US</h2>{fda}</div></section>'''
    return shell(f'/labs/devices/{d["slug"]}', f'{d["name"]}: faults, care and calibration | Medinn Labs', f'{d["name"]}: common faults, daily care, tests, reference equipment and how to do it from Kerala. Every fact is sourced.', body, cites=c)


def p_calibration():
    c = Cites()
    tools = {}
    for d in DEV:
        for r in d['reference']:
            tools.setdefault(re.split(r',| \(', r['text'])[0], []).append(d)
    top = sorted(tools.items(), key=lambda t: -len(t[1]))
    esa = len(tools['Electrical safety analyser'])
    gas = len(tools['Gas flow analyser'])
    rows = ''.join(f'<tr><th scope="row"><a href="/labs/devices/{d["slug"]}">{e(d["name"])}</a></th><td>{d["checksPerYear"]}</td><td>{e("; ".join(r["text"] for r in d["reference"]))}</td></tr>' for d in sorted(DEV, key=lambda d: d['name'].lower()))
    labs = ''.join(f'<article class="lab"><h3>{e(l["name"])}</h3><p class="mut">{e(l["place"])} · {e(l["kind"])}</p><p>{e(l["covers"])}{c(*l["src"])}</p><p class="lim">{e(l["status"])}</p>' + (f'<p><a class="lnk" href="{e(l["url"])}" rel="noopener">{"Read the report" if l["id"] == "kimshealth" else "Visit the site"} <i class="ph ph-arrow-up-right" aria-hidden="true"></i></a></p>' if l['url'] else '') + '</article>' for l in LABS['labs'])
    testers = ''.join(f'<article><h3><a href="{e(SRC[i]["url"])}" rel="noopener">{e(t)}</a></h3><p>{e(SRC[i]["finding"])}{c(i)}</p><p class="lim">{e(SRC[i]["limits"])}</p></article>' for i, t in (('pytutester2022', 'Ventilator tester'), ('nibpcal2025', 'Blood pressure calibrator'), ('sonqusim2024', 'ECG and rhythm simulator'), ('ecgthesis2023', 'Arduino ECG simulator')))
    opts = ''.join(f'<option value="{d["checksPerYear"]}">{e(d["name"])}</option>' for d in sorted(DEV, key=lambda d: d['name'].lower()))
    body = head('Calibration', 'Checking that a device tells the truth', 'Calibration compares a device with a trusted reference and writes down the difference. Here is what India asks for, what it takes, and where to get it done in Kerala.',
                '<p class="rev"><b>Medinn does not issue calibration certificates.</b> For a certificate, use an accredited laboratory.</p>')
    body += f'''
<section class="ch"><div class="wrap"><h2>Why it matters</h2><div class="nums"><div><b>9.2%</b><p>of 1,462 blood pressure devices in English practices were wrong by more than 5 mmHg. None of the practices had arranged calibration.{c('knight2001')}</p></div><div><b>62%</b><p>of 39 phototherapy devices in seven US hospitals gave less light than intensive treatment needs. It cannot be seen by eye.{c('irrad2018')}</p></div><div><b>2 years</b><p>after the last maintenance, errors in Swiss blood pressure devices had grown.{c('zuber2013')}</p></div></div></div></section>
<section class="ch alt"><div class="wrap"><h2>One tool appears again and again</h2><p class="lede">An electrical safety analyser is listed for {esa} of our {len(DEV)} devices, and a gas flow analyser for {gas}. A few hospitals could share both.{c('nhsrc2024')}</p>
<div class="tw"><table><caption>Checks a year and reference equipment in India's national guide</caption><thead><tr><th scope="col">Device</th><th scope="col">Checks a year</th><th scope="col">Checked with</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">The guide says the right interval also depends on the maker's advice, how much the device is used, how critical it is, and where it is kept. A certificate should state the measurement uncertainty.{c('nhsrc2024')}</p></div></section>
<section class="ch" id="labs"><div class="wrap"><h2>Laboratories in Kerala</h2><p class="lede">Accreditation can lapse, and it covers only the tests on its certificate. We could not confirm each laboratory's current status, so check <a href="{e(LABS['nablSearch'])}" rel="noopener">NABL's own search</a> and ask for the scope before you pay.</p><div class="lgrid">{labs}</div>
<h3>What to ask a laboratory</h3><ul class="pl"><li>Is this exact test on your current NABL certificate?</li><li>Will the certificate state the measurement uncertainty?</li><li>What is the price for each device, with travel and tax?</li><li>Do you come to the hospital, and how long will the device be away?</li></ul></div></section>
<section class="ch alt"><div class="wrap"><h2>Open designs for test equipment</h2><p class="stop soft"><b>Screening only</b>These can show that a device needs attention. They do not replace certified calibration.</p><div class="od">{testers}</div></div></section>
<section class="ch" id="cost"><div class="wrap cols"><div><h2>Work out the cost</h2><p class="lede">We found no published price list, so this uses the prices you are quoted. Nothing is sent or saved.</p>
<p class="note">It compares paying for each visit with owning a tester. It leaves out staff time, and a tester you own does not make your results certified.</p></div>
<form class="calc" id="calc"><label>Device<select id="c-dev">{opts}</select></label><label>How many do you have?<input id="c-n" type="number" inputmode="numeric" min="1" max="9999" value="10"></label><label>Checks a year<input id="c-per" type="number" inputmode="numeric" min="1" max="12"></label><label>Quoted price for one check (₹)<input id="c-price" type="number" inputmode="numeric" min="0" placeholder="Your quote"></label><label>Price of the tester (₹)<input id="c-tool" type="number" inputmode="numeric" min="0" placeholder="Your quote"></label><label>Yearly calibration of the tester (₹)<input id="c-toolcal" type="number" inputmode="numeric" min="0" placeholder="Your quote"></label><output id="c-out" for="c-dev c-n c-per c-price c-tool c-toolcal" role="status">Enter a quoted price to see the yearly cost.</output></form></div></section>
<section class="ch alt"><div class="wrap"><h2>How Kerala could do more of this</h2><p class="lede">The state runs a maintenance programme for hospitals under the Directorate of Health Services.{c('keralabme')} In the tertiary hospitals they checked, auditors found no mechanism for regular maintenance.{c('cag2024')} India's guide suggests an agreement with an outside laboratory where there is none nearby.{c('nhsrc2024')}</p>
<ol class="phase3"><li><span class="k">Plan, step 1</span><h3>Know what you have</h3><p>Label every device, teach daily care and run simple safety screening.</p></li><li><span class="k">Plan, step 2</span><h3>Share the test equipment</h3><p>Several hospitals share the costly testers. A partner NABL laboratory signs the certificates.</p></li><li><span class="k">Plan, step 3</span><h3>Build local capacity</h3><p>Apply for accreditation only once there is trained staff, steady demand and a quality system.</p></li></ol><p class="note">This is a proposal. No partner has signed up yet.</p></div></section>'''
    return shell('/labs/calibration', 'Calibrating hospital devices in Kerala | Medinn Labs', 'How often hospital devices should be checked, what equipment is needed, laboratories in Kerala, and a worksheet for the cost.', body, ['/labs/labs.js'], cites=c)


NOTES = [('BPL patient monitor', 'Stuck on the start screen. The team suspected cracked solder joints and reheated them. It then showed live readings.', 'multipara-monitor', 'Repaired'),
         ('Mindray SV300 ventilator', 'Opened and documented. The display and a motor in the gas supply unit were faulty, and the intake filter was full of dust.', 'ventilator', 'Studied'),
         ('Nebuliser', 'Fixed on the bench.', 'nebuliser', 'Repaired'),
         ('Blood pressure cuff', 'Glued back together on the bench.', 'bp-apparatus', 'Repaired'),
         ('Non-invasive ventilator', 'The filters were cleaned. Most healthcare workers are not trained in care like this.', 'bipap-cpap', 'Cleaned'),
         ('Pulse oximeter', 'The sensor was opened to see how it works.', 'pulse-oximeter', 'Studied')]


def p_redesign():
    c = Cites()
    briefs = ''
    for p in PROJ['projects']:
        devs = ', '.join(f'<a href="/labs/devices/{s}">{e(BY[s]["name"])}</a>' for s in p['devices']) or 'All devices'
        briefs += f'''<article class="brief" id="{p['id']}"><header><span class="bn">{p['order']}</span><div><p class="st">{e(p['status'])}</p><h3>{e(p['title'])}</h3><p class="mut">For: {devs}</p></div></header>
<div class="bb"><div><h4>The problem</h4><p>{c.f(p['problem'])}</p><h4>What already exists</h4><ul class="pl">{''.join(f'<li>{c.f(s)}</li>' for s in p['starts'])}</ul></div>
<div><h4>First prototype</h4><p>{e(p['first'])}</p><h4>How we would test it</h4><p>{e(p['test'])}</p></div>
<div><h4>Risk</h4><p>{e(p['risk'])}</p><h4>Where AI could help</h4><p>{e(p['ai'])}</p><h4>Skills needed</h4><p>{e(p['skills'])}</p></div></div></article>'''
    route = ''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in PROJ['route'])
    notes = ''.join(f'<li><a href="/labs/devices/{s}"><b>{e(t)}</b><span>{e(x)}</span><i class="tag">{k}</i></a></li>' for t, x, s, k in NOTES)
    body = head('Redesign lab', 'Seven things worth building', 'Each brief starts from published evidence and an existing design, then sets a test it must pass. All are proposals. None has been built or licensed by Medinn.')
    body += f'''
<section class="ch tight"><div class="wrap">{briefs}</div></section>
<section class="ch alt" id="route"><div class="wrap"><h2>From prototype to licensed device</h2><p class="lede">The route under India's Medical Devices Rules, 2017.{c('mdr2017')} Devices are graded from class A (lowest risk) to D (highest).</p><ol class="route">{route}</ol><p class="note">We read the 2017 text and have not checked later amendments. Confirm the class, forms and fees with CDSCO before you apply.</p></div></section>
<section class="ch"><div class="wrap cols"><div><h2>Who could help in Kerala</h2><p class="lede">These are organisations we would like to approach. None has agreed to work with Medinn Labs.</p><ul class="pl"><li>SCTIMST and its incubator TiMed, for medical device development</li><li>Kerala Medical Technology Consortium, for the local industry network</li><li>MedSpark, the medical device park in Thiruvananthapuram</li></ul></div>
<div><h2>Before accepting a donated device</h2><p>A review of 33 guidelines and 36 studies found that donations work best with planning, training and follow-up.{c('marks2019')} Ask these first:</p><ul class="pl"><li>Did the hospital ask for it, and who will use it?</li><li>Does it work now, and is there a test record?</li><li>Are the manual, accessories and spare parts included?</li><li>Do the plug, voltage and gas fittings match?</li><li>Who will train the staff, and who pays for upkeep?</li><li>Has it been entered in the equipment register?</li></ul></div></div></section>
<section class="ch alt"><div class="wrap"><h2>Field notes from the Repair Café</h2><p class="lede">Six devices from one day in Kozhikode, 18 October 2026.{c('repaircafe')}</p><ul class="fn">{notes}</ul><div class="acts"><a class="btn ghost" href="/repair-cafe">Read about the day</a></div></div></section>
<section class="ch"><div class="wrap"><h2>Pick up a brief</h2><p class="lede">If you can help build, test or fund one of these, tell us which one and what you can bring.</p><div class="acts"><a class="btn" href="mailto:medinnnetworking@gmail.com?subject=Medinn%20Labs%3A%20redesign%20brief"><i class="ph ph-envelope" aria-hidden="true"></i> Email Medinn Labs</a></div></div></section>'''
    return shell('/labs/redesign', 'Redesign lab: seven device briefs | Medinn Labs', 'Seven proposed medical device projects for Kerala, each with the evidence, an open design to start from, a first prototype and a test to pass.', body, cites=c)


def p_evidence():
    order = sorted(SRC.values(), key=lambda s: (-int(s['year']), s['title'].lower()))
    used = [t for t in TYPES if any(s['type'] == t for s in order)]
    regions = [('Kerala', 'Kerala'), ('India', 'India'), ('Elsewhere', 'Elsewhere')]
    reg = lambda s: 'Kerala' if 'Kerala' in s['region'] else 'India' if 'India' in s['region'] else 'Elsewhere'
    rows = ''
    for s in order:
        ds = [d for d in s['devices'] if d in BY]
        dl = 'All devices' if 'all' in s['devices'] else ', '.join(f'<a href="/labs/devices/{d}">{e(BY[d]["name"])}</a>' for d in ds) or 'Maintenance in general'
        hay = ' '.join([s['title'], s['org'], s['where'], s['finding'], s['region'], *[BY[d]['name'] for d in ds]]).lower()
        dv = '*' if 'all' in s['devices'] else ' '.join(ds)
        where = ', '.join(x for x in (s['org'], s['where'], str(s['year'])) if x)
        rows += (f'<li data-t="{s["type"]}" data-r="{reg(s)}" data-d="{dv}" data-q="{e(hay)}"><p class="st">{TYPES[s["type"]]} · {e(s["review"])}</p><h3><a href="{e(s["url"])}"{ext(s["url"])}>{e(s["title"])}</a></h3><p class="mut">{e(where)}</p><p>{e(s["finding"])}</p>'
                 f'<p class="lim"><b>Limits:</b> {e(s["limits"])}</p><p class="meta">{e(s["region"])} · {dl} · We read: {e(s["read"][0].lower() + s["read"][1:])} · Licence: {e(s["licence"])}</p></li>')
    sel = lambda i, label, opts: f'<label>{label}<select id="{i}"><option value="">All</option>' + ''.join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in opts) + '</select></label>'
    n = {k: sum(s['read'] == k for s in order) for k in ('Full text', 'Abstract')}
    body = head('Evidence library', f'{len(SRC)} sources behind these pages', 'What each source found, where, and what it cannot tell you. We summarise and link, and do not copy.')
    body += f'''<section class="ch tight"><div class="wrap"><div class="find"><label for="q">Search the library</label><input id="q" type="search" autocomplete="off" placeholder="Try: oxygen, India, calibration"><div class="sels">{sel('f-t', 'Type', [(t, TYPES[t]) for t in used])}{sel('f-d', 'Device', [(d['slug'], d['name']) for d in sorted(DEV, key=lambda d: d['name'].lower())])}{sel('f-r', 'Place', regions)}</div></div>
<p class="note" id="count" role="status">{len(SRC)} sources</p><ul class="elist" id="list">{rows}</ul><p class="none" id="none" hidden>No source matches. Try fewer filters.</p></div></section>
<section class="ch alt"><div class="wrap"><h2>How we chose them</h2><ul class="pl"><li>Papers were found through PubMed and Europe PMC, and each DOI was checked for retractions and concern notices on {day(CHECKED)}.</li><li>We found two papers on machine learning for ventilators and monitors with an expression of concern. We do not rely on them.</li><li>We checked {n['Full text']} papers against their full text and {n['Abstract']} against their abstract only. Each entry says which.</li><li>Only one source is Medinn's own event.</li></ul></div></section>'''
    return shell('/labs/evidence', 'Evidence library | Medinn Labs', f'{len(SRC)} papers, guidelines, manuals and open designs on hospital device maintenance, with findings and limits.', body, ['/labs/labs.js'])


def p_assistant():
    opts = '<option value="">Choose a device</option>' + ''.join(f'<option value="{d["slug"]}">{e(d["name"])}</option>' for d in sorted(DEV, key=lambda d: d['name'].lower()))
    body = head('Fault assistant', 'Describe the fault', 'Get likely causes and safe first checks, drawn only from our device pages, with links to the sources.')
    body += f'''<section class="ch tight"><div class="wrap ask-w"><p class="stop"><b>If a patient depends on this device now</b>Look after the patient first. Change to another device or support them by hand, and call for help. Do not wait for an answer here.</p>
<div id="as-off" class="rev" role="status">Checking whether the assistant is switched on.</div>
<form id="as-form" hidden><label for="as-dev">Device</label><select id="as-dev" required>{opts}</select><label for="as-q">What is happening?</label><textarea id="as-q" rows="4" maxlength="600" required placeholder="For example: suction is weak, but the gauge reads high"></textarea><p class="note"><span id="as-n">0</span> of 600 characters. Do not include patient details.</p><div class="hp" aria-hidden="true"><label>Website<input id="as-web" tabindex="-1" autocomplete="off"></label></div><button class="btn" id="as-go">Suggest what to check</button></form>
<div id="as-out" aria-live="polite"></div>
<div class="fine"><h2>What it can and cannot do</h2><ul class="pl"><li>It uses only the device page you choose. If the page does not cover your fault, it says so.</li><li>It does not give clinical advice, help bypass an alarm or explain how to open high-voltage or life-support devices.</li><li>It can be wrong. Check every answer against the maker's manual.</li><li>Your question goes to Anthropic, whose Claude model writes the answer, and may be kept there for 30 days. Medinn does not store it.</li><li>There is a limit of 5 questions an hour for each person, and 60 a day in total.</li></ul></div></div></section>'''
    return shell('/labs/assistant', 'Fault assistant | Medinn Labs', 'Describe a hospital device fault and get safe first checks from cited sources.', body, ['/labs/labs.js', '/labs/assistant.js'])


def p_tracker():
    body = '''<section class="lh tight"><div class="wrap"><p class="k">Private pilot</p><h1>Device tracker</h1></div></section>
<section class="ch tight"><div class="wrap" id="app"><p class="note" role="status">Loading.</p></div></section>'''
    return shell('/labs/tracker', 'Device tracker | Medinn Labs', 'Private maintenance tracker.', body, ['/labs/vendor-qrcode.js', '/labs/tracker.js'], index=False, foot=False)


def pages():
    out = {'labs/index.html': p_home(), 'labs/devices/index.html': p_devices(), 'labs/calibration.html': p_calibration(), 'labs/redesign.html': p_redesign(),
           'labs/evidence.html': p_evidence(), 'labs/assistant.html': p_assistant(), 'labs/tracker.html': p_tracker()}
    out.update({f'labs/devices/{d["slug"]}.html': p_device(d) for d in DEV})
    return out


def check_links(out):
    redirects = {r['source'] for r in json.loads((ROOT / 'vercel.json').read_text())['redirects']}
    for name, h in out.items():
        ids = set(re.findall(r'\sid="([^"]+)"', h))
        if '—' in h:
            ERR.append(f'{name}: em dash in the copy')
        for u in re.findall(r'(?:href|src)="([^"]+)"', h):
            u = html.unescape(u)
            if re.match(r'(https?:|mailto:|tel:)', u):
                continue
            path, _, frag = u.partition('#')
            path = path.partition('?')[0]
            if not path:
                if frag not in ids:
                    ERR.append(f'{name}: broken anchor #{frag}')
                continue
            rel = path.strip('/')
            cands = [rel, rel + '.html', (rel + '/index.html').lstrip('/')]
            hit = next((x for x in cands if x in out or (ROOT / x).is_file()), None)
            if not hit and path not in redirects:
                ERR.append(f'{name}: broken link {u}')
            elif frag and hit in out and f'id="{frag}"' not in out[hit]:
                ERR.append(f'{name}: broken anchor {u}')


def main():
    check_data()
    out = {} if ERR else pages()
    if not ERR:
        check_links(out)
    if '--check' in sys.argv and not ERR:
        for name, h in out.items():
            p = ROOT / name
            if not p.is_file() or p.read_text(encoding='utf-8') != h:
                ERR.append(f'{name}: out of date, run build.py')
    if ERR:
        print('\n'.join(ERR))
        sys.exit(f'{len(ERR)} problem(s). Nothing written.')
    if '--check' not in sys.argv:
        for name, h in out.items():
            p = ROOT / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(h, encoding='utf-8')
    print(f'OK: {len(out)} pages, {len(DEV)} devices, {len(SRC)} sources')


if __name__ == '__main__':
    main()
