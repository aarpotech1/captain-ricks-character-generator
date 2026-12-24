CAPTAIN RICK'S CHARACTER GENERATOR — by AARPOTECH
==================================================
A random character generator with a data sheet. That's all it is.

Press the button and the dice decide: ability scores rolled 4d6
(drop the lowest), race and class coming up by the roll, and the
data sheet filling in from the numbers that fall — racial ability
increases, modifiers, hit points from the class hit die, proficiency
bonus, saving throws, speed, languages, traits. Manual race/class
picks exist as a side option; the random roll is the heart.

IT SAVES UP TO 10 CHARACTERS — ten slots in the roster, each holding
a full data sheet, saved on your own machine in the program's own
data (roster.json beside the program; the panel keeps its roster in
your own browser on your own machine). Save, load, delete per slot,
and the count shown honest: 3 of 10. Slot 11 doesn't exist.

THE DICE — the full set, d4 d6 d8 d10 d12 d20 and percentile d100,
with the d20 front and center. The panel's dice tumble when you roll
them; the number they settle on is the true roll, generated first —
the animation is the show, never a rigged landing.
The study behind the dice table is in DICE-AND-RULES-STUDY.txt.

RUN IT
- The panel: open character-generator-panel.html in any browser.
  iPhone Safari and Android Chrome included, honest degradation,
  never a dead button.
- The core:  python3 character_generator.py
             python3 character_generator.py --array   (standard array)
             python3 character_generator.py --save    (roll + save a slot)
             python3 character_generator.py --roster  (show the ten)
- Install:   python3 install.py [folder]   (checksum-verified copy)
- Uninstall: python3 uninstall.py          (in the installed copy)
- Updates:   python3 updater.py            (free update packages
             from the house, checksum-verified, applied in order)

CREDITS (the full roll is CREDITS.txt — nobody rides unnamed)
- The game: SRD 5.1 by Wizards of the Coast LLC, CC-BY-4.0
  (see SRD-ATTRIBUTION.txt).
- The data: the 5e-database, by the 5e-bits community, MIT.
- The icons: Lorc and Delapouite, game-icons.net, CC BY 3.0
  (see ASSETS-AND-LICENSES.txt).
- The face: Captain Rick's own picture, from his own library.
- The program: AARPOTECH.

PRICE: $0.99 out the door. NO DEMO — one product.
Updates are free, by update package, for the life of the program.

Captain Rick's Character Generator, by AARPOTECH.
Compatible with fifth edition — "5E compatible."

A free cookie rides in every package from this house — the Captain's gift, an open invitation. It is offered, never forced: ACCEPT ALL COOKIES takes it, REJECT ALL COOKIES leaves it. See COOKIE-CONSENT.txt.

----------------------------------------------------------------
FINE PRINT
----------------------------------------------------------------
        ******************************************
        *      AARPOTECH · SEAL OF INTEGRITY      *
        ******************************************
        True words in the papers. Honest counts
        on the bench. Nothing forced on anybody.

Everything we sell is a program that we package.

FCC NOTICE — RECEIVE-ONLY SOFTWARE. This program is software only. It contains no radio transmitter and no radio receiver, it emits no radio-frequency energy, and it is not a radio frequency device under 47 CFR 2.801 or 47 CFR Part 15; no FCC equipment authorization is required for this software, none is held for it, and AARPOTECH claims no FCC certification, approval, or endorsement for it. The program reads data published for the public (such as USGS and NASA feeds) and plays, by link, the streams that licensed stations publish for the public, over your own device's internet connection; the stations — not this program — hold the FCC licenses for their transmissions. Any radio hardware you use with this program (your telephone, or a receiver or antenna you supply) is the equipment of its own manufacturer, which is responsible for that hardware's compliance with Part 15 of the FCC Rules; the maker of this software is not the manufacturer of your hardware. Operation of any radio frequency device is subject to the condition that it must not cause harmful interference (47 CFR 15.5). This software is not designed or marketed to receive cellular telephone frequencies, and it must not be used to intercept private communications (47 CFR 15.9 and 15.121; 18 U.S.C. 2511; 47 U.S.C. 605).


THE CAPTAIN'S COMPILED NOTES
----------------------------
The Captain's own notes for this build — compiled and edited
from the note papers in this folder — stand in COMPILED-NOTES.txt,
distributed with her papers under the house Notes Law
(December 23, 2026).

=====================================================================
TESTERS WANTED — CAPTAIN RICK'S CHARACTER GENERATOR
=====================================================================
The Captain is asking for testers, and for design help, to bring
her up to par.

What to test: a character at every race and class combination; the 4d6-drop-lowest dice road; and the printed sheet.

How to report: open an Issue on her GitHub repo and say what you
pressed, what happened, and your device and browser. Design help
is welcome by the same road.

THE CAPTAIN'S PROMISE: testers and design helpers whose work lands
in the build will be mentioned in the final build for their
attributes — your name in her credits, for what you gave.

