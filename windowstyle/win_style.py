"""Windows 11 style icon set for the Computer panel and sidebar.

The icons are embedded as SVG bytes and exposed as :class:`Gio.BytesIcon`
objects, so the extension renders them identically no matter where it is
installed (no external asset path to resolve, no theme dependency).  GIO
renders ``Gio.BytesIcon`` through gdk-pixbuf, which loads SVG via librsvg on
every GNOME desktop, and scales cleanly to any pixel size GTK asks for.

Only icon lookups live here -- no widget or app state -- so any module can
import this without creating import cycles.
"""

from __future__ import annotations

import gi

gi.require_version("Gio", "2.0")
from gi.repository import Gio, GLib

_FOLDER = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<defs>
<linearGradient id="back" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#4da3ff"/><stop offset="1" stop-color="#2673d6"/>
</linearGradient>
<linearGradient id="front" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#6cb8ff"/><stop offset="1" stop-color="#3384e3"/>
</linearGradient>
</defs>
<path d="M8 21c0-3.3 2.7-6 6-6h20l7 8h41c3.3 0 6 2.7 6 6v42c0 3.3-2.7 6-6 6H14c-3.3 0-6-2.7-6-6z" fill="url(#back)"/>
<path d="M8 31c0-3.3 2.7-6 6-6h68c3.3 0 6 2.7 6 6v40c0 3.3-2.7 6-6 6H14c-3.3 0-6-2.7-6-6z" fill="url(#front)"/>
<path d="M8 31c0-3.3 2.7-6 6-6h68c3.3 0 6 2.7 6 6v5H8z" fill="#a6d4ff" opacity="0.6"/>
</svg>"""

_DRIVE = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<defs>
<linearGradient id="top" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#f4f7fa"/><stop offset="1" stop-color="#c9d1da"/>
</linearGradient>
<linearGradient id="bot" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#aeb9c5"/><stop offset="1" stop-color="#8e9baa"/>
</linearGradient>
</defs>
<rect x="10" y="16" width="76" height="64" rx="10" fill="url(#top)" stroke="#a3aeb9" stroke-width="1.6"/>
<rect x="10" y="46" width="76" height="34" rx="10" fill="url(#bot)"/>
<rect x="10" y="46" width="76" height="10" fill="#b7c2cd" opacity="0.85"/>
<rect x="22" y="55" width="34" height="5" rx="2.5" fill="#5b6a79"/>
<circle cx="73" cy="58" r="3.6" fill="#35a7ff"/>
</svg>"""

_DRIVE_NETWORK = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<defs>
<linearGradient id="top" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#f4f7fa"/><stop offset="1" stop-color="#c9d1da"/>
</linearGradient>
<linearGradient id="bot" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#aeb9c5"/><stop offset="1" stop-color="#8e9baa"/>
</linearGradient>
</defs>
<rect x="10" y="16" width="76" height="64" rx="10" fill="url(#top)" stroke="#a3aeb9" stroke-width="1.6"/>
<rect x="10" y="46" width="76" height="34" rx="10" fill="url(#bot)"/>
<rect x="10" y="46" width="76" height="10" fill="#b7c2cd" opacity="0.85"/>
<rect x="22" y="55" width="28" height="5" rx="2.5" fill="#5b6a79"/>
<circle cx="73" cy="58" r="3.6" fill="#35a7ff"/>
<g transform="translate(58 2)">
<circle cx="16" cy="16" r="16" fill="#2f8fff" stroke="#ffffff" stroke-width="2.6"/>
<g fill="none" stroke="#ffffff" stroke-width="2">
<circle cx="16" cy="16" r="8.5"/>
<path d="M7.5 16h17M16 7.5c4 4.8 4 12.2 0 17M16 7.5c-4 4.8-4 12.2 0 17"/>
</g>
</g>
</svg>"""

_THIS_PC = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<rect x="6" y="10" width="84" height="58" rx="8" fill="#d7e9fc" stroke="#2f7fe0" stroke-width="4"/>
<rect x="14" y="18" width="68" height="42" rx="4" fill="#2f7fe0"/>
<rect x="38" y="68" width="20" height="10" fill="#7f93a6"/>
<rect x="22" y="78" width="52" height="7" rx="3.5" fill="#9fb0c0"/>
</svg>"""

