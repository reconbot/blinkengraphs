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
  "style": { "line-width": …, "fill-opacity": …, "glow": …, "corner-radius": …, "border-width": …, "font": …, "stroke": … },
  "dark":  { "color": { "loss": …, "section": …, "severity": …, "surface": … } },
  "light": { "color": { … } }
}
```

- `dark` and `light` each hold every color path of `blinkengraphs.tokens.json`, in its format. A Theme has one or both.
- A Theme set for an Appearance it lacks (by a setting from before 7.0.0, or a file edited by hand) draws its only one: a dark-only Theme stays dark under Light, a light-only one stays light under Dark.
- `surface.background` is the Panel's background; the Panel and the Strip take every surface color from the Theme. `surface.accent` fills the selected tab and range, with `surface.accent-text` on it.
- `id` is the file name without `.tokens.json`. A user's Theme whose `id` matches a shipped one is refused, not merged.
- A color or style path added to the spec later and missing from a Theme takes the blinkengraphs value.
- A setting naming a Theme that no longer ships (`miami`, `kanagawa`, `nord`, `catppuccin-frappe`, removed in 7.0.0) draws `blinkengraphs`.
- Thresholds are not themed; a Theme's other keys are ignored.
- `format` is 2. Format 1 is format 2 without `style` and `surface.accent`, which take the blinkengraphs values. A platform refuses a format it doesn't know.

### Style

`style` applies in both Appearances. Lengths are in points (pixels at 100% scale).

| Token | Range | Draws |
|---|---|---|
| `line-width` | 0.5–4 | Every graph line |
| `fill-opacity` | 0–1 | The area under a graph line, in the line's color; 0 for none |
| `glow` | 0–12 | Blur radius of a halo in the line's own color around each line and the Verdict dot; 0 for none |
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
| Tokyo Night | dark (Night), light (Tokyo Night Light) | Blue on navy, soft glow | [enkia](https://github.com/enkia/tokyo-night-vscode-theme); 3.1M installs |
| SynthWave '84 | dark | Neon pink and cyan, strong glow | [Robb Owen](https://github.com/robb0wen/synthwave-vscode); 2.6M installs |
| Gruvbox | dark, light | Warm, orange, square, heavy fill | [morhetz](https://github.com/morhetz/gruvbox); ~15.9k stars |
| Everforest | dark, light (medium) | Green, very round, thick soft lines | [sainnhe](https://github.com/sainnhe/everforest); 136k installs |
| Solarized | dark, light | Yellow, square, no fill | [Ethan Schoonover](https://ethanschoonover.com/solarized/); ~16.0k stars |
| Hacker | dark | Green phosphor on black, monospace, glow | blinkengraphs |
| Catppuccin Latte | light | Lilac grey, mauve, round | [Catppuccin palette](https://github.com/catppuccin/palette); 1.5M installs (all flavors) |
| Atom One Light | light | Off-white, blue lines, purple accent | [Atom one-light-syntax](https://github.com/atom/atom/tree/master/packages/one-light-syntax); 1.47M installs |

Three picks go beyond a published palette's named roles: Alucard has no card color, so its Panel background is its selection color; Tokyo Night's text-weak is `#787c99` from the VS Code theme's UI colors, since its comment color is under 3:1; Everforest Light's and Atom One Light's accents are their foreground slate and keyword purple, since their signature colors can't carry text at 4.5:1.
