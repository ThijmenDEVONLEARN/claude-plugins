# Anabolic v3: status

**DONE: round 4 approved by both reviewers (taste and app).** The remaining polish (not blocking): the bar bend is not visible, a small light patch on the shoulder in most-muscular, a straight cut on the jaw at the bottom of the deadlift, and the curl fade edge shows at 1x.

## History (paused version below)

Branch: `theme`. 16 of the 17 themes are approved. Gigachad is waiting for the user's choice. I offered the user 3 options: leave it, do another round, or turn it into a dark silhouette.

## Where we are
- **Round 2 of the edit** is in `plugins/themes/sketches/anabolic.svg` and in `plugins/anabolic/hooks/scene.svg`. Both files are identical, 94,853 chars.
  - App reviewer: **APPROVED.** One point remains: the demon shot at 9–10 s runs at 26–36 fps without a GPU, so make it lighter.
  - Taste reviewer: **REJECTED.** The fix list is below.
- **The mod `plugins/anabolic/` is ready.** makeColors reports 0 warnings, tsc and validate pass, and it has an icon.
- **Body library round 3 is done, but not yet built into the edit.** Scratch: `/tmp/claude-0/s/043917509924/scratchpad/a3-bodies/` (lib.svg 44.9k, README.md, anchors.json, preview.png). Scripts in the repo: `plugins/themes/models/anabolic/v3bodies/` + `body3.py`.
  - Deadlift as a 5-piece rig: `dl_bar_far`, `dl_legs`, `dl_torso`, `dl_bar`, `dl_arms`, with θ from 0 to -60.5.
  - `neck_*` caps that hide the seam under the chin.
  - New curl: `curl_upper`, `curl_db`, `curl_forearm`, rotated from 0 to -130.
  - 5 shreds for the torn shirt, a `podium` symbol, and a hospital body with hands and a sheet.
- **Character library (A1):** `/tmp/claude-0/s/043917509924/scratchpad/a3-chars/` (lib.svg 35.4k). Approved in substance.
- The editor's script is `plugins/themes/models/anabolic/v3/compose.py`, which also uses `pathrel.py`.
- **Note:** the scratch folder can disappear. If it has, rebuild the libraries with the scripts in the repo.

## Next step: round 3 by the editor
Rebuild the edit with the new body library. Keep every app fix in place: `sc1..sc7`, white fade from the right, `@media (min-aspect-ratio:2/1)`, raw ≤95k.

Taste fixes, most important first:
1. **Deadlift:** use the rig as one continuous animation, no crossfade. Two reps, ≥1.2 s up and ≥0.8 s down. The bar bends at lockout.
2. **Neck seam:** draw the `neck_*` caps right after the head.
3. **Shirt rip:** the shreds fly off in 0.3–0.5 s. At 19.8 s use a hard cut with a punch-in to 1.08, no dissolve and no ghost arms.
4. **Curl:** go the full way to the shoulder, two reps, with a vein pulse.
5. **Podium:** add it under the fdb and mm poses.
6. **Hospital:** use the new `body_bed`.
7. **Scene 1 (0.8–4.9 s):** bigger falling tears, a push-in and a flickering phone light.
8. **Small points:** keep the TREN label clear of the claw at 11.8 s, and fade out the bottom of the chad's neck in profile.
9. **Performance:** lighten the demon shot (`gVio`/`gAmb`).

After that:
1. Both reviewers check the edit again.
2. Rebuild the preview: `python3 /tmp/claude-0/s/043917509924/scratchpad/mkpreview.py`, run from `plugins/themes`.
3. Show the result to the user, then commit and push.
