# Open Diagnostics: teardown labs and hackathons on closed systems (draft 1, 6 Dec 2026)

Internal. Companion to `PLAN.md` and `PROPOSAL.md`. Same rules: no invented statistics, VERIFY marks need a named source, no em dashes, the partner hospital is not named, no vendor is named in public material unless the claim is sourced and checked.

## 1. The observation
Large lab analyzers and IVD setups are mostly sold as closed systems: the instrument, the reagents, the service and often the software come from one vendor, and the money is made on the recurring reagents, not the machine (the common reagent-rental model; VERIFY with contract examples). The owner's firsthand account: on some analyzers a reagent lot is bound to the machine that first scanned its RFID, so the lot cannot be moved to a second analyzer. If the first machine is busy or down, samples cannot be run on the second, and labs need extra capacity just to cope. The effect is that running lab tests needs large infrastructure, which raises the cost of diagnostics for public and private labs.

Treat the lot-binding claim as the owner's account until it is checked per vendor and per model (VERIFY, and do not name vendors in public material before that). Binding can have partly legitimate reasons (calibration per instrument, QC, traceability), so the aim is not to defeat these safeguards but to offer open alternatives that meet the same safety bar.

## 2. What we do, and what we do not
**Do**
1. **Understand.** Teardown labs and Repair Café sessions on devices that are decommissioned or condemned, with the owning institution's written permission. Goal: learn how a device works and fails, and document it.
2. **Build open alternatives** where a point-of-care or open-format device can do the job: glucometer-class and haemoglobin (anaemia) meters, strip and lateral-flow readers, photometric readers, and the software around them.
3. **Fix the surrounding systems:** lab software and middleware, cost-per-test tracking, reagent inventory and lot traceability, QC dashboards, analyzer utilisation, using standard interfaces on instruments the lab lawfully owns.
4. **Educate labs and buyers:** open-system tender specifications, reagent-rental contract literacy, true cost per reportable test.

**Do not**
- Bypass reagent locks, RFID checks, licence keys or firmware protections on in-service instruments, or publish vendor firmware, service manuals or keys. That risks legal exposure, voided service contracts and patient safety. Teardown is for learning and repair of devices the institution may lawfully open, not for cracking commercial systems.
- Use any home-built or modified device for patient results without validation against a reference method and ethics approval.

## 3. Teardown lab protocol (write this before the first session)
- Written permission from the device owner; device status recorded (decommissioned, condemned, out of contract).
- Patient data removed or wiped; no identifiable data leaves the device.
- Decontamination first; biohazard, electrical, laser and high-voltage safety briefing; supervised by a biomedical engineer.
- Every session produces a "device anatomy" record: block diagram, parts list, failure modes, photos, what was learned. Public versions exclude proprietary documents.
- Legal read on licence terms and local rules before publishing anything about a named model.

## 4. Where this meets the disease domains
- Diabetes: glucose, HbA1c, urine albumin; low-cost readers and QC software.
- Anaemia: haemoglobin meters (glucometer-like devices are emerging); validate against a laboratory method (VERIFY burden in Kerala before citing).
- Cardiovascular and hypertension: lipid panel and kidney markers at point of care.
- Cancer: screening aids and sample-handling workflows.
Each project must state which test it replaces or supports and what reference method validates it.

## 5. Open Diagnostics hackathon
**Teams (mixed by design):** a biomedical engineer, a medical student or clinician, a computer engineer, and a management student where possible. 36 to 48 hours at TinkerSpace Calicut, the Build for CMC format, with a lab director and a biomedical engineer as mentors.

**Candidate problem statements (each needs a named clinical or laboratory champion):**
1. Phone-camera reader for urine strips or lateral-flow tests, with calibration cards, lighting control and QC logging.
2. Low-cost photometric haemoglobin meter: design and an accuracy plan against a haematology analyzer.
3. Cost-per-reportable-test and reagent wastage calculator for a lab, with expiry and lot traceability.
4. Open middleware that reads results from a lawfully owned analyzer through its standard output and feeds a simple LIS, with audit trail.
5. Analyzer utilisation and downtime tracker so labs can share capacity and plan reagents.
6. Public "device anatomy" library built from teardown sessions.

**Judging:** a real problem, a champion, a plan to validate, cost per test, safety, and openness. Winners get a pathway into incubation and a validation slot.

## 6. Regulation and validation (VERIFY with a consultant)
IVDs in India fall under the Medical Devices Rules 2017 with IVD-specific risk classes; confirm class and licence route for each idea. For any device producing patient results: method comparison against a reference, precision, interference and stability testing, ethics approval, and a pilot with documented QC. No cost claims until measured.

## 7. First steps
1. Interview 3 to 5 lab heads (public and private) on cost per test, reagent rental terms and downtime; anonymise contracts.
2. Confirm and document the lot-binding behaviour for the specific models the owner has seen.
3. Pick the first decommissioned analyzer for a teardown and secure written permission.
4. Draft the teardown protocol and ethics note; get a legal read.
5. Choose 2 to 3 problem statements for the first Open Diagnostics hackathon and recruit the lab and biomedical mentors.
