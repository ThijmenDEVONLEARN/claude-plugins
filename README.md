# Claude plugins

Mijn eigen marketplace met Claude Code-plugins en skills.

| Plugin | Wat het doet |
|---|---|
| **orkest** | Breekt een plan af in taken en laat een team van agents het uitvoeren, zoveel mogelijk tegelijk. |
| **agent-map** | Live kaart van alle agents in de sessie ([claude-agent-map](https://github.com/ThijmenDEVONLEARN/claude-agent-map)). |

## Installeren

In een terminalsessie:

```
/plugin marketplace add ThijmenDEVONLEARN/claude-plugins
/plugin install orkest@thijmen-plugins
/plugin install agent-map@thijmen-plugins
```

In de desktop-app: + naast het invoerveld, Plugins, Add marketplace met `ThijmenDEVONLEARN/claude-plugins`, dan Add plugin.

## Orkest

Start met `/orkest:orkest <plan>` of `/orkest:orkest pad/naar/plan.md`, of zeg "zet agents op dit plan".

### Het team

```
                    jij
                     │  alleen belangrijke vragen
            ┌────────┴────────┐
            │  OPDRACHTGEVER  │  Opus 5.5 (de hoofdsessie)
            └────────┬────────┘
   ┌─────────┬───────┼──────────┬───────────┐
coördinator  uitvoerders   fixer      reviewer    beslisser
 Opus 5.5    Sonnet 5.5   Opus 5.5    Opus 5.5    Sonnet 5.5
 plan op-    één taak     neemt mis-  keurt elke  kleine vragen
 delen in    elk, zoveel  lukte of    taak goed   zelf, grote
 golven      mogelijk     afgekeurde  of af       naar jou
             tegelijk     taak over
```

### Zo loopt het

1. **Vragen.** De opdrachtgever leest het plan en vraagt jou eerst wat onduidelijk is.
2. **Opdelen.** De coördinator maakt taken met eigen bestanden en zet ze in golven. Taken in één golf delen nooit een bestand. Je ziet het overzicht en zegt "start".
3. **Uitvoeren.** Per golf starten alle uitvoerders tegelijk.
   - Klaar → reviewer. Afgekeurd → fixer (Opus) → opnieuw review.
   - Mislukt → fixer (Opus).
   - Vraag → beslisser. Klein: hij beslist. Groot (geld, data weg, publiceren, beveiliging, scope, smaak): naar jou.
   - Lukt het de fixer ook niet, of twee keer afgekeurd: dan vraagt de opdrachtgever jou wat te doen. De rest loopt door.
4. **Afronden.** Eindreview van het geheel en een kort verslag, met alle keuzes die de beslisser maakte.

De voortgang staat in `.orkest/plan.md` in je project: taken, status en beslissingen.

### Samen met Agent Map

Installeer beide. Elke agent krijgt een naam als `uitvoerder T3: loginformulier`, zodat je op de kaart ziet welke rol aan welke taak werkt en welke tools hij gebruikt.

### Goed om te weten

- Draai de sessie op Opus 5.5; de skill vraagt daar zelf om (`model: claude-opus-5-5`).
- Subagents kunnen in Claude Code zelf geen agents starten. Daarom start de opdrachtgever (de hoofdsessie) alle agents, ook de fixer en de reviewer.
- Veel agents tegelijk kost veel tokens. De opdrachtgever vraagt daarom één keer toestemming voor hij begint.
- Agents in dezelfde golf werken in dezelfde map. Dat gaat goed zolang taken hun eigen bestanden houden; de coördinator zorgt daarvoor.

## Ontwikkelen

```
claude --plugin-dir plugins/orkest   # proberen zonder installeren
claude plugin validate .             # marketplace controleren
claude plugin validate plugins/orkest
```

Een nieuwe plugin: map onder `plugins/`, en een regel in `.claude-plugin/marketplace.json`.

## Licentie

MIT
