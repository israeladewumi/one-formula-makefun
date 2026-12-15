"""One Formula, Same Face — make.fun entry.

Writes one reusable AI image formula to /output/entry.txt: a face,
style and light locked verbatim across three scenes, a prompt
template with named slots and defaults, and a pass/fail checklist.

Lock design
-----------
The formula is built around two verbatim locks. FACE pins the
identity (proportions, eye spacing, mole, hairline) and STYLE/LIGHT
pins the render (film look, palette, key/rim angles, colour
temperatures, contrast). The user pastes those two blocks
character-for-character into every generation and changes only the
named {slots} — scene, pose, wardrobe, camera. Keeping the locks
byte-identical is what stops the model drifting: paraphrasing a face
description re-rolls the identity, while a verbatim paste re-anchors
it. Recasting is the deliberate exception: swap the FACE block alone
and the same style/light machinery produces a new character. The
TEMPLATE line shows the assembly order, SCENES proves the locks hold
across three settings, and CHECK turns each locked feature into a
pass/fail question so drift is caught, not debated.
"""

import os

ENTRY = """ONE FORMULA,SAME FACE:paste FACE+STYLE/LIGHT verbatim;change {slots} only;swap FACE alone to recast.
FACE—Adaeze,34,Nigerian:oblong face,jaw 0.72×cheeks,rounded chin;almond dark-brown eyes,1.1 eye-widths apart;straight low brows;broad nose,wide nostrils;full lips,lower>upper;deep-brown skin,pores,2mm mole left cheek;black centre-part jaw bob,straight hairline.
STYLE/LIGHT—photoreal 35mm,fine grain,matte skin;teal/amber/cream only;soft key 45° camera-left 3200K,rim right 5600K,4:1 contrast.
TEMPLATE:[FACE]+[STYLE/LIGHT]+{scene=cream studio}+{pose=seated,chin level}+{wardrobe=teal dress}+{camera=85mm waist-up};same face-ref;no filter,wax skin,extra fingers,neon.
SCENES—Adaeze,locks verbatim:1 studio/teal dress/seated.2 Lagos bookshop/amber coat/standing.3 night train/cream knit/three-quarter.
CHECK:1.1-eye gap+left mole?almond unenlarged eyes?5 fingers,joints bend?key left/rim right?teal/amber/cream,no neon?pores+grain,not plastic?bob/hairline same?Any no:reroll,fix that slot."""

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8, 1-1000 chars, real text.

    Newlines are allowed (the formula is multi-line); leading or
    trailing whitespace is not, so the written file is the entry
    plus one trailing newline.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    entry.encode("utf-8")  # raises if not UTF-8 encodable
    # Reject control characters (tabs, NULs, escape codes, ...):
    # the entry is plain printable text, so anything below U+0020
    # other than the newline line separators is a paste accident
    # that would corrupt the verbatim locks downstream.
    for char in entry:
        if ord(char) < 0x20 and char != "\n":
            raise ValueError(
                f"entry contains control character U+{ord(char):04X}"
            )
        if ord(char) == 0x7F:
            raise ValueError("entry contains DEL control character")
    # The formula is only reusable if every structural block is
    # present: both verbatim locks, the slot template, the proof
    # scenes and the pass/fail checklist. A missing marker means
    # a truncated paste, which must fail loudly here rather than
    # ship a formula that cannot hold the face.
    for marker in ("FACE", "STYLE/LIGHT", "TEMPLATE", "SCENES", "CHECK"):
        if marker not in entry:
            raise ValueError(f"entry is missing required block: {marker}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
