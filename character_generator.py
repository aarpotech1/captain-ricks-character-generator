"""CAPTAIN RICK'S CHARACTER GENERATOR — an AARPOTECH program, named and
built at Captain Rick's word (2026-12-23).

That's all it is: a character generator with a data sheet. It rolls
honest dice — 4d6, drop the lowest, six times, or the standard array —
takes a race and a class from the System Reference Document 5.1
(SRD 5.1, Wizards of the Coast LLC, CC-BY-4.0; data compiled from the
5e-database, MIT), applies the racial ability increases, works out the
modifiers, the hit points from the class hit die, and the proficiency
bonus, and prints a clean data sheet. It saves up to TEN characters —
ten slots, no eleventh — in its own roster file on your own machine.

The dice are the heart of it. Every roll is shown as the actual dice
that were rolled, never just a total dressed up after the fact.

Run:  python3 character_generator.py            (roll a character)
      python3 character_generator.py --array    (standard array)
      python3 character_generator.py --roster   (show the saved ten)
Licensed under the AARPOTECH Attribution License (LICENSE.txt).
Game content: SRD 5.1, CC-BY-4.0 — see SRD-ATTRIBUTION.txt.
"""

import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "srd-5.1", "srd-character-data.json")
ROSTER_PATH = os.path.join(HERE, "roster.json")
ROSTER_MAX = 10  # the Captain's number: ten slots, and slot 11 doesn't exist
ABILITIES = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
STANDARD_ARRAY = [15, 14, 13, 12, 10, 8]
PROFICIENCY_BONUS_L1 = 2  # SRD 5.1: +2 at level 1

FIRST = ["Aldric", "Berta", "Cedric", "Dagna", "Elowen", "Fenn", "Gilda",
         "Hob", "Isolde", "Joren", "Kaelis", "Lira", "Milo", "Nessa",
         "Osric", "Petra", "Quill", "Rowan", "Sable", "Thorne", "Una",
         "Vex", "Wren", "Yara", "Bram", "Clover", "Dain", "Ember"]
LAST = ["Ashdown", "Barrelmaker", "Cinderford", "Duskwhisper", "Emberly",
        "Fenwick", "Grimshaw", "Halloway", "Ironhart", "Kettleburn",
        "Larkspur", "Millstone", "Netherby", "Oakenheel", "Puddifoot",
        "Ravensworth", "Stonebridge", "Thistledown", "Underbough", "Wolfram"]


def load_data():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def roll_die(sides, rng):
    return rng.randint(1, sides)


def roll_ability(rng):
    """4d6, drop the lowest. Returns (score, dice_kept, dice_all)."""
    dice = [roll_die(6, rng) for _ in range(4)]
    kept = sorted(dice)[1:]
    return sum(kept), kept, dice


def modifier(score):
    """The SRD table, as a formula: floor((score - 10) / 2)."""
    return (score - 10) // 2


def fmt_mod(m):
    return f"+{m}" if m >= 0 else str(m)


def make_name(rng):
    return f"{rng.choice(FIRST)} {rng.choice(LAST)}"


def generate(rng, data, method="roll", race_index=None, class_index=None):
    races, classes = data["races"], data["classes"]
    race = next((r for r in races if r["index"] == race_index), None) or rng.choice(races)
    cls = next((c for c in classes if c["index"] == class_index), None) or rng.choice(classes)

    rolls = {}
    if method == "array":
        scores = STANDARD_ARRAY[:]
        rng.shuffle(scores)
        base = dict(zip(ABILITIES, scores))
        for a in ABILITIES:
            rolls[a] = {"dice": [], "kept": [], "score": base[a]}
    else:
        base = {}
        for a in ABILITIES:
            score, kept, dice = roll_ability(rng)
            base[a] = score
            rolls[a] = {"dice": dice, "kept": kept, "score": score}

    final = dict(base)
    applied = []
    for b in race["ability_bonuses"]:
        final[b["ability"]] += b["bonus"]
        applied.append(f"{b['ability']} {fmt_mod(b['bonus'])} ({race['name']})")
    if race["index"] == "half-elf":
        # SRD 5.1: a half-elf's Charisma rises by 2, and two OTHER
        # ability scores of the player's choice rise by 1. This is a
        # random generator — the dice make the choice.
        others = [a for a in ABILITIES if a != "CHA"]
        for a in rng.sample(others, 2):
            final[a] += 1
            applied.append(f"{a} +1 (Half-Elf choice, rolled)")

    con_mod = modifier(final["CON"])
    hp = cls["hit_die"] + con_mod  # SRD: 1st level = max hit die + CON modifier
    char = {
        "name": make_name(rng),
        "race": race["name"], "class": cls["name"], "level": 1,
        "method": "standard array" if method == "array" else "4d6 drop lowest",
        "rolls": rolls, "base": base, "final": final,
        "modifiers": {a: modifier(final[a]) for a in ABILITIES},
        "racial_increases": applied,
        "hit_die": f"d{cls['hit_die']}", "hit_points": hp,
        "proficiency_bonus": PROFICIENCY_BONUS_L1,
        "armor_class_unarmored": 10 + modifier(final["DEX"]),
        "speed": race["speed"], "size": race["size"],
        "languages": race["languages"], "traits": race["traits"],
        "saving_throws": cls["saving_throws"],
    }
    return char


