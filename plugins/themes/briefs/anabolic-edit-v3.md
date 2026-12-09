# ANABOLIC v3: masterprompt voor de edit

Dit is de opdracht voor elke agent die aan de anabolic v3-edit werkt. Lees hem helemaal voordat je iets maakt.

## 1. Wat de gebruiker wil, in zijn eigen woorden samengevat
- "De beste edit van altijd." Het is een korte, harde, TikTok-achtige verhaal-edit die als bewegende achtergrond draait in de Claude desktop app.
- **Verhaal:**
  1. De chud huilt omdat hij een foto ziet van zijn vriendin met iemand anders.
  2. Hij neemt test en tren.
  3. Daarna is hij "focking dik gespierd", met overal aders, en poseert hij zoals Johnny Skywalker.
  4. Het vet in zijn gezicht is weg: strakke kaaklijn, blauwe ogen, knap.
  5. Hij draagt een T-shirt met "TEST IS BEST".
  6. Je ziet hem liften.
  7. Het eindigt in een ziekenhuisbed.
- **Referentiebeelden** (Read ze allemaal), in `/home/user/claude-plugins/plugins/themes/research/anabolic-ref/`:
  - `1.png`: boze wojak met bril.
  - `2.png`: de Chud: rond, bril, stoppels.
  - `3.png`: Yes-Chad, van opzij.
  - `sheet1.png`: stills uit voorbeeldvideo 1. Chud op de bedrand, een schaduwdemon met hoorns die een gloeiend flesje aanreikt, de hand die het pakt, een fade naar wit, een close-up van het nieuwe kwade gezicht, een overhead-shot van een absurd gespierd lichaam, en een lijkbed dat donker wordt.
  - `sheet2.png`: video 2. "ITS OVER" bij de chud, "ITS BEGUN" bij de chad, blur, rood/cyaan randen op dikke captions.
  - `sheet3.png`: video 3. Schreeuwende chud in rood, daarna een hemel met engelen.
- **Vorige versies, ter vergelijking** (niet verwijderen):
  - `sketches/anabolic-silhouet.svg`: Blender-silhouetten met rood randlicht. De gespierde lichamen waren daarin goed.
  - `sketches/anabolic.svg`: v2, platte meme-stijl. De gebruiker vond die niet knap en niet gespierd genoeg.

## 2. De look: "illustrated wojak noir"
- **Lijnen:** dikke zwarte inktlijnen (2,5 tot 4 px bij 1600 breed) met variërende lijndikte. Cel-shading in 3 tonen per materiaal: licht, schaduw en diepe schaduw. Dunne highlight-lijnen op spieren, bril en flesjes.
- **Palet per akte:**
  - Kamer: nachtblauw, `#0b1020` tot `#2a3a5c`, met wit-blauw telefoonlicht.
  - Demon: zwart-violet, met het flesje als enige warme bron (amber `#ffb347` en tren-rood `#d8342c`).
  - Chad: goud-amber randlicht en ijsblauwe ogen (`#7fd8ff`).
  - Gym: warm wolfraam met rood.
  - Ziekenhuis: koud wit-groen, met een groene ECG-lijn.
- **Chud:**
  - Dik rond gezicht met onderkin, dunne bril, stoppels als korte streepjes, dun haar, zwart T-shirt en buik.
  - Hij huilt met twee tranenstromen, een trillende mond en de bril scheef.
  - Hij moet direct als de chud-meme lezen.
- **Chad:**
  - Knap als een gestileerd fitness-model in wojak-inkt, niet lelijk-meme.
  - Strakke V-kaak met scherpe gonion, hoge jukbeenderen, een smalle neus, donker kort fade-haar of een strakke kuif, licht stoppelbaard.
  - IJsblauwe ogen met een kleine glans en een fronsende flex-blik.
