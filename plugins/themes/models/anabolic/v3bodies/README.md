# A2 bodies: chad symbol library (anabolic v3, round 3)

`lib.svg` holds one `<defs>`: a `<style>` with classes and CSS variables, then 20 `<symbol>`s. Copy the `<style>` along with
the symbols: every fill and stroke comes from a class. Total **45,013 chars**. All anchors (symbol units) are in
`anchors.json`; the table lists the ones that matter. Preview: `preview.png` (A1's chad_head_small placed by `head_box`).

Pipeline: `plugins/themes/models/anabolic/body3.py` (Blender metaball pose; deadlift and curl rendered as separate pieces)
→ `rend.py` (shade + label/depth pass) → `make.py` (tones, ink, veins, neck) → `extras.py` (shirt, strips, podium, rig
table, hands, sheet, bed, IV) → `lib.py` (lib.svg, anchors.json, preview).
Rebuild: `bash rr.sh dbl crab bed dlL dlT dlA dlB dlF curlU curlF curlD; $PY make.py; $PY lib.py`.

## Heads and the neck seam (all bare bodies)

Each bare body has `head_neck`, `neck_w` and **`head_box` = [x, y, width, height]**. Use it directly:
`<use href="#chad_head_small" x y width height>`. That scales the head so its neck (84 units at y=150) equals the body neck
width. The body's neck stub has no top edge any more: a flat flesh cap plus a light-flesh lens under where the head's
bottom band falls.

The hard rectangle under the chin is **the stroke of A1's head bottom band** (chad_head_base, first path, the 3.5 stroke runs
along y=220 and x=0/200 from y=202). To hide it, draw **`neck_fdb` / `neck_mm` / `neck_bed` right after the
head**. Each uses the same frame as its body (the same `<use>` x/y/width/height). The deadlift has no cover; see the rig section. It paints body flesh (`--sk1`) over y 203–222 of the head plus a short SCM run-out. This only blends if the
head's flesh (#efe6dc) is recoloured to the body's `--sk1`, as the scene already does. Cleaner fix on A1's side: leave the
bottom edge unstroked.

Head size: at neck width the head is about 1/5.5 of body height. The mass-monster neck is wide, and smaller heads reopen
the stub.

## Symbols

| id | viewBox | anchors / use | chars |
|---|---|---|---|
| body_fdb | 0 0 135.4 151.4 | neck_base 67.9,40.5 · shoulders 92.7,53.4 / 43,53.4 · waist 67.9,108.7 · fists 111.1,11 / 24.6,11 · head_box 30.1,-29.7,75.2,82.8 · bottom edge = knees | 6242 |
| body_fdb_shirt | same | `<use #body_fdb>` + matte tee. Sheen patches removed, only long pull folds, round neckline. Print path is `#shtx` (the strips use it). | 2614 |
| shirt_shreds | same frame as fdb | 5 long ragged strips `#shred0..4` that together cover the shirt, print clipped in. Each is a `<g>`: `<use href="#shredN">`. Fly vectors are in anchors.json `fly` (from = centroid, fly = dx,dy in units, spin = deg). shred0 up-right (65,-164), shred1 right (137,-10), shred2 down (24,98), shred3 left (-118,35), shred4 up-left (-103,-135). Swap body_fdb_shirt for body_fdb at the moment of the rip. | 4325 |
| podium | 0 0 240 70 | Block to hide the knee crop: width = 1.15 × body width, its front top edge (y=16) about 6 units above the body's bottom edge, drawn after the body. Colours `--pod --podtop --podhi`. | 204 |
| body_mm | 0 0 130.5 155.7 | neck_base 66.7,27.7 · shoulders 95.4,44.4 / 37.6,44.7 · fists 67,105.3 · waist 65.9,106.4 · head_box 23.9,-52.9,86.4,95.1 · bottom = knees (use podium) | 6464 |
| neck_fdb / neck_mm / neck_bed | frame of their body | seam cover, see above | ~200 each |
| dl_bar_far, dl_legs, dl_torso, dl_bar, dl_arms | 0 0 126.9 182 (all five) | Deadlift rig, 3/4 side view (60°), lockout pose. **hip 68,88.1 · ankle 69.7,169.9** · knee 64.7,129.8 · shoulder_mid 68,34.7 · bar_centre 54.9,97.9 · grips 72.4,99.4 / 39.6,96.5 · figure faces left · dl_torso head_box 44.7,-32.2,56.4,62.1 + **head_clip** (path, see rig). Draw with `overflow:visible` (pieces swing out of the box). | 935 / 1782 / 2992 / 1698 / 1911 |
| curl_upper | 0 0 57.6 120 | Chest, delt and upper arm, 3/4 front, cropped open at the right (no ink on the crop). **elbow_r 21.4,57.9** · shoulder_r 25.3,25.7 | 2944 |
| curl_db | same | dumbbell, bar_centre 22.3,96.8. Never rotated. | 636 |
| curl_forearm | same | forearm + fist with finger creases and thumb, hanging. grip 22.3,96.8 | 913 |
| body_bed | 0 0 222.5 263.4 | overhead. Sheet now drawn over the hips (no cut-out edge), open hands palm-down at the arm ends (wrists 72.3,151.1 / 190.6,151.1, grips 70.1,159.7 / 192.8,159.7) · elbow_r 80.7,119.4 · head_box 91.1,-2.6,80.2,88.3 (use chad_head_lying) | 6471 |
| bed, iv | same as body_bed | stack bed, body_bed, head, neck_bed, iv | 556 / 565 |
| monitor | 0 0 96 82 | screen x 9 y 8 w 66 h 50 | 412 |

