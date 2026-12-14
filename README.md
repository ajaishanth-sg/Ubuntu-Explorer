# Ubuntu-Explorer

A Nautilus (GNOME Files) extension that reimagines the file manager experience —
what GNOME Files should have always been. This repo (`Ubuntu-Explorer`) is a fork
hosting the WindowStyle extension.

## About

WindowStyle adds a redesigned file view, column view, bookmarks, preferred folders,
location filter, "My Computer" view, native selection handling, and more to
Nautilus on Linux desktops.

- **Version:** 0.13.4
- **Python:** >= 3.12
- **Dependencies:** PyGObject
- **License:** MIT

## Install

### Quick install (recommended)

```sh
curl -fsSL https://raw.githubusercontent.com/ajaishanth-sg/Ubuntu-Explorer/main/install.sh | sh
```

### From source

```sh
git clone https://github.com/ajaishanth-sg/Ubuntu-Explorer.git
cd Ubuntu-Explorer
make build
sudo make install
```

### Local dev install

See the `CLAUDE.md` / Makefile notes for installing into `~/.local` for
iteration.

## Uninstall

```sh
curl -fsSL https://raw.githubusercontent.com/ajaishanth-sg/Ubuntu-Explorer/main/install.sh | sh -s -- --uninstall
# or, from source:
sudo make uninstall
```

## Development

```sh
# Syntax check
make check

# Build locale .mo files
make build

# Regenerate translation template
make pot
```

## Project layout

- `window-style.py` — Nautilus entry point (re-exports `WindowStyleExtension`)
- `windowstyle/` — main package (views, widgets, components, preferences)
- `packaging/` — AUR, COPR, Nix, OBS, PPA packaging definitions
- `po/` — translations
- `install.sh` — installer script

## License

MIT
" filePath="/home/cubeaisolutions/Pictures/Ajai/Window style view/README.md