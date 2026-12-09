import type { Register, ThemeMessageRule, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'

// Iron and blood: a dark-only look over a dark scene, icy blue as the second color.
const { theme, problems } = makeColors({
  label: 'Anabolic',
  only: 'dark',
  codeTheme: { dark: 'monokai' },
  // fillShade 500 and surface-1 #151112 clear every makeColors contrast line.
  roles: { accent: '#c8161f', danger: { seed: '#ff3b30', fillShade: 500 }, success: '#5d9c4a', warning: '#e0a020', pro: { seed: '#7fd8ff', fillShade: 500 } },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0a0808',
        'surface-1': '#151112',
        'surface-2': '#1c1617',
        'surface-3': '#231c1d',
        'text-primary': '#f5f1ef',
        'text-secondary': '#d0c7c5',
        'text-muted': '#a29897',
      },
    },
  },
})

// The scene is read from hooks/scene.svg at start, so a new scene is a one-file copy.
const SCENE_FILE = 'hooks/scene.svg'
let SCENE = ''

const BASE: ThemeSetArgs = {
  colors: theme,
  overrideColorScheme: 'dark',
  backdrop: { scene: 'anabolic', glass: { blur: 18, tint: '#0a0808', opacity: 0.72 } },
}

const userRule: ThemeMessageRule = {
  fontFamily: ['sans'],
  fontWeight: 'semibold',
  letterSpacing: 0.4,
  fontSize: 16,
  lineHeight: 25,
  color: '#fff4f2',
  backgroundColor: '#9e1018',
  radius: 2,
  shadow: { y: 4, blur: 12, color: '#000000' },
  paddingX: 18,
  paddingY: 12,
}

const LOOK: ThemeSetArgs = {
  ...BASE,
  style: {
    Text: { fontFamily: ['sans'], fontWeight: 'medium', letterSpacing: 0.2, fontSize: 16, lineHeight: 25 },
    Heading: { fontFamily: ['sans'], fontWeight: 'bold', letterSpacing: 2.5, fontSize: 22, lineHeight: 28 },
    // Two slight tilts, like captions in an edit.
    UserMessage: [
      { ...userRule, rotate: -0.6 },
      { ...userRule, rotate: 0.4 },
    ],
    AssistantMessage: {
      fontFamily: ['sans'],
      fontWeight: 'regular',
      fontSize: 16,
      lineHeight: 25,
      backgroundColor: 'surface-1',
      borderColor: '#5b6068',
      borderWidth: 1,
      radius: 2,
      paddingX: 16,
      paddingY: 12,
      paddingTop: 14,
    },
    ToolUse: {
      fontFamily: ['mono'],
      color: '#7fd8ff',
      backgroundColor: '#140c0d',
      borderColor: '#3a1416',
      borderWidth: 1,
      radius: 0,
      paddingX: 8,
    },
  },
  sound: {
    ambience: {
      reverb: 0.25,
      layers: [
        // Low hum of the gym's lights and a filtered ventilation hiss.
        { wave: 'sine', notes: [49], drone: true, gain: 0.12 },
        { wave: 'brown', drone: true, gain: 0.08, filter: { type: 'lowpass', hz: 420, to: 260 } },
        // A plate settling on a rack now and then, about every 7 s.
        { wave: 'bell', notes: [1180, 1240, 2900], scatter: 0.14, gain: 0.05, release: 0.6, filter: { type: 'lowpass', hz: 3200 } },
      ],
    },
    cues: {
      send: { layers: [{ wave: 'white', gain: 0.18, attack: 0.002, release: 0.08, filter: { type: 'bandpass', hz: 1800 } }] },
      tool: { layers: [{ wave: 'bell', notes: [1200, 2900], gain: 0.07, release: 0.18 }] },
      done: { layers: [{ wave: 'sine', notes: [70], glide: -5, gain: 0.35, attack: 0.004, release: 0.5 }] },
      ask: { layers: [{ wave: 'triangle', notes: ['E5', 'A5'], step: 0.09, gain: 0.08, release: 0.15 }] },
      error: { layers: [{ wave: 'saw', notes: [110], glide: -7, gain: 0.08, release: 0.22, filter: { type: 'lowpass', hz: 900 } }] },
      compact: { layers: [{ wave: 'brown', gain: 0.18, attack: 0.15, release: 1.2, filter: { type: 'lowpass', hz: 600, to: 200 } }] },
      click: { layers: [{ wave: 'crackle', gain: 0.1, release: 0.05, filter: { type: 'highpass', hz: 2500 } }] },
    },
  },
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }

    try {
      SCENE = await $.fs.read(`${$.plugin.root}/${SCENE_FILE}`)
    } catch (error) {
      $.ui.log(`anabolic: no scene, ${String(error)}`)
    }
    const withScene = (look: ThemeSetArgs): ThemeSetArgs => (SCENE === '' ? { ...look, backdrop: { color: '#0a0808' } } : look)

    let set
    try {
      set = await $.theme.set(withScene(LOOK))
    } catch (error) {
      // An older build refuses style or sound: set the look without them.
      $.ui.log(String(error))
      set = await $.theme.set(withScene(BASE))
    }

    if (!set.isDrawn) {
      $.ui.status(set.reason)
    }

    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if ((e.surface !== 'desktop' && e.surface !== 'mobile') || SCENE === '') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={SCENE} alt="Gym noir: een chud wordt chad, traint, en belandt in het ziekenhuis" isInteractive />
  })
}
