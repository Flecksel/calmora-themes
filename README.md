# Calmora Themes für Home Assistant

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/)
[![Validate](https://github.com/Flecksel/calmora-themes/actions/workflows/validate.yaml/badge.svg)](https://github.com/Flecksel/calmora-themes/actions/workflows/validate.yaml)

Ruhige, augenfreundliche Themes in **8 Farben**, jeweils mit **hellem und dunklem Modus**.
Weiche Kontraste, abgerundete Karten, dezente Schatten – passt sich automatisch an Handy, Tablet, PC und Wandtablet an.

![Vorschau](images/preview.svg)

| Theme | Stimmung |
|---|---|
| Calmora Ocean | Ruhiges Blau-Petrol |
| Calmora Sage | Sanftes Salbeigrün |
| Calmora Lavender | Weiches Lavendel |
| Calmora Sand | Warmes Terrakotta |
| Calmora Rose | Dezentes Altrosa |
| Calmora Graphite | Neutrales Graphit |
| Calmora Midnight | Tiefes Nachtblau |
| Calmora Forest | Kräftiges Waldgrün |

---

## Installation

### Über HACS (empfohlen)

[![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Flecksel&repository=calmora-themes&category=theme)

1. HACS → ⋮ → **Benutzerdefinierte Repositories** → URL dieses Repos, Typ **Theme**
2. „Calmora Themes“ suchen → **Herunterladen**
3. Falls noch nicht vorhanden, in `configuration.yaml`:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
4. Neu starten (einmalig) – danach reicht Entwicklerwerkzeuge → Aktionen → `frontend.reload_themes`
5. Profil (unten links) → **Theme** wählen → Modus **Automatisch** = folgt dem Dark-Mode von Handy/PC

### Manuell
`themes/calmora.yaml` nach `/config/themes/` kopieren, dann wie oben ab Schritt 3.

### Theme automatisch umschalten (optional)
```yaml
automation:
  - alias: Theme setzen
    triggers:
      - trigger: homeassistant
        event: start
    actions:
      - action: frontend.set_theme
        data:
          name: Calmora Ocean
          mode: light      # zusätzlich mit mode: dark ein dunkles setzen
      - action: frontend.set_theme
        data:
          name: Calmora Midnight
          mode: dark
```

---

## Responsive: Handy, Tablet, PC

- **Die Themes** nutzen nur Home-Assistant-Variablen und funktionieren auf jedem Gerät.
- **Das Beispiel-Dashboard** (`extras/dashboard/calmora-dashboard.yaml`) nutzt die
  *Sections*-Ansicht: Handy 1 Spalte · Tablet 2 · PC/TV bis 4 – ganz ohne Zusatzkarten.
- **Mit [card-mod](https://github.com/thomasloven/lovelace-card-mod)** (optional, HACS) kommen
  automatisch dazu: kompaktere Karten & schlankere Kopfzeile auf dem Handy, Touch-Abstände
  auf dem Tablet, sanfte Hover-Effekte am PC. Ohne card-mod wird das einfach ignoriert.

---

## Alexa-Steuerung

Befehle, Ansagen, Routinen und Sounds an deine Echo-Geräte schicken – per Dashboard-Knopf,
Automation oder Skript.

### Voraussetzung
[Alexa Media Player](https://github.com/alandtse/alexa_media_player) über HACS installieren
und mit deinem Amazon-Konto verbinden.

### Einrichtung
1. `extras/packages/calmora_alexa.yaml` nach `/config/packages/` kopieren
2. In `configuration.yaml`:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```
3. Neu starten

### Benutzung

```yaml
# Befehl ausführen – als hättest du ihn zu Alexa gesagt
- action: script.alexa_senden
  data:
    text: Schalte das Licht im Wohnzimmer aus
    modus: Befehl
    ziel: media_player.echo_kuche   # optional, leer = ein Echo

# Ansage mit Gong auf allen Echos
- action: script.alexa_senden
  data:
    text: Das Essen ist fertig!
    modus: Ansage

# Alexa-Routine starten (Name wie in der Alexa-App)
- action: script.alexa_senden
  data:
    text: Gute Nacht
    modus: Routine

# Sprechen mit Lautstärke
- action: script.alexa_senden
  data:
    text: Die Waschmaschine ist fertig
    modus: Sprechen
    lautstaerke: 40
```

| Modus | Was passiert |
|---|---|
| **Befehl** | Text wird wie ein Sprachbefehl ausgeführt („Spiele Radio Bob“, „Wie wird das Wetter“) |
| **Sprechen** | Alexa liest den Text vor |
| **Ansage** | Ansage mit Gong (auf allen gewählten Echos gleichzeitig) |
| **Routine** | Startet eine Routine aus der Alexa-App |
| **Sound** | Spielt einen Alexa-Sound, z.B. `amzn_sfx_doorbell_chime_01` |

Im Dashboard gibt es eine Alexa-Karte: Gerät wählen → Modus wählen → Text eintippen → **Senden**,
dazu Schnellbefehle (Wetter, Nachrichten, Stopp, „Essen ist fertig“, „Gute Nacht“).

### Blueprints
- [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FFlecksel%2Fcalmora-themes%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fcalmora%2Falexa_ansage_bei_ereignis.yaml)
  **Alexa-Ansage bei Ereignis** – z.B. Klingel, Waschmaschine, Fenster offen; mit Nicht-stören-Zeit
- [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FFlecksel%2Fcalmora-themes%2Fblob%2Fmain%2Fblueprints%2Fscript%2Fcalmora%2Falexa_befehl.yaml)
  **Alexa-Befehl** – fester Befehl als Skript, perfekt für Buttons

---

## Selbst anpassen / neue Farbe

Alle Themes werden aus `tools/build_themes.py` erzeugt. Farbe in `PALETTES` ändern oder
ergänzen, dann:

```bash
python tools/build_themes.py   # schreibt themes/calmora.yaml
python tools/build_preview.py  # aktualisiert images/preview.svg
```

## Lizenz
MIT
