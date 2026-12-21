---
type: personnage
player: Alexeï
class: Occultiste
level: 2
species: Humain
background: Charlatan
languages: Commun, Nain
str: 9
dex: 12
con: 14
inte: 11
wis: 14
cha: 19
ac: 11
max_hp: 10
hp: 10
hit_dice: d8
speed: 9
saves:
  - Sagesse
  - Charisme
skills:
  - Escamotage
  - Arcane
  - Investigation
  - Tromperie
expertise:

groupe: Groupe 2
alignement: Chaotique neutre
---
# Almogur

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*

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

## Maîtrises
Armes courantes
outil de contrefaçon, accessoire de déguisement

## Capacités et traits
Aptitudes : 
Fausse identité
 
Protecteur d'outre monde, pacte magique
 
Repos court nécessaire pour récupérer les emplacements de sorts

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Sorts/Lueurs-feeriques|Lueurs-feeriques]]
- [[Sorts/Sommeil|Sommeil]]
- [[Sorts/Decharge-occulte|Decharge-occulte]]
- [[Protection-contre-les-armes]]

**Niveau 1**
<input type="checkbox">
- [ ] [[Sorts/Malefice|Malefice]] (C,VSM)
- [ ] [[Sorts/Tentacules-de-Hadar|Tentacules-de-Hadar]] (VS)

### Sorts :
Nombre de Sorts préparés :  `= floor((this.cha - 10) / 2)+floor(this.cha / 2)`

## Équipement

15 Pièces d'or
Dague (légere, finnesse, jet)
Focaliseur arcanique
Un sac a dos, un traité de connaissance, une bouteille d'encre, un porte plume, 10 feuilles de parchemin, un petit sac de sables, un petit couteau
De beaux habits, des accessoires de déguisement, dés pipés


## Personnalité

| Aspect     | Détail                                                                                                                                    |
| ---------- | -------------------------------------------------------------------------------------------------------                                   |
| **Traits** | Je mens sur à peu près tout, même s'il n'y a aucune bonne raison pour le faire. Je change d'identité comme de chemise.                    |
| **Idéal**  | Indépendance. Je suis un esprit libre, personne ne me dit ce que je dois faire (Chaotique).                                               |
| **Lien**   | J'ai floué la mauvaise personne et ai intérêt à tout faire pour qu'elle ne recroise plus jamais mon chemin ou celui d'un de mes proches.  |
| **Défaut** | Je suis trop gourmand lorsqu'il s'agit de profit. Je ne peux pas m'empêcher de prendre des risques lorsque de l'argent est en jeu.        |

## Alliés et organisations

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à écrire lisiblement.

## Description physique
**Age :** 
**Taille :** 
**Poids :** 
**Yeux :** 
**Peau :** 
**Cheveux :** 
**Autre :** 