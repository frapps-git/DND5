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
const pages = dv.pages('"Carnaval de Sorcelume/Joueurs/Groupe 1"').where(p => p.type === "personnage");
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

- [ ] [[Nihal]] : Capacité à écrire lisiblement, dans [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#INSTRUMENT À MESSAGE|l'instrument à message]] chez [[Skabatha Belladone]] zone [[Longue souche - Pièces#L16. CHAMBRE DE MÈRE-GRAND BELLADONE|L.16]]
- [ ] [[Elendil de Tyr]] : Capacité à sourire, dans [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#BAGUETTE DU JOVIAL|Baguette du jovial]] chez [[Bavlorna Paillepourrie]] zone [[Deuxième étage#B19. LE TRÉSOR DE BAVLORNA|B19]]
- [ ] [[Edwin Togr]] : Impossible de garder un secret, dans [[Carnaval de Sorcelume/Objets Magiques/Objets Magiques#Baguette des secrets|Baguette des secrets]] chez [[Skabatha Belladone]] zone [[Longue souche - Pièces#L16. CHAMBRE DE MÈRE-GRAND BELLADONE|L.16]]
- [x] Position de la corne de l'Alicorne parmi les braises de Déchéance zone [[Zones de déchéance# D18. CHAUDRON DE BAVLORNA|D18]], récupéré par Elendil
# Résumé chapitre 1
- Plumevienne à une bonne impression de tous
- Le halfelin est partie en prismeer
- Palasha a donné des cours de chants à tous
- Pied de cire à donné des cours d'art dramatique à Nihal et Edwin
- Nihal a donné un bouton au calliope
- Elendil est hanté pendant 1 jour
- Edwin a gagné la course d'escargot
- Elendil est le monarque
- Voeux : Nihal : écrire de manière lisibile
- Voeux : Edwin : retrouver un sens à la vie

# Résumé chapitre 2
- Talavar est sauf
- Coeur d'Octavian est rendu
- Gullop est terrifié a rendu le codex
- L'usine de ballon est éteinte
- Edwin a vendu son iris (iris transparent ) et sa capacité à danser a colifichet contre un monocle
- Elendil a signé un pacte, il a 8J pour le portrait à ça et la
- Agdon vivant