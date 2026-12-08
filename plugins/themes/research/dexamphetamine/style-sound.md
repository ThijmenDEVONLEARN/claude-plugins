# dexamphetamine / locked in: style + sound + glass

Paste into the `$.theme.set({ colors, backdrop: { scene, glass }, ...rest })` call. Colors are theme names only, so they follow the palette and both modes. Message boxes use solid surfaces, so text stays readable over the scene.

```ts
const glass: ThemeBackdropGlass = { blur: 28, tint: '#0b0d10', opacity: 0.72 } // veil: tunnel-vision dim; pick tint to match surface-0
const style: ThemeStyle = {
  Text: { fontFamily: ['sans'], fontSize: 15, lineHeight: 24, letterSpacing: 0.1 },
  Heading: { fontFamily: ['mono'], fontWeight: 'semibold', letterSpacing: 0.6, lineHeight: 28 },
  UserMessage: {
    color: 'text-primary', backgroundColor: 'surface-2', radius: 0,
    borderColor: 'border-accent', borderWidth: 1,
    shadow: { x: 0, y: 2, blur: 0, color: 'border-accent' },
    paddingX: 14, paddingY: 10, rotate: 0,
    fill: { gradient: { stops: ['surface-2', 'surface-1'] } },
  },
  AssistantMessage: {
    color: 'text-primary', backgroundColor: 'surface-1', radius: 2,
    borderColor: 'border', borderWidth: 1,
    shadow: { x: 0, y: 6, blur: 18, color: '#0008' },
    paddingX: 16, paddingY: 12, rotate: 0,
    fill: { vector: { viewBox: 32, slice: 8, color: 'border-accent', paths: [
      'M0 0H8V2H2V8H0Z', // top-left focus bracket, drawn inside the corner slice
    ] } },
  },
  ToolUse: { color: 'text-secondary', fontFamily: ['mono'], backgroundColor: 'surface-1', radius: 0, borderColor: 'border', borderWidth: 1, paddingX: 10, paddingY: 4 },
}
const sound: ThemeSound = {
  ambience: { reverb: 0.1, layers: [
    { wave: 'sine', notes: ['A1', 'E2'], drone: true, gain: 0.1, filter: { type: 'lowpass', hz: 360 }, tremolo: { hz: 0.12, depth: 0.15 } }, // focus hum
    { wave: 'brown', drone: true, gain: 0.04, filter: { type: 'lowpass', hz: 220 } },                                                      // room floor
    { wave: 'triangle', notes: ['E6'], scatter: 0.9, attack: 0.002, release: 0.03, gain: 0.035, pan: 0.2 },                                // quiet metronome tick (random, not exact)
  ] },
  cues: {
    send:  { layers: [{ wave: 'triangle', notes: ['A4'], release: 0.12, gain: 0.12 }] },
    tool:  { layers: [{ wave: 'triangle', notes: ['E6'], attack: 0.002, release: 0.03, gain: 0.05 }] },
    compact: { layers: [{ wave: 'sine', notes: ['E4', 'A3'], step: 0.12, release: 0.3, gain: 0.1 }] },
    done:  { layers: [{ wave: 'sine', notes: ['A4', 'E5'], step: 0.09, release: 0.5, gain: 0.14 }] },
    ask:   { layers: [{ wave: 'sine', notes: ['E5', 'E5'], step: 0.16, release: 0.15, gain: 0.12 }] },
    error: { layers: [{ wave: 'saw', notes: ['A2', 'Eb2'], step: 0.1, release: 0.25, gain: 0.08, filter: { type: 'lowpass', hz: 700 } }] },
    click: { layers: [{ wave: 'sine', notes: ['A4', 'C5', 'E5', 'A5'], release: 0.08, gain: 0.08 }] },
  },
}
// await $.theme.set({ colors: theme, backdrop: { scene: 'locked-in', glass }, style, sound })
// wrap in try/catch and retry without style/sound on older builds
```
