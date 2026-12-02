# Tokens

Colors and thresholds in [W3C design-token](https://www.designtokens.org/) format.

| File | Holds |
|---|---|
| `blinkengraphs.tokens.json` | Every token. Its colors are the dark appearance |
| `blinkengraphs.light.tokens.json` | The light appearance: colors only, at the same paths |

The Appearance comes from the user's choice in Settings, `system`, `light` or `dark`, starting at `defaults.json` `appearance`. With `system` it follows the OS and changes when the OS does. A platform reads the base file, then, in the light Appearance, replaces each color whose path the light file has. A path the light file lacks keeps its base value. Thresholds have no light variant.

The light palette keeps each hue and darkens it to stay legible on a light card; severity, loss and Section colors must stay distinguishable from each other in both appearances.

## Themes

A Theme replaces the colors; the Appearance still picks light or dark within it. `defaults.json` `theme` is `blinkengraphs`, the two files above. Every other Theme is one file in `themes/`, in the format a user shares or downloads:

```json
{
  "$extensions": {
    "app.blinkengraphs.theme": {
      "format": 1, "id": "nord", "name": "Nord",
      "author": "Arctic Ice Studio", "source": "https://www.nordtheme.com/docs/colors-and-palettes", "license": "MIT"
    }
  },
  "dark":  { "color": { "loss": …, "section": …, "severity": …, "surface": … } },
  "light": { "color": { … } }
}
```

- `dark` and `light` each hold every color path of `blinkengraphs.tokens.json`, in its format. A Theme has one or both.
- With an Appearance the Theme lacks, it draws its only one: a dark-only Theme stays dark under Light.
- `surface.background` is the Panel's background; the Panel and the Strip take every surface color from the Theme.
- `id` is the file name without `.tokens.json`. A user's Theme whose `id` matches a shipped one is refused, not merged.
- A color path added to the spec later and missing from a Theme takes the blinkengraphs value for that Appearance.
- Thresholds are not themed; a Theme's other keys are ignored.
- `format` is 1. A platform refuses a format it doesn't know.

`spec_checks.py` holds every Theme here to the format and to [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum) text contrast: `surface.text` 4.5:1 on `surface.card` and `surface.background`, `surface.text-weak` 3:1 on `surface.card`. Graph colors aim for 3:1 on `surface.card` but aren't held to it: Nord and Solarized keep their published colors, and some fall short.

| Theme | Appearances | Source |
|---|---|---|
| Hacker | dark | blinkengraphs: neon green and blue on black |
| Miami | dark | blinkengraphs: neon pink, cyan and violet on night purple |
| Solarized | dark, light | [Ethan Schoonover](https://ethanschoonover.com/solarized/) |
| Kanagawa | dark | [kanagawa.nvim](https://github.com/rebelot/kanagawa.nvim) (wave) |
| Nord | dark | [Nord](https://www.nordtheme.com/docs/colors-and-palettes) |
| Everforest | dark | [Everforest](https://github.com/sainnhe/everforest) (dark, medium) |
| Catppuccin Frappé | dark | [Catppuccin palette](https://github.com/catppuccin/palette) |
