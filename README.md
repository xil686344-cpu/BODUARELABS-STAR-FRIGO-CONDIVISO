🇬🇧 **English** · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# FRIGO-CONDIVISO — shared fridge against waste

`★ New generation, to be reviewed.`

Shared foods for families, communities and small offices: boxes
(home, office), quantities, expiry alerts, who takes what.
Offline-first for PC, Mac, iOS and Android. No accounts, no cloud:
each device keeps its own `frigo-condiviso.json`.

![demo](docs/demo-en.gif)

![screenshot](docs/screenshot-en.png)

## How it works

Try it:

```
frigo list
frigo expiring --days 30
frigo take latte-1
```

## The builds

- **PC** (`pc/`): real Python engine + CLI, tested in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): native offline shells over the same logic.

Engines vendored from `BODUARELABS-STAR-KIT`: store, inventory.
Full test: `python -m pytest pc/ -q`.

## PC quickstart

```
frigo list
```

## Honest limits

Computed locally from your rules. No network, no account, no cloud.

## License

MIT — see `LICENSE`.

<p align="center">BoduareLabs ©</p>