- **Lichaam:**
  - Massa-monster: delts als kanonskogels, traps tot aan de oren, brede lats, een 8-pack, quads met sweep en scheidingen.
  - Aders op de onderarmen, biceps, delts en onderbuik, getekend als vertakte kronkellijnen met een lichte rand.
- **Shirt:** strak, met "TEST IS BEST" in dikke letters. De letters zijn paden, geen `<text>`. In de pose-scène scheurt het shirt bij de biceps of hij trekt het uit.
- **Pose "Johnny Skywalker":**
  - Front double biceps en most muscular, met de kin omlaag en een intense frons, opgezette borst en een overdreven flex.
  - Alleen de pose. Geen gelijkenis met de echte persoon.
- **Demon:** een schaduwwezen met gekromde hoorns, lange dunne klauwvingers en gloeiende spleetogen, half opgelost in de duisternis.

## 3. Storyboard: 36 s naadloze loop
| t (s) | Scène | Beeld | Camera / edit |
|---|---|---|---|
| 0–5 | 1 HUIL | Chud op de bedrand, 's nachts; het telefoonscherm verlicht zijn gezicht; tranen | trage push-in 1.0 → 1.06 |
| 5–8 | 2 FOTO | Close-up van de telefoon: een foto van een vrouw met een andere man, in silhouet, arm in arm, met een hartje-emoji; het scherm barst. Daarna een cut naar zijn gezicht in close-up, huilend. Caption ITS OVER (bovenin, kort) | punch-in, 2 px shake, blur bij de cut |
| 8–13 | 3 AANBOD | De demon kruipt uit het donker. In zijn klauw liggen 2 gloeiende flesjes, met als etiket alleen TEST en TREN. De hand van de chud pakt ze aan en het amber licht valt op zijn gezicht | trage dolly, flesjes "ademen" in gloed |
| 13–16 | 4 TRANSFORMATIE | Fade naar wit (≥0,6 s), dan een snelle push-in op het nieuwe chad-gezicht. De ogen gloeien ijsblauw op. Caption ITS BEGUN | rood/cyaan split 2 px, één keer |
| 16–24 | 5 POSE | Podium onder een harde spot, met TEST IS BEST op het shirt. Overgang van front double biceps naar most muscular. Een lichtveeg over de spieren en de aders die oplichten | trage orbit/zoom, stof in het licht |
| 24–30 | 6 LIFT | Deadlift met een gebogen stang en volle platen, en een curl in close-up waarin de aders kloppen. Elke herhaling duurt minstens 1,2 s | 2 harde cuts, korte blur |
| 30–36 | 7 ZIEKENHUIS | Overhead-shot van hetzelfde enorme lichaam op een ziekenhuisbed, met laken, infuus en een monitor waarop het ECG vertraagt. Daarna fade naar zwart, terug naar scène 1 | trage zoom-out, desaturatie |

## 4. Techniek
- **Gezichten, chud, demon, telefoon, flesjes:** met de hand getekend als SVG-vector, met inkt en cel-shading. Niet uit een render overtrekken: dat maakt gezichten vlak en klonterig.
- **Lichamen:**
  - Pose in Blender met `models/anabolic/body.py` (posebaar, met spiermassa op botten). Render front double biceps, most muscular, deadlift, curl en het overhead-shot op het bed.
  - Gebruik `tools/trace.py` voor 2 tot 3 schaduwtonen en het silhouet.
  - Teken daaroverheen met de hand de inktcontour, de spierscheidingen en de aders in vector. Het resultaat moet er getekend uitzien, niet als een render.
- **Hergebruik:**
  - Het chad-hoofd, het lichaam en de flesjes zijn elk één `<symbol>`, gebruikt met `<use>`.
  - Captions zijn paden uit één glyph-set, maak die eenmalig (A–Z) of alleen de nodige letters.

