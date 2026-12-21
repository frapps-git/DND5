---
type: personnage
player: Valentin
class: Roublard
level: 2
species: Gnome des foret
background: Criminel
languages: Commun, Gnome, Sylvestre, Argot des voleurs, Communication avec les animaux
str: 11
dex: 17
con: 10
inte: 15
wis: 13
cha: 15
ac: 13
max_hp: 8
hp: 8
hit_dice: d8
speed: 7.5
saves:
  - Dextérité
  - Intelligence
skills:
  - Escamotage
  - Discretion
  - Investigation
  - Tromperie
  - Performance
  - Persuasion

expertise:
  - Escamotage
  - Investigation


groupe: Groupe 2
alignement: Chaotique neutre
---
# Ingo Alvarez Tarvieza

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
[[Armes|Rapière]] - 1d8 perforant, Finesse
[[Armes|Arc court]] - 1d6 perforant, Munitions (portée 24 m/96 m), à deux mains

## Maîtrises
Maitrises :
Armures légères
Armes courantes, arbalète de poing,épée longue, rapière, épée courte

## Capacités et traits
Accointance avec la pègre
 
Attaque sournoise : 1d6 supplémentaire sur une attaque avec avantage (arme finesse ou distance)
 
Spécialité : Tueur à gages

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Lumieres-dansantes]]
- [[Fouet-epineux]]
- [[Bouffee-de-poison]]

**Niveau 1**
<input type="checkbox"> <input type="checkbox">
- [ ] [[Amitie-avec-les-animaux]]
- [ ] [[Purification-de-la-nourriture-et-de-leau]]
- [ ] [[Baies-nourricieres]]
- [ ] [[Saut]]
- [ ] [[Soins]]
- [ ] [[Vague-tonnante]]
- [ ] [[Charme-personne]]
- [ ] [[Communication-avec-les-animaux]]
- [ ] [[Creation-ou-destruction-deau]]
- [ ] [[Detection-de-la-magie]]
- [ ] [[Detection-du-poison-et-des-maladies]]
- [ ] [[Enchevetrement]]
- [ ] [[Grande-foulee]]
- [ ] [[Lueurs-feeriques]]
- [ ] [[Mot-de-guerison]]
- [ ] [[Nappe-de-brouillard]]

### Sorts :
Nombre de Sorts préparés :  `= floor((this.cha - 10) / 2)+floor(this.cha / 2)`

## Équipement

15 Pièces d'or
2 dagues finesse, lancer,légère
1 rapière finesse
un arc court 20 flèches
outils de voleur
1 sac a dos
2 sac de 1000 billes,3 mètres de ficelles,une cloche,5 bougies,un pied de biche, un marteau,10 pitons,une lanterne a capote, 2 flasques d'huile,5 jours de rations, une boite a amadou, une outre, Un rouleau de 15m de corde de chanvre
une boite de jeux
Pied de biche
vêtements ordinaires sombres avec une capuche

## Personnalité

| Aspect     | Détail                                                                                                                                                       |
| ---------- | -------------------------------------------------------------------------------------------------------                                                      |
| **Traits** | La première chose que je fais dans un nouveau lieu est de noter les emplacements de toute chose précieuse, ou bien là où ces choses pourraient être cachées. |
| **Idéal**  | Charité. Je vole des riches pour pouvoir aider ceux qui sont dans le besoin.                                                                                 |
| **Lien**   | Je vais devenir le plus grand voleur qui n'ait jamais été.                                                                                                   |
| **Défaut** | S'il y a un plan, je vais l'oublier. Si je ne l'oublie pas, je l'ignore.                                                                                     |

## Alliés et organisations

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu 8cm de votre taille.

## Description physique
**Age :** 
**Taille :** 
**Poids :** 
**Yeux :** 
**Peau :** 
**Cheveux :** 
**Autre :** 

## Familier
 - Niveau : 1
 - Race : Chouette
 - Force : 3
 - Dextérité : 13
 - Constituion : 8
 - Intelligence : 2
 - Sagesse : 12
 - Charisme : 7

### Capacité :
Serres +3 1 tranchants
Repli aérien. La chouette ne provoque pas d'attaques d'opportunité lorsqu'elle quitte l'allonge d'un ennemi en volant.
Ouïe et vue aiguisées. La chouette a un avantage aux jets de Sagesse (Perception) faisant appel à l'ouïe ou à la vue.