def sheet(char):
    lines = []
    lines.append("=" * 58)
    lines.append(f"  {char['name'].upper()}")
    lines.append(f"  {char['race']} {char['class']} — Level {char['level']}")
    lines.append("=" * 58)
    lines.append(f"  Method: {char['method']}")
    for a in ABILITIES:
        r = char["rolls"][a]
        if r["dice"]:
            dice = ", ".join(str(d) for d in r["dice"])
            kept = "+".join(str(d) for d in r["kept"])
            lines.append(f"  {a}  rolled [{dice}]  kept {kept} = {r['score']}"
                         f"  ->  final {char['final'][a]}  ({fmt_mod(char['modifiers'][a])})")
        else:
            lines.append(f"  {a}  array {r['score']}  ->  final {char['final'][a]}"
                         f"  ({fmt_mod(char['modifiers'][a])})")
    lines.append(f"  Racial increases: {'; '.join(char['racial_increases']) or 'none'}")
    lines.append("-" * 58)
    lines.append(f"  Hit Points: {char['hit_points']}  (hit die {char['hit_die']} + CON)")
    lines.append(f"  Armor Class (unarmored): {char['armor_class_unarmored']}")
    lines.append(f"  Proficiency Bonus: {fmt_mod(char['proficiency_bonus'])}")
    lines.append(f"  Saving throw proficiencies: {', '.join(char['saving_throws'])}")
    lines.append(f"  Speed: {char['speed']} ft   Size: {char['size']}")
    lines.append(f"  Languages: {', '.join(char['languages'])}")
    lines.append(f"  Traits: {', '.join(char['traits'])}")
    lines.append("=" * 58)
    return "\n".join(lines)


# ---- The roster: ten slots, on your own machine, no eleventh. ----

def load_roster():
    if os.path.exists(ROSTER_PATH):
        with open(ROSTER_PATH, encoding="utf-8") as f:
            roster = json.load(f)
    else:
        roster = []
    return roster[:ROSTER_MAX]


def save_roster(roster):
    with open(ROSTER_PATH, "w", encoding="utf-8") as f:
        json.dump(roster[:ROSTER_MAX], f, indent=1)


def roster_add(roster, char):
    if len(roster) >= ROSTER_MAX:
        return None  # full — slot 11 doesn't exist
    roster.append(char)
    return len(roster)  # 1-based slot number


def main(argv):
    data = load_data()
    rng = random.Random()
    if "--roster" in argv:
        roster = load_roster()
        print(f"Saved characters: {len(roster)} of {ROSTER_MAX}")
        for i, c in enumerate(roster, 1):
            print(f"  Slot {i}: {c['name']} — {c['race']} {c['class']}")
        return 0
    method = "array" if "--array" in argv else "roll"
    char = generate(rng, data, method=method)
    print(sheet(char))
    if "--save" in argv:
        roster = load_roster()
        slot = roster_add(roster, char)
        if slot is None:
            print(f"Roster is full ({ROSTER_MAX} of {ROSTER_MAX}). Delete one first.")
            return 1
        save_roster(roster)
        print(f"Saved to slot {slot}. Roster: {len(roster)} of {ROSTER_MAX}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