## 5. Regels voor de desktop app (verplicht)
- **Formaat:** pure SVG met CSS-animatie in een eigen `<style>`. viewBox 0 0 1600 900, `preserveAspectRatio="xMidYMid slice"`, geen width/height op de root. Geen `<image>`, geen `<text>`, alleen gewone commentaar, alle attributen gequote. Hoogstens 100.000 tekens, streef naar onder 80k.
- **Flits:** niets flitst of wisselt meer dan 3x per seconde. Witte overgangen zijn fades van minimaal 0,6 s. Shake heeft een uitslag van hoogstens 4 px en hoogstens 3 stappen per seconde.
- **Leesbaarheid:**
  - De chat ligt eroverheen. De middelste kolom (ongeveer x 480–1120) en de onderste 220 px (het berichtvak) blijven donker en rustig.
  - Figuren en flesjes staan in het rechter- of linkerderde.
  - Captions staan alleen in de bovenste band (y < 140), hoogstens 1,5 s in beeld, met een gedimde dekking van hoogstens 0,85.
- **Telefoon:** met `@media (max-aspect-ratio:3/4)` blijft het onderwerp in beeld (verschuiven of schalen). Controleer ook 1200x900 en 1300x900.
- **Rustbeeld:** met `*{animation:none!important}` toont de opmaak de chad in pose als af beeld. Alleen die scène staat op opacity 1. Voeg ook `@media (prefers-reduced-motion:reduce)` toe.
- **Prestaties:**
  - Beperk filters: geen grote blur-filters die animeren. Blur alleen op kleine groepen of als vaste laag.
  - Animeer alleen opacity en transform.
  - Meet in headless Chromium de fps per scène. Geen scène mag ver onder de zwaarste goedgekeurde scène van de andere thema's zakken: ongeveer 6 fps software-rendered bij 1600x900 is de ondergrens.
- **Inhoud:** steroïden alleen als beeld, zonder dosering, instructies of merknamen. Het ziekenhuis-einde blijft staan.

## 6. Mod-optimalisatie (thema in de app)
- Bouw `plugins/anabolic/` volgens de plugin-authoring docs in `/tmp/claude-0/bundled-skills/2.1.339/395d55cec802443313bef3fa512d0841/plugin-authoring/`:
  - lees `reference.md`, `look.md` en `examples/look.ts`
  - maak `.claude-plugin/plugin.json`
  - maak `hooks/hooks.json` met `{"modules":["./register.tsx"]}`
  - maak `hooks/register.tsx` met `$.theme.set` bij `session.start`: kleuren via `makeColors` (kopie van `make-colors.js`, ongewijzigd), backdrop scene + glass, style, sound, en de `ui.render`-hook op Backdrop met `<Svg source=… alt isInteractive/>` voor desktop en mobiel
  - kopieer `make-colors.js`
- **Kleuren:** donker, rood/amber accent, met goed contrast voor tekst (controleer de contrastwaarden die `makeColors` geeft).
- **Lettertype:** alleen generieke families. Kies bijvoorbeeld sans voor de UI en mono voor code.
- Volg de typecheck/validate-stappen uit de docs als die er zijn.

## 7. Kwaliteitslat en controle
- Na elke ronde maak je screenshots van elke scène op 1600x900, 430x900 en 1300x900, plus het rustbeeld. Leg ze naast de referentie-sheets.
- **Taalcheck, elke vraag hardop beantwoorden:**
  - Leest de chud direct als de chud?
  - Is de chad echt knap, met ijsblauwe ogen en een strakke kaak?
  - Is het lichaam gestoord gespierd met zichtbare aders?
  - Leest de pose als een Johnny Skywalker-flex?
  - Voelt het als die TikTok-edits: captions, punch-ins, de demon?
- **App-check:** leg een nep chat-overlay over de screenshots: een middelste kolom met tekstregels en een berichtvak onderin. Controleer dat alles leesbaar blijft.
- Er zijn minimaal 3 verbeterrondes. Daarna volgen twee strenge reviewers: één op smaak en look (vergelijkt met de referenties) en één op app en techniek (regels, prestaties, leesbaarheid).
