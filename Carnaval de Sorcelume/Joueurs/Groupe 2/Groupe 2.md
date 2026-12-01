---
type: groupe
nom: "Groupe 2"
tags: [groupe, joueurs]
---

# Groupe : Groupe 2

**[[🏠 Accueil|← Accueil]]**

---

## Membres

- [[Almogur|Almogur]]
- [[Bethel|Bethel]]
- [[Galathe|Galathé]]
- [[Val|Val]]

---

## Aperçu du groupe

```dataviewjs
const pages = dv.pages('"Joueurs/Groupe 2"').where(p => p.type === "personnage");
dv.table(
  ["Personnage", "Niv.", "Race", "Classe", "Joueur", "PV"],
  pages.map(p => [
    p.file.link,
    p.level ?? "?",
    p.species ?? "?",
    p.class ?? "?",
    p.player ?? "?",
    (p.hp ?? "?") + " / " + (p.max_hp ?? "?")
  ])
);
```

---

## Dernières séances

```dataview
TABLE date AS "Date", titre AS "Titre"
FROM "Campagne/Seances"
WHERE groupe = "Groupe 2"
SORT date DESC
LIMIT 5
```
