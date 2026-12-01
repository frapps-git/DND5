---
type: groupe
nom: "Groupe 1"
tags: [groupe, joueurs]
---

# Groupe : Groupe 1

**[[🏠 Accueil|← Accueil]]**

---

## Membres

- [[Edwin Togr|Edwin Togr]]
- [[Elendil de Tyr|Elendil de Tyr]]
- [[Nihal|Nihal]]

---

## Aperçu du groupe

```dataviewjs
const pages = dv.pages('"Joueurs/Groupe 1"').where(p => p.type === "personnage");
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
WHERE groupe = "Groupe 1"
SORT date DESC
LIMIT 5
```
