"""Generate themes/calmora.yaml from a small palette definition.

Each theme gets a light and a dark mode (Home Assistant switches between them
automatically, following the device setting, or the user picks one).

Run:  python tools/build_themes.py
"""
from pathlib import Path

# name -> (light primary, light accent, dark primary, dark accent, description)
PALETTES = {
    "Ocean":    ("#2F7F9E", "#E08A5C", "#6DB8D4", "#F0A57E", "Ruhiges Blau-Petrol"),
    "Sage":     ("#58866A", "#C08A4E", "#8EBF9F", "#DDB07A", "Sanftes Salbeigrün"),
    "Lavender": ("#7563B0", "#D07C8E", "#AA9CE0", "#EAA2B1", "Weiches Lavendel"),
    "Sand":     ("#B06C48", "#4F8C8A", "#E2A47F", "#7FC2BF", "Warmes Terrakotta"),
    "Rose":     ("#B05874", "#5E8FB0", "#E59BB1", "#8FBEDD", "Dezentes Altrosa"),
    "Graphite": ("#55677B", "#C7894F", "#9DAABA", "#E2AE7A", "Neutrales Graphit"),
    "Midnight": ("#4660C4", "#C2669A", "#879DF2", "#E294C0", "Tiefes Nachtblau"),
    "Forest":   ("#3F7A5A", "#B9873F", "#6FB58E", "#E0B86E", "Kräftiges Waldgrün"),
}

FONT = '"Inter", "Segoe UI", Roboto, system-ui, -apple-system, sans-serif'


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb2hex(c):
    return "#{:02X}{:02X}{:02X}".format(*[max(0, min(255, round(v))) for v in c])


def mix(a, b, t):
    """Mix colour a with colour b by t (0 = a, 1 = b)."""
    ra, rb = hex2rgb(a), hex2rgb(b)
    return rgb2hex([ra[i] + (rb[i] - ra[i]) * t for i in range(3)])


def rgb_str(h):
    return ", ".join(str(v) for v in hex2rgb(h))


def mode_vars(primary, accent, dark):
    if dark:
        bg = mix("#101215", primary, 0.06)
        bg2 = mix("#16191D", primary, 0.07)
        card = mix("#1B1E23", primary, 0.08)
        text = mix("#E9EBEE", primary, 0.05)
        text2 = mix("#A6ADB6", primary, 0.10)
        disabled = mix("#6B727C", primary, 0.08)
        divider = mix("#2B3037", primary, 0.12)
        input_bg = mix("#22262C", primary, 0.08)
        shadow = "0 2px 10px rgba(0, 0, 0, 0.35)"
        on_primary = "#101215"
        success, warning, error, info = "#6CC08B", "#E7B85A", "#EF7B7B", "#6FB3E8"
    else:
        bg = mix("#F6F7F8", primary, 0.04)
        bg2 = mix("#ECEEF1", primary, 0.06)
        card = mix("#FFFFFF", primary, 0.012)
        text = mix("#1E2227", primary, 0.10)
        text2 = mix("#5D646E", primary, 0.12)
        disabled = mix("#A3A9B1", primary, 0.08)
        divider = mix("#E1E4E8", primary, 0.08)
        input_bg = mix("#F1F3F5", primary, 0.05)
        shadow = "0 1px 3px rgba(20, 24, 30, 0.06), 0 6px 18px rgba(20, 24, 30, 0.06)"
        on_primary = "#FFFFFF"
        success, warning, error, info = "#3E9B62", "#C98A1B", "#C94F4F", "#3A86C8"

    return {
        # Kernfarben
        "primary-color": primary,
        "dark-primary-color": mix(primary, "#000000", 0.18),
        "light-primary-color": mix(primary, "#FFFFFF", 0.55),
        "accent-color": accent,
        "rgb-primary-color": rgb_str(primary),
        "rgb-accent-color": rgb_str(accent),
        "text-primary-color": on_primary,
        "text-accent-color": on_primary,
        "rgb-text-primary-color": rgb_str(on_primary),
        # Hintergründe
        "primary-background-color": bg,
        "secondary-background-color": bg2,
        "lovelace-background": bg,
        "card-background-color": card,
        "ha-card-background": card,
        "rgb-primary-background-color": rgb_str(bg),
        "rgb-card-background-color": rgb_str(card),
        "ha-dialog-surface-background": card,
        "mdc-theme-surface": card,
        "code-editor-background-color": bg2,
        "markdown-code-background-color": bg2,
        # Text
        "primary-text-color": text,
        "secondary-text-color": text2,
        "disabled-text-color": disabled,
        "rgb-primary-text-color": rgb_str(text),
        "rgb-secondary-text-color": rgb_str(text2),
        "divider-color": divider,
        "outline-color": divider,
        # Header & Sidebar
        "app-header-background-color": bg,
        "app-header-text-color": text,
        "app-header-selection-bar-color": primary,
        "app-header-edit-background-color": bg2,
        "sidebar-background-color": card,
        "sidebar-text-color": text2,
        "sidebar-icon-color": text2,
        "sidebar-selected-text-color": primary,
        "sidebar-selected-icon-color": primary,
        "sidebar-menu-button-text-color": text,
        # Icons & Zustände
        "paper-item-icon-color": text2,
        "paper-item-icon-active-color": primary,
        "state-icon-color": text2,
        "state-icon-active-color": primary,
        "state-active-color": primary,
        "state-light-active-color": accent,
        "state-on-color": primary,
        "state-off-color": disabled,
        "state-unavailable-color": disabled,
        "success-color": success,
        "warning-color": warning,
        "error-color": error,
        "info-color": info,
        # Schalter / Slider / Eingaben
        "switch-checked-color": primary,
        "switch-checked-button-color": primary,
        "switch-checked-track-color": primary,
        "switch-unchecked-button-color": card if dark else "#FFFFFF",
        "switch-unchecked-track-color": disabled,
        "slider-color": primary,
        "slider-bar-color": divider,
        "paper-slider-knob-color": primary,
        "paper-slider-active-color": primary,
        "paper-slider-container-color": divider,
        "input-fill-color": input_bg,
        "input-ink-color": text,
        "input-label-ink-color": text2,
        "input-idle-line-color": divider,
        "input-hover-line-color": text2,
        "input-outlined-idle-border-color": divider,
        "mdc-theme-primary": primary,
        "mdc-theme-secondary": accent,
        "mdc-theme-on-primary": on_primary,
        "mdc-text-field-fill-color": input_bg,
        "mdc-select-fill-color": input_bg,
        "mdc-text-field-ink-color": text,
        "mdc-text-field-label-ink-color": text2,
        "mdc-checkbox-unchecked-color": text2,
        "table-row-background-color": card,
        "table-row-alternative-background-color": bg2,
        "data-table-background-color": card,
        # Badges / Chips
        "label-badge-background-color": card,
        "label-badge-text-color": text,
        "label-badge-red": error,
        "label-badge-blue": info,
        "label-badge-green": success,
        "label-badge-yellow": warning,
        "ha-assist-chip-filled-container-color": bg2,
        "badge-color": primary,
        # Form & Tiefe
        "ha-card-border-radius": "18px",
        "ha-card-border-width": "1px",
        "ha-card-border-color": divider,
        "ha-card-box-shadow": shadow,
        "ha-dialog-border-radius": "24px",
        "ha-tile-border-radius": "18px",
        "ha-badge-border-radius": "999px",
        "mush-card-border-radius": "18px",
        "mush-icon-border-radius": "14px",
        "ha-card-header-font-size": "1.1rem",
        "ha-font-family-body": FONT,
        "primary-font-family": FONT,
        "paper-font-common-base_-_font-family": FONT,
        "mdc-typography-font-family": FONT,
        # Diagramme (Verlauf / Energie)
        "history-unknown-color": disabled,
        "energy-grid-consumption-color": info,
        "energy-solar-color": warning,
        "energy-battery-in-color": success,
        "energy-battery-out-color": accent,
    }


