# anabolic

Gym-noir thema voor de Claude desktop app (en mobiel): bijna zwart, bloedrood en amber, ijsblauw als tweede kleur, een bewegende achtergrond en zacht ijzergeluid. Alleen donkere modus.

## Installeren

```
/plugin install anabolic --marketplace ThijmenDEVONLEARN/claude-plugins
```

## Bestanden

- `hooks/register.tsx`: zet het thema bij `session.start` (kleuren, backdrop, style, sound) en tekent de achtergrond via de `ui.render`-hook op `Backdrop`.
- `hooks/scene.svg`: de bewegende achtergrond. Wordt bij elke sessiestart ingelezen.
- `hooks/make-colors.js` en `.d.ts`: ongewijzigde kopie uit de plugin-authoring skill.

## Een nieuwe scène erin zetten

Kopieer de nieuwe SVG over `hooks/scene.svg`, verder niets:

```sh
cp plugins/themes/sketches/anabolic.svg plugins/anabolic/hooks/scene.svg
```

Start daarna een nieuwe sessie (of `/reload-plugins`). Houd je aan de regels in `plugins/themes/briefs/anabolic-edit-v3.md` sectie 5: hoogstens 100.000 tekens (streef naar onder 80.000), geen `<image>` of `<text>`. Los daarvan laat de desktop app een scène leeg als zijn herschreven versie (uitgeschreven tags en CSS) langer is dan 131.072 tekens; die grens van de engine haal je met de 100.000 van de brief normaal niet.

## Controleren

```sh
claude plugin validate plugins/anabolic
tsc -p plugins/anabolic   # types komen in .claude-plugin/types/ zodra de app de mod laadt
```
