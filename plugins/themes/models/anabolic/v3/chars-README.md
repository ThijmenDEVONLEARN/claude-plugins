# a3-chars: anabolic v3 character library (A1)

`lib.svg` = one `<svg>` whose `<defs>` hold all symbols. Copy the `<symbol>` you need (plus any symbol it `<use>`s: chud_cry/chud_closeup need `chud_face`; vials need `glyph_test`/`glyph_tren`; chad_face_glow needs `chad_face`; chad_head_small/lying need `chad_head_base`). Gradients are defined inside the symbols (ids: chudPhoneLight, photoSky, vial_testG, vial_trenG, demonFade, demonEye, demonAmber, chadFade, iceGlow) - keep ids unique when composing.

Total size: 35065 chars. Pure vector: no `<image>`, no `<text>`, no filters. Every viewBox starts at 0 0, so anchor (ax,ay) in a symbol placed with `<use x y width height>` lands at `x + ax*width/vbW, y + ay*height/vbH`.

Ink `#0a0c14`, ink 4-4.5 on contours, 2-3.5 on features, 1.2-2 on detail; 3 tones per material (light/shadow/deep) + highlight lines.

| id | viewBox | chars | anchors / notes |
|---|---|---|---|
| `glyph_its_over` | `0 0 374 100` | 490 | cap height 100, baseline y=100. No fill inside: set fill (and stroke) on the <use>. Letters I T S O V E R B G U N only. |
| `glyph_its_begun` | `0 0 428 100` | 592 | as above |
| `glyph_test_is_best` | `0 0 552 100` | 783 | as above; for the shirt (use as one block) |
| `glyph_test` | `0 0 208 100` | 264 | as above (also used on vial_test label) |
| `glyph_tren` | `0 0 210 100` | 232 | as above (also used on vial_tren label) |
| `chud_face` | `0 0 300 320` | 7718 | base crying face. eyes (110,126) (190,126); glasses rotated -7deg around (150,122); nose tip (151,186); mouth centre (152,232); tear starts (104,137) (196,137), tear ends (92,277) (208,277); chin bottom (150,306). Palette: phone-lit night blue. |
| `chud_cry` | `0 0 420 460` | 2842 | half body seated, cut at y=460 (put bed edge/legs below). Face = chud_face at +60,0. eyes (170,126) (250,126); phone centre (210,374) rotated -6deg; phone top edge (light source) ~(210,316); shoulders x 8..412. Contains its own soft phone-light gradient (id chudPhoneLight). |
| `chud_closeup` | `0 0 400 400` | 459 | chud_face at scale 1.2 offset (20,-6): eyes (152,145) (248,145); mouth (202,272); shoulders at bottom. |
| `phone_photo` | `0 0 200 360` | 1504 | screen rect x14 y16 w172 h328 (rx16); heart (100,98); couple centre (100,250). Silhouettes only, no faces. |
| `phone_crack` | `0 0 200 360` | 740 | same viewBox as phone_photo: place with identical x/y/width/height. Impact point (132,120). |
| `vial_test` | `0 0 80 120` | 992 | bottle x26..54, y12..108 (centre (40,60), bottom (40,108)); first child = soft glow ellipse (gradient vial_testG) - drop that element if the editor makes its own glow. |
| `vial_tren` | `0 0 80 120` | 992 | same geometry as vial_test (glow gradient vial_trenG). |
| `demon` | `0 0 600 570` | 4588 | eyes (180,281) (232,281) (glow ellipses in symbol); horn tips (141,32) (271,32); palm seat (top of palm) ~(468,400); amber light centre (490,390). Tested seat: <use vial_test x=446 y=346 w=40 h=60> + <use vial_tren x=470 y=344 w=40 h=60> stand on the palm. Body fades to transparent at x<150 (dissolves into darkness). |
| `chud_hand` | `0 0 300 200` | 1814 | arm enters from right edge (x=300, y 18..94); fingertips (grip point) ~(58,124) (60,156) (72,182) (100,196); centre of reach (90,150). Fingertips carry amber rim (vial light from the left). Tested: x=470 y=250 w=150 h=100 in demon coords reaches the vials. |
| `chad_face` | `0 0 400 440` | 7131 | 3/4 view facing left. near eye (224,214), far eye (149,213); nose tip (114,262); mouth (178,300); chin (180,360); gonion (300,302); ear (314,232); neck base y=440 x 236..400. Amber rim on back of head, ear and neck. |
| `chad_face_glow` | `0 0 400 440` | 455 | chad_face + ice-blue glow on both eyes (gradient iceGlow) and a horizontal glint line. Crossfade over chad_face. |
| `chad_head_base` | `0 0 120 140` | 1470 | shared front head (no eyes/brows); not for direct use. |
| `chad_head_small` | `0 0 120 140` | 587 | front, frowning, chin down. eyes (43,64) (77,64); chin (60,128); head width 72 (x24..96); neck at y=104 x36..84 (48 wide); neck base y=140 x18..102. Scale so the 48-unit neck = A2 body neck width; align neck base with body neck base. |
| `chad_head_lying` | `0 0 120 140` | 226 | same head, eyes closed, relaxed brows, for the overhead hospital shot (seen from above = front view). Same anchors as chad_head_small. |

Rebuild: `python3 build.py` (writes lib.svg + preview.html), `node shot.js preview.png` renders the sheet.
