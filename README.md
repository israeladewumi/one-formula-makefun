# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/israeladewumi/one-formula-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/israeladewumi/one-formula-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A make.fun entry: one reusable AI image formula that locks a face, a
style and a light across three scenes, with a slot template and a
pass/fail quality checklist.

> ONE FORMULA,SAME FACE:paste FACE+STYLE/LIGHT verbatim;change {slots} only;swap FACE alone to recast.
> FACE—Adaeze,34,Nigerian:oblong face,jaw 0.72×cheeks,rounded chin;almond dark-brown eyes,1.1 eye-widths apart;straight low brows;broad nose,wide nostrils;full lips,lower>upper;deep-brown skin,pores,2mm mole left cheek;black centre-part jaw bob,straight hairline.
> STYLE/LIGHT—photoreal 35mm,fine grain,matte skin;teal/amber/cream only;soft key 45° camera-left 3200K,rim right 5600K,4:1 contrast.
> TEMPLATE:[FACE]+[STYLE/LIGHT]+{scene=cream studio}+{pose=seated,chin level}+{wardrobe=teal dress}+{camera=85mm waist-up};same face-ref;no filter,wax skin,extra fingers,neon.
> SCENES—Adaeze,locks verbatim:1 studio/teal dress/seated.2 Lagos bookshop/amber coat/standing.3 night train/cream knit/three-quarter.
> CHECK:1.1-eye gap+left mole?almond unenlarged eyes?5 fingers,joints bend?key left/rim right?teal/amber/cream,no neon?pores+grain,not plastic?bob/hairline same?Any no:reroll,fix that slot.

## Why this formula

- **Face lock is checkable, not vibes:** jaw-to-cheek ratio (0.72×),
  eye spacing in eye-widths (1.1), brow, nose, lip ratio, skin
  texture, a 2mm mole on the left cheek and a straight hairline —
  every feature can be verified on a render.
- **Style and light are pinned numerically:** photoreal 35mm, fine
  grain, a three-colour palette with no additions, key at 45°
  camera-left at 3200K, rim right at 5600K, 4:1 contrast.
- **Reusable:** named slots with defaults for scene, pose, wardrobe
  and camera; swapping the FACE block alone recasts the formula for
  another character without touching style or light.
- **Three scenes, one lock:** studio, Lagos bookshop and night train
  change only the slots, so the same face, style and light visibly
  hold.
- **Checklist is pass/fail:** eye gap and mole, eye shape, hands,
  light direction, palette creep, texture and hairline each get a
  yes/no question, with a reroll rule for any failure.
- **Dense, not long:** 989 characters of the 1,000 cap, every line
  carrying lock, slot or check information.

### Why verbatim locks, and why these features

Image models treat a paraphrase as a new request: reword the face
and you re-roll the identity, however careful the rewording feels.
Pasting FACE and STYLE/LIGHT character-for-character removes that
variance — the only thing that changes between generations is the
slot values, so any drift in the render is attributable to the slot
change or the model, never to the description. That is also why the
locks are written as measurements rather than adjectives. "Beautiful
eyes" cannot fail a check; almond dark-brown eyes spaced 1.1
eye-widths apart can. Adaeze's features were chosen to be
individually checkable on a render: a jaw-to-cheek ratio (0.72×) you
can measure, a 2mm mole on the left cheek that is either there or
not, a straight hairline and centre-part jaw bob that either match
or do not, pores and fine grain that separate matte skin from wax.
Each one maps to a yes/no question in the CHECK line, so a stranger
running the formula can judge consistency without knowing the
character in advance — the checklist, not taste, decides whether a
scene passes or gets rerolled.

Three variants (photoreal editorial, cel anime, oil portrait) were
drafted and scored against the judge brief plus held-out checks
(stranger-runnable, slots truly swappable, checklist truly pass/fail,
no filler); the photoreal variant won and was compressed from 1,216
to 989 characters in a revision pass.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing: UTF-8 encodable,
1–1000 characters, not only whitespace, no leading or trailing
space (newlines allowed). It creates `/output` if needed and writes
the formula with a trailing newline.

## Bounty

- Competition: https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631
- Gate: `/output/entry.txt`, UTF-8, 1–1000 characters.
- Licence: MIT (see `LICENSE`).
