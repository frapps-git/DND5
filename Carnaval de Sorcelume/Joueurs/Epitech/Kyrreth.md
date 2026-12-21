---
type: personnage
player: Ugo
class: Paladin
level: 2
species: Drakéide de foudre
background: Noble chevalier
languages: Commun, Céleste, Draconique, Infernal
str: 17
dex: 7
con: 12
inte: 10
wis: 9
cha: 13
ac: 16
max_hp: 14
hp: 4
hit_dice: d10
speed: 9
saves:
  - Sagesse
  - Charisme
skills:
  - Persuasion
  - Intimidation
  - Perspicacité
  - Histoire
expertise:
  - 
groupe: Epitech
alignement: Neutre Bon
---
# Kyrreth

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*

![[Pasted image 20261205142119.png]]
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
- **Dés de vie :** `= this.hit_dice`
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

[[Armes|Epee longue]] - polyvalent (1d10)
[[Armes|Fouet]]- Finesse, allonge (+1.5m)
[[Armes|Dague]] - Finesse, légère, lancer (6/18m)
[[Armes|Souffle]] - action DD 8 + Mod Const + Maitrise 2d6 dégâts

## Maîtrises

Un type de jeu
Toutes les armures, boucliers
Armes courantes, armes de guerre

## Capacités et traits

Capacité Domestiques - 3 domestiques fidèles à votre famille, peuvent effectuer des tâches banales, mais ne se mettent pas en danger

Ascendance draconique - Bleu foudre - Js de Dex au souffle, ligne de 1,5mx9

Resistance dégats de foudre

Sens divin - Action, Connaissez l'emplacement de toutes créatures céleste, fiélon, mort vivant dans un rayon de 18m et le nombre. Vous détectez aussi la présence d'un lieu ou d'un objet profané
1+ Mod Charisme par repos long

Impositon des mains - Une réserve de point de vie Niv Paladdin x5, peut guérir une maladie ou neutraliser un poison, 1 pv par poison/maladie
Pas d'effet sur mort vivant et artificiels

Désavantage Discrétion

Spécialité - Officier

Châtiment divin

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Prestidigitation]]
- [[Main du mage]]
- [[Poigne-electrique]]
- [[Rayon-de-givre]]
- Réparation

**Niveau 1**
<input type="checkbox"> <input type="checkbox"> 
- [ ] [[Soins]]
- [ ] [[Chatiment-de-courroux]]

### Sorts :
Nombre de Sorts préparés :  `= floor((this.cha - 10) / 2)+floor(this.cha / 2)`


## Équipement

Vetements fins
1 epee longue
1 fouet
1 dague
1 chevalière
1 lettre de noblesse
1 cotte de maille
1 Symbole sacré
1 sac à dos
1 sac de couchage
1 gamelle
1 boite d'allume-feu
10 torches
10 jours de rations 
1 gourde d'eau
15 mètres de corde de chanvre 

## Personnalité

| Aspect     | Détail                                                                                                  |
| ---------- | ------------------------------------------------------------------------------------------------------- |
| **Traits** | Je peux faire baisser le regard d'un chien des enfers sans broncher.                                    |
| **Idéal**  | Je peux faire baisser le regard d'un chien des enfers sans broncher.                                    |
| **Lien**   | Je n'oublierai jamais la défaite écrasante que mon clan a subie ni les ennemis qui nous l'ont infligée. |
| **Défaut** | Je préfère manger mon armure plutôt qu'admettre que je me suis trompé.                                  |

## Alliés et organisations
![[Pasted image 20261205143347.png]]

Le clan n'existe plus que dans la mémoire de Kyrreth et sur la marque brûlée de son épaule gauche. Il n'a pas d'alliés formels — il voyage seul, se méfie de tout pacte, et n'accorde sa confiance qu'à ceux qui l'ont mérité par leurs actes. Le symbole du clan — une griffe de dragon serrant un éclair entourée de runes draconiques — reste son seul étendard.

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à garder un secret.

Kyrreth Vhalzeryn est le dernier survivant loyal du Clan Vhalzeryn, un clan draconique régi par une loi stricte et un serment de foudre. Des anciens et guerriers du clan ont trahi les leurs en concluant un pacte avec une puissance extérieure pour survivre, livrant les membres loyaux à leurs ennemis. Kyrreth a survécu seul. Depuis, il chasse les traîtres un par un. Il croit en la justice absolue — non par fanatisme, mais parce qu'il a vu ce que le compromis produit. Il porte sur l'épaule gauche la marque brûlée du Clan Vhalzeryn : une griffe de dragon serrant un éclair.

## Description physique
**Age :** 28 ans
**Taille :** 1m95
**Poids :** 130 kg
**Yeux :** Storm white
**Peau :** Obsidian blue
**Cheveux :** aucun

Marque du clan : Épaule gauche — griffe de dragon serrant un éclair, entourée de runes draconiques. Cicatrice brûlée dans les écailles, légèrement luminescente.
Titre complet : Kyrreth Vhalzeryn — Dernier Juge de l'Orage
Note du joueur : Kyrreth est incapable de pardonner, même les petites fautes. Il dira toujours ce qu'il pense, ce qu'il sait, ce qu'il juge — qu'on le lui demande ou non. C'est sa force et sa malédiction.