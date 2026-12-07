# STANDING: a 16-bit RPG journey through "The embodied language of hierarchy"

Style: **16-bit Pixel RPG** (original sprites, UI, font and chip music; no existing game's names, characters, frames or melodies). Source: Article 003, final draft (`source-article-003.txt`). Voice: the author's own, first person, recorded line by line.

## The idea
A ward round is already a game screen: everyone in formation, one person speaks, the rest stand and wait for a prompt. The film takes that literally. The hero walks an overworld from town to town; each town is one place in medical college where hierarchy was *felt in the body*. In each, the camera closes in: the room, the posture, the portrait's face, the dialog box. Nothing is scored by a villain. The "enemy" is a convention nobody wrote down.

**One mechanic carries the argument: the STAND meter.** A status bar (HP-style) shows how long the party has been on its feet and how much it costs to ask a question. It never refills by effort; it only refills when a chair appears. Pixel language for the article's central claim: *behaviour follows design.*

**Colour code of the series becomes the UI skin** (red = critique, black on white = insight, blue = evidence): the dialog box is blue when evidence speaks (a study card), red-framed when a system is criticised, white/black when the author reflects. One protected colour thread: **a small blue folding chair** that shows in the first town as a missing prop and is finally placed in the last.

## Three candidate structures
1. **Overworld tour.** Top-down map; each town a chapter entered by a door transition; between towns the hero walks a road while one line of voice plays. Strong: matches "town to town" from the brief and the article's own sequence of places. Risk: can feel like a list unless a mechanic escalates.
2. **One long battle.** A turn-based duel "Student vs. Convention": each incident is a move, the logbook is the final boss. Strong drama. Risk: turns people into enemies, which the article refuses ("no aim at individuals"), and the evidence section has no place in a duel.
3. **Save files.** Each incident is a save slot opened as a flashback (thumbnail expand + mosaic). Strong for memory and chronology. Risk: static; the argument about *what to change* has nowhere to walk.

**Choice: 1, with 3 inside it and a short 2 at the centre.** Overworld tour as the spine; each town is entered like a save file (mosaic); the logbook town stages the one battle, where the boss's only attack is "Why make an issue out of nothing?" and the hero's only winning command is to **ask**.

## Route (about 7 minutes, ~46 lines of voice)
| # | Place | What the body feels | Closest article moment | Palette / sound |
|---|---|---|---|---|
| 0 | **Title: STANDING / PRESS START**; attract mode shows a round of 6 figures, none sitting | | Abstract | full colour, quiet pulse lead |
| 1 | **Ward Round Hall** (2½ hours) | legs ache; STAND meter drains in real time; nobody sits | "Standing" | colour slowly desaturates one step per minute of game time |
| 2 | **Corridor of Reflex** | the hero stands when a senior enters nobody asked; the hand cursor hesitates | "almost reflexive need to stand" | 4-step palette, cursor stops |
| 3 | **Logbook Town** (first-year anatomy) | the page that says *Dr.* but not *Sir*; summoned back from the hostel | "When respect becomes an expectation" | red-frame box, a single sad bass note |
| 4 | **Duty Roster Hall** (obstetrics) | a question about a schedule is answered with "which college were you at?" | same | red box; text blips go flat |
| 5 | **The Class** (final-year medicine) | the hero sits; a tear sprite falls; the room gets very still; **no music**, only the text blips | the appearance remarks | palette collapse to 4 colours, true silence; no joke is shown, only the hero's face and the laughter as a rising noise tick |
| 6 | **Signature Gate** (the logbook, the junior resident's line) | the Malayalam sentence appears in the box in full | "The logbook, the signature and the price of asking" | the one battle: boss = a gate with a pen icon; commands: *Comply / Stay silent / Ask*; "Ask" costs STAND |
| 7 | **Cave of the Hidden Curriculum** | how it reproduces; a junior becomes a senior mid-walk and the sprite changes | hidden curriculum, ragging, "hierarchy reproduces itself" | blue study-card boxes (evidence), echo grows |
| 8 | **Do not mistake our fear for respect** | silence vs agreement shown as two identical rooms with different palettes | the fear/respect passage | hold while palette changes, no motion |
| 9 | **The Bedside** (the patient) | the patient becomes the audience; a folding chair item-get fanfare | "The patient is also part of this conversation", evidence on chairs | colour floods back by dither wave; STAND meter refills |
| 10 | **Induction Hall** (the proposal) | name tags with *the person's own* preferred form; the question *Why can't we simply ask?* | "What if we changed the way we address each other?" | full colour, full band returns |
| 11 | **Save screen** | SAVE? with the open question; hero stands at the door and, for the first time, sits | closing | last slot written, menu closes, silence |

## What the film must stay true to (from the article and the series' tone guide)
- First person, reflective, no invented statistics: every number on screen is one the article cites (14 studies and 10/3/1; 51 hospitalists, 38 of 60 vs 5 of 65; 240 students, 87%; 410 junior doctors, 43% and 71%) and each carries its source card in blue.
- No faces for real people: professors, residents and seniors are tall silhouettes with a text icon, never named, never caricatured. "I do not suggest every professor behaves this way" is spoken once, early.
- The tears scene is shown with restraint: the hero's portrait, the silence, nothing mocking.
- Both halves of the argument: the hierarchy medicine *needs* (emergency roles, supervision) gets its own short town-free beat, then the entangled hierarchy of deference.
- Ends on the proposal and the limit of the proposal ("changing address will not change dependency alone"), not on a victory.

## Delivery
1. **HTML journey** (`index.html` in the project folder): playable with arrow keys or tap, typed dialog, STAND meter, chip music in WebAudio. Each dialog line plays the author's recording when `voice/NN.mp3` exists and falls back to typed text only, so it works before the recording is done.
2. **Film**: the same page rendered frame by frame to 1080p/24 fps with the voice and score mixed (the library's `core/` renderer), `.srt` exported from the same line list.
3. Original content only, so no LemoLab credit or watermark (films outside `styles/` are the user's).
