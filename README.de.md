[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# FRIGO-CONDIVISO — geteilter Kühlschrank gegen Verschwendung

`★ Neue Generation, zu prüfen.`

Geteilte Lebensmittel für Familien und Büros: Boxen (Haus, Büro), Mengen, Ablaufwarnungen, wer nimmt was. Offline.

![demo](docs/demo-de.gif)

![screenshot](docs/screenshot-de.png)

## Wie es funktioniert

Probiere es:

```
frigo list
frigo expiring --days 30
frigo take latte-1
```

## Die Versionen

- **PC** (`pc/`): echte Python-Engine + CLI, getestet in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): native Offline-Hüllen über derselben Logik.

Engines kopiert aus `BODUARELABS-STAR-KIT`: store, inventory.
Vollständiger Test: `python -m pytest pc/ -q`.

## Schnellstart (PC)

```
frigo list
```

## Ehrliche Grenzen

Lokal aus deinen Regeln berechnet. Kein Netz, kein Konto, keine Cloud.

## Lizenz

MIT — siehe `LICENSE`.

<p align="center">BoduareLabs ©</p>
