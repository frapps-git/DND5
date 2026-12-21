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
- [[Ingo Alvarez Tarvieza|Val]]

---

## Aperçu du groupe

```dataviewjs
const pages = dv.pages('"Carnaval de Sorcelume/Joueurs/Groupe 2"').where(p => p.type === "personnage");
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

# Objectifs : Objets perdus

- [ ] [[Bethel]] :  Créativité artistique, dans la [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#Pipe des monstres de fumées|Pipe des monstres de fumées]] chez [[Endelyne Tombelune]] zone [[Niveau 2 de la tour#M22|M22]]
- [ ] [[Almogur]] : Capacité à écrire lisiblement, dans [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#INSTRUMENT À MESSAGE|l'instrument à message]] chez [[Skabatha Belladone]] zone [[Longue souche - Pièces#L16. CHAMBRE DE MÈRE-GRAND BELLADONE|L.16]]
- [ ] [[Galathe]] : Sens de l'orientation, dans [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#ORBE BOUSSOLE|l'orbe boussole]] chez [[Endelyne Tombelune]] zone [[Niveau 2 de la tour#M22|M22]]
- [ ] [[KaoMo]] : 8cm de moins, dans une [[Perche-retractable]] chez [[Bavlorna Paillepourrie]] zone [[Deuxième étage#B19. LE TRÉSOR DE BAVLORNA|B19]]
- [ ] Position de la corne de l'Alicorne chez Skylla l'occultiste
# Résumé chapitre 1
- Galathé à une boule a facette pour Astro
- Galathé à une poussière de pixie
- Voeux : Almogur et Bethel
- Bethel a une potion d'avantage
- Galathé à réussi à dresser une libellule
- Bethel à un gateau d'invisibilité

# Résumé chapitre 2
- Talavar sauf
- Agdon mort