Removed: neck_dl (round 4), body_deadlift, barbell_down, body_deadlift_up, barbell_up (replaced by the rig). The old 4-piece shirt_shreds is replaced (same id, new content and frame).

## Deadlift rig (one pose, no crossfade)

Layer order: `dl_bar_far`, `dl_legs`, `<g torso>` (`dl_torso` + head + `neck_dl`), `dl_bar`, `dl_arms`. With θ = torso angle
from 0 (lockout) to -60.5° (bottom, bar at the knees):

- legs: `rotate(-0.3·θ, ankle)`. Hips travel back and the shins lean forward.
- torso: `translate(Δhip) rotate(θ, hip)`, where Δhip is the hip moved by the legs rotation.
- arms, bar and bar_far: `translate(Δshoulder)` only. The arms stay vertical under the shoulders and the fists stay on the bar.
- head: counter-rotate `-0.7·θ` about `head_neck` inside the torso group, so the eyes stay forward.

| t | dl_legs | dl_torso | arms + bars | head |
|---|---|---|---|---|
| 0 (lockout) | rotate(0 69.7 169.9) | none | none | 0 |
| .25 | rotate(4.5 69.7 169.9) | translate(6.5 0.1) rotate(-15.1 68 88.1) | translate(-7.5 2) | 10.6 |
| .5 | rotate(9.1 …) | translate(12.9 0.8) rotate(-30.2 68 88.1) | translate(-14 8) | 21.2 |
| .75 | rotate(13.6 …) | translate(19.3 1.9) rotate(-45.4 68 88.1) | translate(-18.7 17.8) | 31.8 |
| 1 (bottom) | rotate(18.1 …) | translate(25.6 3.5) rotate(-60.5 68 88.1) | translate(-20.9 30.6) | 42.3 |

Neck and head (round 4, approach A: no separate neck piece). dl_torso has no flesh cap or lens any more. Its neck
stub stays a body form with ink sides, rising out of rounded trap slopes. Clip the head with **`dl_torso.head_clip`**
instead of the rectangle column. That path is in dl_torso units and goes inside the same rotating group as the head:
`<g transform="rotate(-0.7θ, head_neck)"><g clip-path=…head_clip><use #chad_head_small at head_box/></g></g>`.
The clip keeps the face and ears and only a V of neck between the head's own SCM lines (64,168)→(94,214) and
(136,168)→(106,214). Every clip edge therefore lies on one of the head's ink lines. The head's stroked bottom band
never shows, and the torso's neck and traps show beside the V at any θ.

Shorts: the torso keeps the shorts only where they lie on its own pelvis flesh, and dl_legs carries the part on the
thighs. At θ=-60.5 nothing black sticks out behind the hip.

Arms: dl_arms has its own shadow tone (`.sb.sa`, `--skarm`, default #a5704f) and a full 1.5 ink contour (`.ao`) over it,
so the forearms separate from the chest at lockout.

Interpolate θ linearly (all offsets follow from θ: `extras.dl_rig`). The `dl_rig` entry in anchors.json has the same
numbers.

## Curl

Order: `curl_upper`, `curl_db`, `curl_forearm`.

- Forearm: `rotate(a, 21.4 57.9)`. The working range is **0 → -130°**:
  - 0 = arm hanging (bottom of the curl)
  - about -105 = forearm level, dumbbell at the chest
  - -130 = full curl, dumbbell at the shoulder
- Dumbbell: translate it by `R(a)·(bar_centre − elbow) − (bar_centre − elbow)` so it stays level in the fist.
