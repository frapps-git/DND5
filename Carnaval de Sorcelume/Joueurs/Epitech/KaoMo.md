---
type: personnage
player: Simon
class: Roublard
level: 2
species: Drow
background: Criminel
languages: Commun, Elfique, Jargon des voleurs
str: 6
dex: 14
con: 11
inte: 11
wis: 12
cha: 13
ac: 13
max_hp: 8 dé de vie?
hp: 7
hit_dice: d8
speed: 9
saves:
  - Dextérité
  - Intelligence
skills:
  - Acrobaties
  - Investigation
  - Perception
  - Tromperie
expertise:
  - Escamotage
  - Discretion

groupe: Epitech
alignement: Chaotique neutre
---
# Kao'Mo

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[Pasted image 20261221110303.png]]
## Caractéristiques

| Caractéristique | Valeur        | Modificateur                                                                                                                 |
| --------------- | ------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Force           | `= this.str`  | `= choice(floor((this.str - 10) / 2) >= 0, "+" + string(floor((this.str - 10) / 2)), string(floor((this.str - 10) / 2)))`    |
| Dextérité       | `= this.dex`  | `= choice(floor((this.dex - 10) / 2) >= 0, "+" + string(floor((this.dex - 10) / 2)), string(floor((this.dex - 10) / 2)))`    |
| Constitution    | `= this.con`  | `= choice(floor((this.con - 10) / 2) >= 0, "+" + string(floor((this.con - 10) / 2)), string(floor((this.con - 10) / 2)))`    |
| Intelligence    | `= this.inte` | `= choice(floor((this.inte - 10) / 2) >= 0, "+" + string(floor((this.inte - 10) / 2)), string(floor((this.inte - 10) / 2)))` |
| Sagesse         | `= this.wis`  | `= choice(floor((this.wis - 10) / 2) >= 0, "+" + string(floor((this.wis - 10) / 2)), string(floor((this.wis - 10) / 2)))`    |
| Charisme        | `= this.cha`  | `= choice(floor((this.cha - 10) / 2) >= 0, "+" + string(floor((this.cha - 10) / 2)), string(floor((this.cha - 10) / 2)))`    |

## Combat

- **Classe d'armure :** `= this.ac`
- **Points de vie :** `= this.hp` / `= this.max_hp`
- **Dés de vie :** `= this.level` `= this.hit_dice`
- **Vitesse :** `= this.speed` m
- **Bonus de maîtrise :** `= "+" + string(floor((this.level - 1) / 4) + 2)`
- **Initiative :** `= choice(floor((this.dex - 10) / 2) >= 0, "+" + string(floor((this.dex - 10) / 2)), string(floor((this.dex - 10) / 2)))`
- **Perception passive :** `= 10 + floor((this.wis - 10) / 2) + choice(contains(this.skills, "Perception"), floor((this.level - 1) / 4) + 2, 0)`

## Jets de sauvegarde et compétences

```dataviewjs
const p = dv.current();
if (!p) { dv.paragraph("Aucune page courante."); } else {

const num = (val, def = 10) => (typeof val === "number" && !isNaN(val) ? val : def);
const level = num(p.level, 1);
const prof = Math.floor((level - 1) / 4) + 2;
const mod = (score) => Math.floor((num(score, 10) - 10) / 2);
const sign = (n) => (n >= 0 ? "+" : "") + n;

const toArray = (val) => Array.isArray(val) ? val : (val ? [String(val)] : []);
const has = (list, name) => toArray(list).includes(name);

const abilities = [
  ["Force", "str"], ["Dextérité", "dex"], ["Constitution", "con"],
  ["Intelligence", "inte"], ["Sagesse", "wis"], ["Charisme", "cha"]
];

const skills = [
  ["Acrobaties", "dex"], ["Dressage", "wis"], ["Arcanes", "inte"],
  ["Athlétisme", "str"], ["Tromperie", "cha"], ["Histoire", "inte"],
  ["Perspicacité", "wis"], ["Intimidation", "cha"], ["Investigation", "inte"],
  ["Médecine", "wis"], ["Nature", "inte"], ["Perception", "wis"],
  ["Représentation", "cha"], ["Persuasion", "cha"], ["Religion", "inte"],
  ["Escamotage", "dex"], ["Discrétion", "dex"], ["Survie", "wis"]
];

const short = Object.fromEntries(abilities.map(([name, key]) => [key, name.slice(0, 3)]));

dv.table(["Jet de sauvegarde", "Bonus"], abilities.map(([name, key]) => {
  const proficient = has(p.saves, name);
  return [(proficient ? "● " : "○ ") + name, sign(mod(p[key]) + (proficient ? prof : 0))];
}));

dv.table(["Compétence", "Caractéristique", "Bonus"], skills.map(([name, key]) => {
  const expert = has(p.expertise, name);
  const proficient = expert || has(p.skills, name);
  const bonus = mod(p[key]) + (expert ? 2 * prof : proficient ? prof : 0);
  return [(expert ? "◆ " : proficient ? "● " : "○ ") + name, short[key], sign(bonus)];
}));

} // fin du else
```

## Armes

[[Armes|Dague]] - Finesse, légère, lancer (6/18m)
[[Armes|Arc court]] - A deux mains, (24/96m)
1 dague + 1