_NETWORK = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="34" fill="#2f8fff"/>
<g fill="none" stroke="#ffffff" stroke-width="3">
<circle cx="48" cy="48" r="19"/>
<path d="M29 48h38M48 29c9 10.7 9 27.3 0 38M48 29c-9 10.7-9 27.3 0 38"/>
</g>
</svg>"""

_TRASH = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<path d="M24 28h48l-4 52c-.3 3.7-3.4 6.6-7.1 6.6H35.1c-3.7 0-6.8-2.9-7.1-6.6z" fill="#d9e4ef" stroke="#8fa2b5" stroke-width="2.5"/>
<rect x="18" y="20" width="60" height="9" rx="4.5" fill="#9fb2c4"/>
<rect x="38" y="10" width="20" height="8" rx="3" fill="#9fb2c4"/>
<g stroke="#8fa2b5" stroke-width="3" stroke-linecap="round">
<path d="M40 42v30M54 42v30"/>
</g>
</svg>"""

_RECENT = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="33" fill="#4da3ff"/>
<circle cx="48" cy="48" r="24" fill="#ffffff" opacity="0.92"/>
<g stroke="#2f7fe0" stroke-width="4" stroke-linecap="round">
<path d="M48 34v15l11 7"/>
</g>
</svg>"""

_STARRED = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
<path d="M48 12l10.9 22.1 24.4 3.6-17.6 17.2 4.1 24.3L48 68.7 26.2 79.2l4.1-24.3L12.7 37.7l24.4-3.6z" fill="#ffc83d" stroke="#e0a800" stroke-width="2.5" stroke-linejoin="round"/>
</svg>"""


# Token key (preferred-folder token, or a group key) -> SVG source.
_ICONS: dict[str, str] = {
    "desktop": _FOLDER,
    "documents": _FOLDER,
    "downloads": _FOLDER,
    "music": _FOLDER,
    "pictures": _FOLDER,
    "videos": _FOLDER,
    "home": _FOLDER,
    "folder": _FOLDER,
    "recent": _RECENT,
    "starred": _STARRED,
    "network": _NETWORK,
    "trash": _TRASH,
    "system": _DRIVE,
    "local": _DRIVE,
    "removable": _DRIVE,
    "disc": _DRIVE,
    "computer": _THIS_PC,
    "this-pc": _THIS_PC,
    "drive": _DRIVE,
    "drive-network": _DRIVE_NETWORK,
}

_CACHE: dict[str, Gio.BytesIcon] = {}


def _bytes_icon(svg: str) -> Gio.BytesIcon:
    data = svg.encode("utf-8")
    return Gio.BytesIcon.new(GLib.Bytes.new(data))


def get_icon(key: str | None) -> Gio.BytesIcon | None:
    """Return the Windows 11 style icon for *key*, or None if unknown."""
    if not key:
        return None
    svg = _ICONS.get(key)
    if svg is None:
        return None
    icon = _CACHE.get(key)
    if icon is None:
        icon = _bytes_icon(svg)
        _CACHE[key] = icon
    return icon


def folder_icon(token: str | None) -> Gio.BytesIcon | None:
    """Icon for a preferred-folder token (Documents, Downloads, ...)."""
    return get_icon(token or "folder")


def disk_icon(group_key: str | None) -> Gio.BytesIcon | None:
    """Icon for a disk card, keyed by its group ('system', 'network', ...)."""
    if group_key == "network":
        return get_icon("drive-network")
    return get_icon(group_key or "local")


def computer_icon() -> Gio.BytesIcon:
    return get_icon("computer")


def network_icon() -> Gio.BytesIcon:
    return get_icon("network")
