[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# FRIGO-CONDIVISO — frigo partagé anti-gaspillage

`★ Nouvelle génération, à vérifier.`

Aliments partagés pour familles et bureaux : boîtes (maison, bureau), quantités, alertes de péremption, qui prend quoi. Hors-ligne.

![demo](docs/demo-fr.gif)

![screenshot](docs/screenshot-fr.png)

## Comment ça marche

Essaie :

```
frigo list
frigo expiring --days 30
frigo take latte-1
```

## Les versions

- **PC** (`pc/`) : vrai moteur Python + CLI, testé en CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`) : coquilles natives hors-ligne sur la même logique.

Moteurs copiés de `BODUARELABS-STAR-KIT` : store, inventory.
Test complet : `python -m pytest pc/ -q`.

## Démarrage rapide (PC)

```
frigo list
```

## Limites honnêtes

Calculé en local depuis tes règles. Sans réseau, sans compte, sans cloud.

## Licence

MIT — voir `LICENSE`.

<p align="center">BoduareLabs ©</p>