## Maîtrises
Armures légères
Armes courantes, arbalète de poing, épée courte, épée longue, rapière
Outils de voleurs

## Capacités et traits
Tueur à gage
Accointance avec la pègre - Contact fiable et digne de confiance avec n'importe quel réseau de criminel

Expertise - Discretion / Escamotage

Attaque sournoise - 1d6 dégats supplémentaires si avantage au jet d'attaque (arme finesse ou distance)
Pas besoin d'avantage si un autre enemi de la cible est a 1.5m ou moins, ou ennemi incapable d'agir 

Vision dans le noir - 36m

Ascendance féérique - Avantage JS contre les effets charme, la magie ne peut pas vous endormir

Transe - Les elfes n'ont pas besoin de dormir, ils méditent profondément 4h par jour (équivalent repos long)

Sensibilité au soleil - Desavantage aux jets d'attaques et Perception basé sur la vue quand vous êtes exposé au soleil

Ruse - Vous pouvez effectuer une action bonus à chacun de vos tours en combat. Cette action ne peut être utilisée que pour Se désengager, Se cacher ou Foncer.

## Sorts
**Niveau 0**
- [[Lumieres-dansantes]] (A,V,S,M,Concentration)


## Équipement

10 Pièces d'or
2 dagues
1 dague +1
Arc court
20 flèches
Vêtements communs sombres avec une capuche
Armure de cuir
1 Sac a dos
1 sac de 1000 billes
3 mètres de chaîne
1 cloche
5 bougies
1 pied-de-biche
1 marteau
10 pitons
1 lanterne à capuchon
2 flasques d'huile
5 jours de rations
1 boite d'allume-feu 
1 gourde d'eau 
Sac de thé (dispertion magique)
1 patte de lapin


## Personnalité

| Aspect     | Détail                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------       |
| **Traits** | Je préfère me faire un nouvel ami qu'un nouvel ennemi.                                                        |
| **Idéal**  | Liberté. Les chaînes sont faites pour être brisées, de même que ceux qui les forgent (Chaotique).             |
| **Lien**   | Quelqu'un que j'aimais est mort à cause d'une erreur que j'ai faite. Cela ne se reproduira plus               |
| **Défaut** | Une personne innocente est en prison pour un crime que j'ai commis. Et je n'ai pas de problème avec cela      |

## Alliés et organisations

![[Pasted image 20261221110332.png]]
Une guilde fantôme. Pas de siège connu, pas d'enseigne, pas de membres qui avouent en faire partie. La Main Noire opère dans les villes portuaires du sud depuis des décennies — contrats d'élimination, chantage, disparitions propres. On ne les contacte pas, c'est eux qui viennent te trouver. Leur règle unique et absolue : chaque mission terminée, la moitié pour la guilde. Tu quittes sans permission ? Tu deviens une mission.

Kao'Mo a été recruté par Devrath le Gris, qui a repéré Kao'Mo dans les ruelles d'Athkatla. Un demi-elfe d'une centaine d'années, cheveux argentés, toujours habillé comme un comptable ennuyeux. Il ne tue jamais lui-même, plus maintenant  mais il a formé une trentaine d'assassins en vingt ans et n'en a perdu que deux. Il a vu quelque chose en Kao'Mo que les autres gamins des rues n'avaient pas : pas de la rage, pas du désespoir. Du calcul. Il l'a formé six mois, lui a appris à tomber sans bruit, à doser le poison, à lire une pièce avant d'y entrer.
Quand Kao'Mo est parti sans un mot, Drevath n'a pas lancé de contrat sur lui par fierté pour sa jeune recrue. 

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à sourire.


Background d'enfance : 
Kao'Mo n'a jamais connu Menzoberranzan ni les Maisons drows. Rejeté dans une ville portuaire humaine à cause de son apparence, il a grandi dans les égouts et les ruelles, survivant par le vol, la débrouille et la fuite. À seize ans, un assassin de guilde remarqua son talent pour disparaître sans laisser de traces et lui enseigna son métier. Il prit tout ce qu'il pouvait apprendre avant de partir travailler seul, refusant de partager ses contrats ou sa liberté.

Kao'Mo observe toujours avant d'agir, mémorise les visages et repère les sorties. Il parle peu, sourit rarement et accorde difficilement sa confiance, mais respecte toute personne compétente, quelle que soit sa race. Pragmatique jusqu'au cynisme, il n'est pas cruel par plaisir : la cruauté lui paraît simplement inutile. Avec ses rares proches, il devient étonnamment honnête et direct, ce qui tient lieu d'affection.

Kao'Mo accepte les contrats les plus difficiles et ne demande jamais pourquoi une cible doit mourir, seulement combien cela rapporte. Il juge chaque décision selon le risque et le bénéfice, jamais selon le bien ou le mal. Son ambition n'est ni la gloire ni la vengeance : il veut simplement une vie confortable, des armes de qualité et n'avoir plus jamais faim ou froid. Son principal défaut est simple : il ne travaille jamais gratuitement, même pour une bonne cause ou pour ses alliés.

## Description physique
**Age :** 67 ans
**Taille :** 1m88
**Poids :** 60kg
**Yeux :** Rouges
**Peau :** Gris nardo
**Cheveux :** long, noirs, tréssés
**Autre :** 