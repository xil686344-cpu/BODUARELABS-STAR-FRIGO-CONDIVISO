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

## Licencia

MIT — ver `LICENSE`.

<p align="center">BoduareLabs ©</p>
