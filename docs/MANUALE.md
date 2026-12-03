# Frigo condiviso — manuale onesto

Due contenitori di esempio: `casa` e `ufficio`. Ogni voce ha nome,
quantità, scadenza (AAAA-MM-GG) e contenitore.

PC: `python pc/frigo.py add ID "Nome" --qty "1 L" --expiry 2026-12-06 --box casa`
poi `list`, `expiring --days 3`, `take ID`.
Mac / iOS / Android: aggiungi dalla maschera, scorri la lista,
tieni premuto (Android) o premi Preso (Mac) per consumare.

Onesto: nessuna sincronizzazione tra dispositivi (ogni telefono/PC tiene
il suo file locale), nessun account, nessun cloud. La condivisione reale
tra coinquilini richiede di guardarsi il telefono o esportare il JSON.
