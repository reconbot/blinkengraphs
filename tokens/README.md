# Tokens

Colors and thresholds in [W3C design-token](https://www.designtokens.org/) format.

| File | Holds |
|---|---|
| `blinkengraphs.tokens.json` | Every token. Its colors are the dark appearance |
| `blinkengraphs.light.tokens.json` | The light appearance: colors only, at the same paths |

The Appearance comes from the user's choice in Settings, `system`, `light` or `dark`, starting at `defaults.json` `appearance`. With `system` it follows the OS and changes when the OS does. A platform reads the base file, then, in the light Appearance, replaces each color whose path the light file has. A path the light file lacks keeps its base value. Thresholds have no light variant.

The light palette keeps each hue and darkens it to stay legible on a light card; severity, loss and Section colors must stay distinguishable from each other in both appearances.

## Themes

A Theme sets the colors and how graphs are drawn. The user picks two: a Light Theme, drawn in the light Appearance, and a Dark Theme, drawn in the dark one, so `system` can switch Theme as the OS switches. Settings offers as Light Themes only those with a `light` appearance, and as Dark Themes those with a `dark` one. `defaults.json` `theme.light` and `theme.dark` are both `blinkengraphs`, the two files above. A setting from before 7.0.0 that names one Theme sets both. Every other Theme is one file in `themes/`, in the format a user shares or downloads:

```json
{
  "$extensions": {
    "app.blinkengraphs.theme": {
      "format": 2, "id": "gruvbox", "name": "Gruvbox",
      "author": "Pavel Pertsev", "source": "https://github.com/morhetz/gruvbox", "license": "MIT"
    }
  },
  "style": { "line-width": …, "fill-opacity": …, "glow": …, "text-glow": …, "crt": …, "corner-radius": …, "border-width": …, "font": …, "stroke": … },
  "dark":  { "color": { "loss": …, "section": …, "severity": …, "surface": … } },
  "light": { "color": { … } }
}
```

- `dark` and `light` each hold every color path of `blinkengraphs.tokens.json`, in its format. A Theme has one or both.
- A Theme set for an Appearance it lacks (by a setting from before 7.0.0, or a file edited by hand) draws its only one: a dark-only Theme stays dark under Light, a light-only one stays light under Dark.
- `surface.background` is the Panel's background; the Panel and the platform's Surfaces take every surface color from the Theme. `surface.accent` fills the selected tab and range, with `surface.accent-text` on it.
- `id` is the file name without `.tokens.json`. A user's Theme whose `id` matches a shipped one is refused, not merged.
- A color or style path added to the spec later and missing from a Theme takes the blinkengraphs value.
- A setting naming a Theme that no longer ships (`miami`, `kanagawa`, `nord`, `catppuccin-frappe`, removed in 7.0.0; `tokyo-night`, `atom-one-light`, removed in 8.0.0) draws `blinkengraphs`.
- Thresholds are not themed; a Theme's other keys are ignored.
- `format` is 2. Format 1 is format 2 without `style` and `surface.accent`, which take the blinkengraphs values. A platform refuses a format it doesn't know.

### Style

`style` applies in both Appearances. Lengths are in points (pixels at 100% scale).

| Token | Range | Draws |
|---|---|---|
| `line-width` | 0.5–4 | Every graph line |
| `fill-opacity` | 0–1 | The area under a graph line, in the line's color; 0 for none |
| `glow` | 0–12 | Blur radius of a halo in the line's own color around each graph line, the Verdict dot and the Path's stops; 0 for none |
| `text-glow` | 0–12 | Blur radius of a halo around the app's text, in the text's own color; 0 for none. Text on `surface.accent` may go without |
| `crt` | 0–1 | How strongly the app draws as a picture tube: a bowed picture with round corners and dimmer edges, slight color fringing and a wider glow. Scanlines are wide enough to see one by one, a bright line and a dark gap each; they show on the empty screen too, and bright marks burn toward white along them. Light fades as phosphor's does: a number that changes lingers under the new one for a moment, and a graph line dims toward its oldest end. A soft band of light rolls down the screen at random moments, unless the OS asks for reduced motion. 1 is the platform's full effect, 0 a flat screen. Where people touch or click the picture, it bows only as far as a tap still lands. Drawn on iPhone, iPad and Apple TV; an app without the effect draws a user's Theme flat, and doesn't offer a shipped one that has it |
| `corner-radius` | 0–16 | Cards, the Verdict line and the Panel |
| `border-width` | 0–3 | Card borders, in `surface.card-edge`; 0 for none |
| `font` | `system-ui`, `monospace` | The Panel's text |
| `stroke.<section>` | `solid`, `dashed`, `dotted` | That Section's graph line |

### The latency graph

It draws in `section.latency`, like every other Section. A lost probe is a tick in `loss` at the bottom of the graph, not a gap or a color change. The Verdict's severity shows as the latency card's left edge, in `severity.<level>`.

`spec_checks.py` holds every Theme here to the format, the style ranges, and [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum) text contrast: `surface.text` 4.5:1 on `surface.card` and `surface.background`, `surface.text-weak` 3:1 on `surface.card`, `surface.accent-text` 4.5:1 on `surface.accent`. Graph colors aim for 3:1 on `surface.card` but aren't held to it, since each Theme keeps its published palette.

Each Theme takes its colors from its published palette and gives its signature color to CPU and `surface.accent`. Popularity, read 2026-12-03, is from the VS Code Marketplace (installs) or GitHub (stars).

| Theme | Appearances | Look | Source |
|---|---|---|---|
| High contrast | dark, light | Black or white, 7:1 text, 2.5-point lines, square | [WCAG 2.2 enhanced contrast](https://www.w3.org/TR/WCAG22/#contrast-enhanced) |
| Color-blind safe | dark, light | Okabe-Ito hues; MEM dashed, HD dotted | [Okabe and Ito](https://jfly.uni-koeln.de/color/) |
| GitHub | dark, light | Near-black or white, GitHub blue, flat | [Primer primitives](https://github.com/primer/primitives) 11.10.0; 20.8M installs |
| Dracula | dark, light (Alucard) | Purple, round, no borders; Alucard framed in its selection lavender | [Dracula](https://github.com/dracula/dracula-theme); 11.2M installs |
| SynthWave '84 | dark | Neon pink and cyan, strong glow | [Robb Owen](https://github.com/robb0wen/synthwave-vscode); 2.6M installs |
| Gruvbox | dark, light | Warm, orange, square, heavy fill | [morhetz](https://github.com/morhetz/gruvbox); ~15.9k stars |
| Everforest | dark, light (medium) | Green, very round, thick soft lines | [sainnhe](https://github.com/sainnhe/everforest); 136k installs |
| Solarized | dark, light | Yellow, square, no fill | [Ethan Schoonover](https://ethanschoonover.com/solarized/); ~16.0k stars |
| Hacker | dark | Green on black, monospace, flat | blinkengraphs |
| CRT | dark | Hacker's green on a picture tube, text and lines glow | blinkengraphs |
| Catppuccin Latte | light | Lilac grey, mauve, round | [Catppuccin palette](https://github.com/catppuccin/palette); 1.5M installs (all flavors) |
| Windows 95 | light | Button-face grey, navy selection, square, 2-point borders, VGA hues | Windows 95 system colours, as Wine's `DefSysColors95` table records them ([Wine `syscolor.c`](https://goma.googlesource.com/wine/+/refs/tags/wine-20010510/windows/syscolor.c)) |

Three picks go beyond a published palette's named roles: Alucard has no card color, so its Panel background is its selection color; Everforest Light's accent is its foreground slate, since its signature green can't carry text at 4.5:1; Windows 95's text-weak is `#404040`, since its GrayText `#808080` is 2:1 on button face. Windows 95's teal desktop is its network color, not the Panel background: black text on it is under 4.5:1.

A Theme ships only if it looks unlike the others at a glance, on the apps that offer it. Where two look alike, the more popular stays: GitHub over Tokyo Night (dark navy and blue) and over Atom One Light (white cards).
