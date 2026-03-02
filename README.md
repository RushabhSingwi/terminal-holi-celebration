# 🎨 Holi Matrix

**Festival of colors in your terminal.** Like `cmatrix`, but with gulal!

Vibrant color splashes explode across your screen — one at a time, like someone throwing Holi colors at your terminal.

![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey)

## Demo

Solid colored splats expand outward, hold briefly, then fade away — while new colors keep landing on top. 🎨

## Install

### pip (recommended)

```bash
pip install holi-matrix
```

### Homebrew (macOS)

```bash
brew install AnairaAI/tap/holi-matrix
```

### Manual

```bash
curl -sS https://raw.githubusercontent.com/AnairaAI/holi-matrix/main/src/holi_matrix/main.py -o /usr/local/bin/holi-matrix
chmod +x /usr/local/bin/holi-matrix
```

## Usage

```bash
holi-matrix
```

Press **`q`** or **`ESC`** to quit.

## How It Works

- Each "throw" creates an **irregularly shaped splat** that expands fast from a random impact point
- The splat **fills solidly** — no holes inside
- After holding briefly, it **fades gradually** through dimmer shades
- New colors land **while old ones are still fading** — creating overlapping layers
- 12 Holi-inspired colors: gulal red, pink, magenta, dark green, forest green, turmeric yellow, saffron orange, purple, lavender, teal, coral

## Colors

| Color | Inspiration |
|-------|-------------|
| 🔴 Red | Gulal powder |
| 🩷 Pink | Rose gulal |
| 🟣 Magenta | Kesudo flowers |
| 💜 Deep Magenta | Beetroot dye |
| 🟢 Dark Green | Mehendi |
| 🌲 Forest Green | Neem leaves |
| 🟡 Turmeric | Haldi |
| 🟠 Saffron | Kesar |
| 💙 Purple | Jacaranda |
| 🪻 Lavender | Lavender fields |
| 🩵 Teal | Indigo dye |
| 🪸 Coral | Palash flowers |

## Requirements

- Python 3.8+
- A terminal with color support (256+ colors recommended)
- macOS or Linux (curses-based)

## License

MIT — go throw colors at everyone's terminal! 🌈
