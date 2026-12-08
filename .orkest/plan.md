# Orkest: thema's opnieuw en echt mooi

## Doel
Elk van de 17 desktop-app-thema's (16 schetsen + dexamphetamine) wordt een prachtige, bewegende "edit": een loop van 4-6 scènes (30-40 s) met camerabewegingen, zooms en overgangen, die er duidelijk uitziet als wat het thema is. Figuren/modellen worden in Blender (bpy 5.3, headless) gebouwd, gerenderd en naar gelaagde vector-SVG getraced.

## Taken
| id | titel | golf | status | bestanden |
|---|---|---|---|---|
| T0 | Blender→SVG-pipeline + proef (bodybuilder) | 1 | klaar | plugins/themes/tools/** |
| T1-T17 | Onderzoek + storyboard per thema (Opus) | 1 | klaar | plugins/themes/briefs/<naam>.md |
| B1-B17 | Bouw edit per thema met pipeline + brief | 2 | bezig | plugins/themes/sketches/<naam>.svg, plugins/themes/models/<naam>/** |
| R1-R17 | Review per thema (screenshots, lijkt het op het thema, limieten) | 3 | open | — |

## Beslissingen
- Gebruiker: Blender i.p.v. Higgsfield (geen credits).
- Gebruiker: scène-edit in loop. Geen flitsen > 3x/s: wissels via crossfade/zoom om de paar seconden.

## Openstaand
- Grootte: getracete figuren moeten samen binnen ~110k tekens per scène-SVG blijven.

## Stand bij pauze
- Golf 1: alle 17 briefs klaar (plugins/themes/briefs/).
- T0 (Blender-pijplijn) gestopt op verzoek van de gebruiker, halverwege: render.py + blhelp.py + examples staan er; trace.py, README en de bodybuilder-proef ontbreken nog. Blender-venv: /tmp/claude-0/s/043917509924/scratchpad/bl (verdwijnt met de container; opnieuw: pip install bpy potracer pillow numpy).
- Volgende: T0 afmaken, dan golf 2 (17 bouwers), golf 3 (reviews).
