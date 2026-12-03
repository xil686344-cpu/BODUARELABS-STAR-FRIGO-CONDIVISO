[🇬🇧 English](README.md) · 🇮🇹 **Italiano** · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# FRIGO-CONDIVISO — frigo condiviso anti-spreco

`★ Nuova generazione, da ricontrollare.`

Alimenti condivisi per famiglie, comunità e piccoli uffici: contenitori
(casa, ufficio), quantità, avvisi di scadenza, chi prende cosa.
Offline-first per PC, Mac, iOS e Android. Niente account, niente cloud:
ogni dispositivo tiene il suo `frigo-condiviso.json`.

![demo](docs/demo-it.gif)

![screenshot](docs/screenshot-it.png)

## Come funziona

Provalo:

```
frigo list
frigo expiring --days 30
frigo take latte-1
```

## Le versioni

- **PC** (`pc/`): motore Python reale + CLI, testato in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): gusci nativi offline sulla stessa logica.

Motori copiati da `BODUARELABS-STAR-KIT`: store, inventory.
Test completo: `python -m pytest pc/ -q`.

## Avvio rapido (PC)

```
frigo list
```

## Limiti onesti

Calcolato in locale dalle tue regole. Niente rete, niente account, niente cloud.

## Licenza

MIT — vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>
