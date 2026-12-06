# MedTech Malabar: working plan (draft 1, 6 Dec 2026)

Owner: Dr. Sidharth Narayanan (strategist). Internal. Not on the public site (`editorial/` is in `.vercelignore`).
Rules: no invented statistics; every burden figure below is marked VERIFY and needs a named source before it appears anywhere public. Do not name the partner hospital.

## 1. Thesis
Malabar has plenty of software ideas and very little hardware. Hardware is where clinical access and affordability are actually decided. So MedTech Malabar leads with **hardware that closes a care gap for a high-burden disease**, with software as the layer on top (data, reports, remote review), and Calicut as the hub where a ward problem becomes a prototype, a validated device and a startup.

Existing pieces to build on: IEDC GMC Kozhikode, TinkerSpace Calicut and TinkerHub, NIT Calicut (CIEI incubation), Kerala Startup Mission, the Repair Café bench (devices opened and understood), the Build for CMC hackathon format, and incubation with a partner hospital.

## 2. Choosing the disease segments
Pick 4 segments, with a fifth held in reserve. Selection test for each: (a) large local burden, (b) a measurement or care gap a device can close, (c) clinicians nearby who will validate, (d) a buildable first prototype in 3 to 6 months.

| # | Segment | The gap a device can close | Why it fits Calicut hub |
|---|---|---|---|
| 1 | **Hypertension** | Care is still single-visit point-of-care BP; around-the-clock monitoring is out of reach | Flagship: ABPM (section 3) |
| 2 | **Diabetes** | Glucose, foot, eye and kidney complications screened late; follow-up gaps | Footwear/foot-pressure and neuropathy screening, retinal screening aids, CGM data tooling |
| 3 | **Cancer** | Late detection, scattered care, community-level screening gaps | Oral cancer screening aids, nutrition and symptom monitoring, links to the Karkinos conversation in PoH |
| 4 | **Cardiovascular and stroke** | Late recognition, ECG access outside hospitals | Low-cost ECG patch/handheld, triage tools for primary care |
| 5 (reserve) | **Respiratory / COPD** or **maternal and neonatal** | Home oximetry, spirometry; neonatal monitoring | Quintubate (neonatal) is already in PoH; pick after the first four are running |

Burden evidence to collect (VERIFY, do not publish until sourced): Kerala prevalence of hypertension and diabetes (NFHS, ICMR-INDIAB, Kerala NCD surveys), Kerala cancer registry data for Malabar, cardiovascular mortality. Task: one-page sourced burden sheet per segment. Where Malabar specific data does not exist, say "Kerala" and not "Malabar".

