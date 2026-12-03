[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# FRIGO-CONDIVISO — nevera compartida contra el desperdicio

`★ Nueva generación, por revisar.`

Alimentos compartidos para familias y oficinas: cajas (casa, oficina), cantidades, avisos de caducidad, quién coge qué. Sin conexión.

![demo](docs/demo-es.gif)

![screenshot](docs/screenshot-es.png)

## Cómo funciona

Pruébalo:

```
frigo list
frigo expiring --days 30
frigo take latte-1
```

## Las versiones

- **PC** (`pc/`): motor Python real + CLI, probado en CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): interfaces nativas sin conexión sobre la misma lógica.

Motores copiados de `BODUARELABS-STAR-KIT`: store, inventory.
Prueba completa: `python -m pytest pc/ -q`.

## Inicio rápido (PC)

```
frigo list
```

## Límites honestos

Calculado en local con tus reglas. Sin red, sin cuenta, sin nube.

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **PC/Mac en Monterey**: CLI y tests con Python Intel de python.org (`python -m pytest pc/ -q`); `mac/`/`ios/` compilan con Xcode máx. 14.2, `android/` con Android Studio.
- **Todo offline**: sin cuenta, sin nube — ideal para el Trashcan incluso sin red.
- **WORKAROUND iOS**: firmar `ios/` necesita Xcode 14.2 (sideload personal); si no, usa `pc/` o `mac/`.

## Licencia

MIT — ver `LICENSE`.

<p align="center">BoduareLabs ©</p>
