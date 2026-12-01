---
type: groupe
nom: "Epitech"
tags: [groupe, joueurs]
---

# Groupe : Epitech

**[[🏠 Accueil|← Accueil]]**

---

## Membres

- [[Bardina|Bardina]]
- [[BrunoBoulon|BrunoBoulon]]
- [[GrokLeMagnok|GrokLeMagnok]]
- [[Gronk|Gronk]]
- [[KaoMo|Kao'Mo]]
- [[Kyrreth|Kyrreth]]
- [[Parrping|Parrping]]

---

## Aperçu du groupe

```dataviewjs
const pages = dv.pages('"Joueurs/Epitech"').where(p => p.type === "personnage");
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
WHERE groupe = "Epitech"
SORT date DESC
LIMIT 5
```