# Responsive Feinschliff - wirkt nur, wenn card-mod (HACS) installiert ist.
# Ohne card-mod wird es einfach ignoriert.
CARD_MOD_CARD = """\
ha-card {
  transition: box-shadow 0.25s ease, transform 0.25s ease, background 0.25s ease;
}
@media (hover: hover) {
  ha-card:hover { box-shadow: 0 4px 22px rgba(0, 0, 0, 0.12); }
}
/* Handy: etwas kompakter, damit mehr auf den Bildschirm passt */
@media (max-width: 600px) {
  ha-card { --ha-card-border-radius: 16px; }
  .card-content { padding: 12px 14px; }
  .card-header { font-size: 1.05rem; padding: 14px 14px 4px; }
}
/* Tablet: Touch-freundliche Abstände */
@media (min-width: 601px) and (max-width: 1100px) {
  .card-content { padding: 14px 16px; }
}
"""

CARD_MOD_ROOT = """\
/* Header auf dem Handy etwas schlanker */
@media (max-width: 600px) {
  .toolbar { --header-height: 52px; }
}
"""


def yaml_str(v):
    s = str(v)
    if s.startswith("#") or any(c in s for c in ':",') or s[:1].isdigit():
        return '"' + s.replace('"', '\\"') + '"'
    return s


def theme_block(name, lp, la, dp, da, desc):
    slug = f"calmora-{name.lower()}"
    out = [f"# {desc}", f"Calmora {name}:"]
    out.append(f"  card-mod-theme: Calmora {name}")
    out.append("  card-mod-card: |")
    out += ["    " + l if l else "" for l in CARD_MOD_CARD.splitlines()]
    out.append("  card-mod-root: |")
    out += ["    " + l if l else "" for l in CARD_MOD_ROOT.splitlines()]
    out.append("  modes:")
    for mode, (p, a, dark) in (("light", (lp, la, False)), ("dark", (dp, da, True))):
        out.append(f"    {mode}:")
        for k, v in mode_vars(p, a, dark).items():
            out.append(f"      {k}: {yaml_str(v)}")
    return "\n".join(out), slug


def main():
    root = Path(__file__).resolve().parent.parent
    header = (
        "# Calmora Themes for Home Assistant\n"
        "# AUTOMATISCH ERZEUGT von tools/build_themes.py - bitte dort ändern.\n"
        "# Jedes Theme enthält einen hellen und einen dunklen Modus.\n"
        "# Im Profil 'Automatisch' wählen = folgt Handy/PC Dark-Mode.\n\n"
    )
    blocks = [theme_block(n, *p)[0] for n, p in PALETTES.items()]
    (root / "themes").mkdir(exist_ok=True)
    (root / "themes" / "calmora.yaml").write_text(header + "\n\n".join(blocks) + "\n", encoding="utf-8")
    print(f"{len(blocks)} Themes geschrieben -> themes/calmora.yaml")


if __name__ == "__main__":
    main()