## 3. Flagship: an affordable ABPM (ambulatory blood pressure monitor)
**The problem (owner's observation, VERIFY the price claim with 3 current quotes):** hypertensive patients need around-the-clock readings (day and night, including night-time dipping), but access is mostly a single clinic reading. Branded ABPM units from large manufacturers are priced roughly Rs 50,000 to Rs 1,00,000, so most clinics and primary hospitals do not own one. Goal: a validated unit that a district hospital, a primary care clinic or a PHC can afford, and that can be lent per 24 hours.

**What it is technically (orientation, to be confirmed by the engineers):**
- Oscillometric cuff, miniature pump, bleed valve, pressure sensor, microcontroller, battery, BLE to a phone.
- Programmable schedule (for example more frequent by day, less frequent at night), with event button and diary.
- Software: 24 hour report, daytime/night-time averages, dipping pattern, load and variability, exportable PDF for the clinician. Data stays on the phone or in a consented store.

**The part that decides everything: validation.** A BP device is only worth building if it is validated against an accepted standard (international universal validation protocol, ISO 81060-2 family) in a clinical study with a real patient sample. Plan the validation study at the start, not the end. This is also the natural project for IEDC, community medicine and cardiology faculty, and a publishable paper.

**Regulatory (VERIFY with a consultant before design freeze):** medical device rules in India (CDSCO, Medical Devices Rules 2017) cover BP monitors; confirm risk class, manufacturing licence route and testing (electrical safety, EMC, biocompatibility of the cuff). Budget for it.

**Phasing:**
1. Months 0 to 2: needs-finding with cardiology and medicine faculty and 10 to 15 patients who wore a branded ABPM; teardown of 1 to 2 existing units at the bench (Repair Café style); written spec; bill-of-materials cost target.
2. Months 2 to 5: bench prototype (cuff, pump, sensor, schedule); accuracy checks against a reference mercury/validated device on volunteers (informal, not the validation study).
3. Months 5 to 9: wearable-grade prototype, app, report; ethics approval; protocol for the formal validation study.
4. Months 9 to 15: formal validation study; regulatory pathway; pilot at two to three sites; first small batch.
5. After validation: startup spin-out, with a partner hospital as launch customer and a lending model for PHCs.

**Team to assemble:** one embedded/firmware engineer, one analog/sensor person, one mechanical (pump, cuff, enclosure), one app developer, a clinical lead (cardiology or medicine), a biostatistician for validation, a regulatory advisor. Sources: NIT Calicut electronics and mechanical, TinkerHub, iHub biomedical engineers.

**Risk list:** accuracy drift and motion artefact; cuff fit for arm sizes; battery for 24 hours; patient comfort at night; calibration; liability. Each needs an owner in the spec.

## 4. Other hardware projects (each gets a one-page brief before any build)
- Hypertension: home BP with BLE logging, hypertension-in-pregnancy cuff, white-coat/masked hypertension decision aid on ABPM data.
- Diabetes: foot-pressure and neuropathy screening, retinal photo adapter for a phone, glucometer data capture for PHC registers.
- Cancer: oral cavity imaging aid for ASHA/primary care, nutrition tracking device and app (links to the nutrition oncology work).
- Cardio: single-lead ECG patch, auscultation (digital stethoscope) with triage.
- Hospital operations (software that touches hardware): biomedical equipment maintenance tracker, device uptime and condemned-device registry (comes straight from the Repair Café).

Rule from the thesis: every software project must name the hardware or measurement it depends on.

Diagnostics (open point-of-care and lab systems): see `DIAGNOSTICS.md`.

## 5. Programme and activities (what actually creates traction)
**Pipeline (existing): Ideation, Prototyping, Product, Startup.** Concrete activities per stage:

1. **Ideation**
   - Clinical Problem Bank: faculty, interns and nurses submit ward problems on a simple form; tagged by segment. Target 50 problems in the first quarter.
   - Needs-finding rounds: students shadow a ward for a day and write up problems (supervised).
   - Segment ideathons: one per disease segment.
2. **Prototyping**
   - Build for CMC, repeat as a series: Hypertension, Diabetes, Cancer editions, each with a named clinical mentor and a defined deliverable.
   - Device Teardown Labs and Repair Café sessions (monthly): the bench that trains people and surfaces problems.
   - Open bench hours at TinkerSpace for medical students and engineers.
3. **Product**
   - Clinical Validation Desk: help teams plan accuracy studies and ethics submissions.
   - Regulatory and standards clinic: quarterly session with a consultant.
   - Pilot placements at partner hospitals.
4. **Startup**
   - Incubation with a partner hospital, mentors, KSUM and IEDC links, grant and investor sessions.
   - Demo day each year; a MedTech Malabar showcase.

**Social innovation challenges (traction and visibility):**
- "Round the Clock" challenge: affordable 24 hour BP monitoring (ABPM-linked, open to teams and student groups).
- "Sugar and Feet": diabetic foot and complication screening for community use.
- "Early Detection Kerala": low-cost cancer screening aids for ASHA and primary care.
- "Fix It" challenge: keep hospital equipment running (builds on the Repair Café).
- Each challenge has a clinical mentor, a one-page problem statement, a small prize and a pathway into the incubator for the best teams.

## 6. Hub design: Calicut as the centre
- **Clinical:** Government Medical College Kozhikode (IEDC), partner hospital (unnamed publicly), other Kozhikode hospitals for pilots.
- **Engineering:** NIT Calicut (CIEI), TinkerSpace Calicut and TinkerHub, iHub biomedical engineers.
- **Management and venture:** IIM Kozhikode (conceptual so far, VERIFY any real tie before naming), KSUM.
- **Roles:** Medinn as strategist and convenor; IEDC CMC as the student engine; TinkerSpace as the build floor; hospital as validation site; NIT Calicut for engineering depth.
- Governance: a small steering group, a monthly review of projects against the stage gates, one public page.

## 7. Stage gates (so projects do not stall)
- Gate 1 (Problem): a named clinical champion, a written problem statement, a target user, a cost target.
- Gate 2 (Prototype): works on the bench against a reference; a decision on who builds what.
- Gate 3 (Product): validation protocol approved by an ethics committee; regulatory route confirmed.
- Gate 4 (Startup): validated result, a launch customer, a team that can run a company.

## 8. First 90 days
- Weeks 1 to 2: lock segments; write the 4 burden sheets (sourced); get 3 ABPM price quotes; list ABPM clinical contacts.
- Weeks 3 to 4: open the Clinical Problem Bank; recruit the ABPM core team; teardown of an ABPM unit at the bench.
- Weeks 5 to 8: ABPM spec and cost target signed off by the clinical lead; ethics and validation study outline; first segment hackathon (Hypertension).
- Weeks 9 to 12: bench prototype v0; launch "Round the Clock" challenge; first monthly Repair Café / teardown session; steering group meeting.

## 9. Decisions needed from the owner
1. Segments: confirm hypertension, diabetes, cancer and one of cardiovascular or reserve.
2. ABPM: clinical lead (which department), and whether the partner hospital is the launch site.
3. Legal home: Medinn is not registered; the incubator may need a vehicle (company, society or via IEDC/college). Decide before any grant, IP or hardware ownership discussion.
4. IP: who owns what comes out of student teams and the college.
5. Budget and funding sources (KSUM, grants, CSR, hospital).

## 10. To verify before anything goes public
ABPM price range; burden figures; CDSCO class and route; IIM Kozhikode tie; any clinic or partner name.
