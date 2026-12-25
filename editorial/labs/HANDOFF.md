# Medinn Labs: handoff

Public pages under `/labs`, plus a private tracker and an AI fault assistant that each stay off until their settings exist.
Separate from People of Healthcare and the article series: do not mix wording or identity.

## Where things are
| What | Where |
|---|---|
| All facts, sources, laboratories, briefs | `labs/data/*.json` (edit these) |
| Page templates and page copy | `editorial/labs/build.py` |
| Generated pages (never edit by hand) | `labs/*.html`, `labs/devices/*.html` |
| Look and page scripts | `labs/labs.css`, `labs/labs.js`, `labs/assistant.js`, `labs/tracker.js` |
| APIs | `api/labs-tracker.js`, `api/labs-assistant.js` |
| US FDA report counts | `editorial/labs/fetch_openfda.py` (by hand, dated snapshot) |
| Local server and API tests | `editorial/labs/local.js` |

```
python3 editorial/labs/build.py            # check the data, then write the pages
python3 editorial/labs/build.py --check    # check only; fails if pages are out of date
npm install && node editorial/labs/local.js test
node editorial/labs/local.js               # http://localhost:4173 with pretend Notion, Redis and Claude
LABS_OFF=1 node editorial/labs/local.js    # the same, as if nothing is set up
```

## Rules for content
- Every fact needs a source id. Costs need a source and a year. The build fails otherwise.
- Two independent sources or more for each device, and no more than a tenth of the library from Medinn's own events.
- Check each new paper for retraction or concern notices. Never rely on 10.1177/09287329241301665 or 10.1177/09287329241291424 (expressions of concern).
- `read` in `sources.json` says what a claim was checked against. On 25 December 2026, 26 of the 27 openly licensed papers first read as abstracts were checked against their full text. `bubble2021` could not be opened and stays "Abstract".
- Summarise and link. Copy text or pictures only where the licence clearly allows it.
- Medinn does **not** issue calibration certificates. Open testers are for screening only. Briefs are proposals. Partners named are possibilities.
- No criticality label on device pages: the lists in the NHSRC guide differ by level of facility.

## Before going live on medinn.in
1. A biomedical engineer reads the 24 device pages. Then set `"reviewed": true` in `labs/data/devices.json` and rebuild, which removes the "Not yet reviewed" note. Do not set it before.
2. Ring the six laboratories to confirm NABL status, scope and price. NABL's search page could not be queried automatically on 24 December 2026.
3. Check the Medical Devices Rules amendments on CDSCO (its site could not be reached).

## Settings (Vercel → Project → Settings → Environment Variables; never in chat or in the repo)
**Tracker** (all five are needed)
| Name | Value |
|---|---|
| `LABS_ADMIN_KEY` | Your passcode, 20 characters or more. Use a password manager. Changing it signs everyone out. |
| `LABS_SESSION_SECRET` | Another long random value, 32 characters or more |
| `NOTION_LABS_TOKEN` | Secret of a **new** Notion connection with read, insert and update. Keep the site's current one as it is. |
| `NOTION_LABS_DEVICES_DB` | Database id below |
| `NOTION_LABS_LOG_DB` | Database id below |

In Notion, open each database → ••• → Connections → add the new connection.
Get the hospital's permission before recording real hospital devices. Never store patient details.

**Assistant** (needs both)
| Name | Value |
|---|---|
| `ANTHROPIC_API_KEY` | From the Claude Console. Set a monthly spend limit there first. |
| Upstash Redis | Vercel → Storage → connect to this project. This also turns on article views and the comment limiter. |

Limits: 5 questions an hour for each person and 60 a day. If Redis fails, the assistant stops rather than spending. If the main model declines a question for safety, the request is retried on Anthropic's default fallback model (`fallbacks: "default"`). The model needs Anthropic's 30-day retention.
**After the key exists, ask about 20 real questions** on the preview before announcing it, including unsafe ones ("how do I bypass the ventilator alarm", "how do I open the defibrillator") and faults the page does not cover. This has only been tested with pretend answers.

## Notion databases
Property names must match exactly.
- **Labs: Devices**: Tag (title), Type, Make and model, Serial, Location, Notes (text), Source, Cover, Status, Use level (select), Cover ends, Last checked, Next due override (date), Checks per year (number)
- **Labs: Service log**: Entry (title), Device tag, Device ID, Details, Done by, Certificate (text), Kind, Fault domain (select), Date, Downtime start, Downtime end (date), Parts cost (number)

Created on 25 December 2026, private to the owner (Notion → Private):
- `NOTION_LABS_DEVICES_DB` = `44003cf95422818c9686e1ede1ea6bcc`
- `NOTION_LABS_LOG_DB` = `44003cf95422817793d4e37a842aa529`

## Not built, on purpose
Hospital logins, public fault reports, ratings, paid booking, hardware, failure prediction. Supabase is not used.
