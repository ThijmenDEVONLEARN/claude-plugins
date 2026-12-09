# Anabolic edit v3: opdracht (prompt) voor de bouwer

## Doel
De beste edit tot nu toe: een korte, harde TikTok-achtige verhaal-edit als bewegende achtergrond van de Claude desktop app. Het verhaal gaat van huilende chud via test en tren naar een enorm gespierde chad, in de sfeer van de drie voorbeeldvideo's die de gebruiker stuurde.

## Wat de voorbeeldvideo's laten zien (de richting)
- Getekende wojak/meme-stijl, maar uitgewerkt als echte illustratie. Dikke zwarte inktlijnen en cel-shading in 2 tot 3 tonen (licht, schaduw, diepe schaduw). Donkere, filmische kleuren: nachtblauw in de kamer, koud wit in het ziekenhuis.
- Een duistere schaduwfiguur (demon met hoorns en lange klauwen) die uit het donker een gloeiend amberkleurig flesje aanreikt. De hand van de chud pakt het aan. Dit is het sterkste beeld uit video 1.
- De transformatie is een fade naar wit, gevolgd door een snelle push-in op een strak, kwaad gezicht. Daarna een overhead-shot van een absurd gespierd lichaam, met elke spier getekend.
- Edit-taal:
  - grote dikke caption-woorden ("ITS OVER" naar "ITS BEGUN")
  - korte zooms en push-ins, blur bij elke wissel, kleine camera-shake
  - chromatische rood/cyaan rand op tekst
  - het contrast tussen zielig voor en goddelijk na
- Het einde slaat om: het lichaam ligt op een ziekenhuis- of lijkbed en het beeld wordt donker.

## Verhaal (36 s loop, 7 scènes)
1. **0–5 s, Chud huilt.** Nachtelijke slaapkamer in blauwe tinten. Chud zit op de bedrand: dik rond gezicht, bril, stoppels, buik, zwart T-shirt. Zijn telefoonscherm verlicht zijn gezicht. Tranen lopen over zijn wangen, zijn mond trilt. Langzame push-in.
2. **5–8 s, de foto.** Close-up van het telefoonscherm. Daarop een foto van zijn vriendin met een andere man: twee silhouetten met de armen om elkaar, geen echte gezichten. Het scherm barst. Daarna een cut naar zijn huilende gezicht, met zijn bril scheef. Caption: ITS OVER.
3. **8–13 s, het aanbod.** Uit het donker kruipt de schaduwdemon met hoorns en klauwen. In zijn klauw liggen twee gloeiende flesjes, TEST en TREN, in amber en rood. Op het etiket staan alleen die woorden, geen dosering. De hand van de chud pakt ze aan, en het amber licht valt op zijn gezicht.
4. **13–16 s, transformatie.** Het beeld vervaagt naar wit, in een fade van minimaal 0,6 s en niet als flits. Dan volgt een snelle push-in op het nieuwe gezicht. Het vet is weg, de kaaklijn messcherp, de jukbeenderen hoog, de ogen ijsblauw en gloeiend. Hij is knap: als een gestileerde fitness-model-chad, niet de lelijke meme-chad. Caption: ITS BEGUN.
5. **16–24 s, het lichaam.** Hij staat in de gym of op het podium onder een harde spot.
   - Enorm gespierd: delts als kanonskogels, brede lats, traps tot aan de oren, een 8-pack, quads met sweep, en overal aders over armen, schouders en buik.
   - Hij draagt een strak T-shirt met de tekst TEST IS BEST, of een shirt dat scheurt.
   - Daarna poseert hij in de stijl van Johnny Skywalker: front double biceps en most muscular, met een overdreven fronsende flex-blik. Alleen de pose wordt overgenomen, niet het gezicht van een echte persoon.
   - Het licht schuift over de spieren en de aders lichten op.
6. **24–30 s, liften.** Korte harde shots: deadlift of bankdrukken met een gebogen stang en volle platen, en een curl in close-up met kloppende aders. De herhalingen duren elk minstens 1 s.
7. **30–36 s, ziekenhuis.** Hetzelfde enorme lichaam ligt van bovenaf gezien op een ziekenhuisbed: koud wit licht, infuus, een hartmonitor met een vertragende lijn en een laken. Het beeld vervaagt naar zwart en de loop begint opnieuw bij scène 1.

## Techniek: Blender of zelf tekenen
- **Gezichten en figuren:** met de hand getekend als vector-illustratie in de stijl van de video's, met dikke inkt, 2 tot 3 cel-schaduwtonen en highlight-lijnen. Een Blender-render die naar vector wordt omgezet maakt gezichten vlak en klonterig (zo kwam gigachad eruit), dus voor gezichten werkt tekenen beter.
- **Blender alleen voor het gespierde lichaam:** de bodybuilder-pose wordt in Blender gerenderd, met de hand in `models/anabolic/body.py` geposeerd naar front double biceps en most muscular. Die render dient als silhouet en spiermap. Daaroverheen worden in vector de inktlijnen, spierscheidingen en aders getekend. Zo kloppen de verhoudingen en blijft het toch getekend.
- **Hergebruik:** het chad-hoofd en het lichaam worden elk één keer getekend en met `<symbol>` en `<use>` in meerdere scènes gebruikt.
- **Tekst:** de captions (ITS OVER, ITS BEGUN, TEST IS BEST, TEST, TREN) worden letters getekend als paden, niet als `<text>`. Ze staan kort in beeld in de bovenste band en lopen niet door de tekstkolom of het berichtvak. Voor de edit-look krijgen ze een chromatische rood/cyaan rand.

## Harde regels (achtergrond in de app)
- Pure SVG met CSS-animatie, viewBox 1600x900 met slice. Hoogstens 100.000 tekens. Geen `<image>`.
- **Flits:** niets flitst of wisselt meer dan 3x per seconde. Witte fades duren minimaal 0,6 s. Camera-shake heeft kleine uitslagen en hoogstens 3 stappen per seconde.
- **Indeling:** de middelste tekstkolom en het berichtvak onderin blijven rustig. Figuren staan in het rechter- of linkerderde. Op telefoonformaat (`max-aspect-ratio:3/4`) blijft het onderwerp in beeld.
- **Rustbeeld:** zonder animatie toont de scène de chad in pose als af beeld.
- **Inhoud:** steroïden alleen als beeld, zonder dosering of instructies. Het ziekenhuis-einde blijft staan als tegenwicht.

## Kwaliteitslat
- Na elke ronde screenshots van elke scène op 1600x900 en 430x900, naast de stills van de voorbeeldvideo's gelegd (`research/anabolic-ref/`).
- De chud moet direct als chud lezen. De chad moet knap en enorm zijn: een fan zegt "die is gestoord gespierd".
- Minstens 3 verbeterrondes, waarna een strenge reviewer volgt.
