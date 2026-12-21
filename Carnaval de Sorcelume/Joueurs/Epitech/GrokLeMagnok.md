---
type: personnage
player: Haytam
class: Moine
level: 2
species: Nain des montagnes
background: Soldat
languages: Commun, Nain
str: 15
dex: 17
con: 14
inte: 11
wis: 13
cha: 9
ac: 14
max_hp: 21
hp: 10
hit_dice: d8
speed: 12.5
saves:
  - Force
  - Dextérité
skills:
  - Athlétisme
  - Discrétion
  - Perspicacité
  - Intimidation
expertise:
groupe: Epitech
alignement: Loyal bon
---
# Grok Le Magnok

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[Pasted image 20261221110218.png]]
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

[[Armes|Arts martiaux ]]- Usage de la dextérité au lieu de la force
[[Armes|Dague]] - Finesse légère, lancer (6/18m)

## Maîtrises
Hachettes, hache d'armes, marteaux légers, marteaux de guerre
Armes courantes, épée courte
Outil de forgeron, maçon, brasseur
Armures légères et intermédiaires

## Capacités et traits
ki :
<input type="checkbox"> <input type="checkbox"> 

Je fus un soldat éclaireur, le meilleur de l'armée.

Grade militaire - Les soldats encore fidèle à votre ancienne organisation militaire reconnaissent votre autorité et votre influence

Vision dans le noir (18 m)

Résistance Naine - Avantage JS poison, Résistance poison

Connaissance de la pierre - Sur un jet d'histoire lié au travail de la pierre,  Maitrise de la compétence Histoire + 2x bonus maitrise

Défense sans armure - Si pas d'armure ni bouclier, 10 + dex + Sag

- Fidèle
- Honnête
- Loyal
- Empathique
- Joyeux
- Naïf 
- Simplet 



## Équipement

10 Pièces d'or
Dague
10 fléchettes
1 sac à dos
1 pied de biche
1 marteau
10 pitons
10 torches 
1 boite d'allume-feu 
10 jours de rations
1 gourde d'eau
15 mètres de corde de chanvre


## Personnalité

| Aspect     | Détail                                                                                                 |
| ---------- | -------------------------------------------------------------------------------------------------------|
| **Traits** | Je suis toujours poli et respectueux.                                                                  |
| **Idéal**  | Responsabilité. Je fais ce que je dois faire et j'obéis aux autorités quand elles sont justes (Loyal). |
| **Lien**   | Mon honneur est ma vie.                                                                                |
| **Défaut** | J'obéis à la loi, même si elle provoque la misère.                                                     |

## Alliés et organisations

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre peluche adorée.


Grok est né dans une cité naine fortifiée. Très jeune, il s'est engagé dans l'armée, principalement parce qu'il voulait servir sa cité et protéger les siens.

Mais Grok n'était pas fait pour être un soldat classique. Il était petit même pour un nain, rapide, silencieux et capable de se déplacer sans être remarqué. Il est donc devenu éclaireur.

Au fil du temps, il est devenu l'un des meilleurs éclaireurs de l'armée. Il pouvait passer plusieurs jours seul derrière les lignes ennemies, observer leurs déplacements et revenir avec des informations qui sauvaient des dizaines de vies.

C'est pendant une mission particulièrement dangereuse qu'il a découvert une vieille confrérie de moines pratiquant les arts de l'ombre. Ils lui ont appris à transformer ce qui était autrefois une faiblesse : sa petite taille, sa discrétion, en véritable arme.

Grok a alors développé une philosophie assez particulière :
« Un bon soldat tue son ennemi. Un grand soldat fait en sorte que son ennemi ne sache jamais qu'il était là. »

Malgré sa fidélité envers l'armée, il décida de se retirer et de consacrer tout son temps à cette confrérie de moines qui était devenue pour lui une véritable famille.

## Description physique
**Age :** 89 ans
**Taille :** 1m31
**Poids :** 75kg
**Yeux :** Brun foncé
**Peau :** Brun clair
**Cheveux :** Chauve
**Autre :** 