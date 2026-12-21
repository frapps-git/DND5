---
type: personnage
player: Martin
class: Druide
level: 2
species: Drow
background: Hanté
languages: Commun, Elfique, Druidique, Abyssale, Sylvestre
str: 14
dex: 10
con: 15
inte: 13
wis: 17
cha: 16
ac: 9
max_hp: 10
hp: 10
hit_dice: d8
speed: 9
saves:
  - Sagesse
  - Intelligence
skills:
  - Dressage
  - Perception
  - Survie

expertise:

groupe: Groupe 2
alignement: Chaotique mauvais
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
[[Armes|Cimeterre]], 1d6 tranchant, Finesse, légère, guerre

## Maîtrises
Maitrise : 
Armures légères, intermédiaires, boucliers (pas en métal)
gourdin, dague, fléchette, javeline,massue,bâton, cimeterre,serpe, fronde, lance, rapières, épée courtes, arbalètes de poing

## Capacités et traits
Vision dans le noir : 36m
 
Sensibilité au soleil : désavantage jet d'attaque et perception basés sur la vue
 
Ascendance féerique : Avantage jet de sauvegarde contre l'effet charmé et pas contraint a dormir par la magie
 
Transe : les elfes passent 4h dans un état de méditation pour un repos long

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
- [ ] [[Sorts/Amitie-avec-les-animaux|Amitie-avec-les-animaux]]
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
1 Pièces d'argent
Dague (finesse légère lancer)
cimeterre (finesse légère)
bouclier en bois +2 CA
outils herboriste
armure cuir
Sac a dos,sac de couchage, une gamelle, une boite a amadou, 10 torches, 10 jours, de rations, une outre, 15m de corde en chanvre
focaliseur druidique
Des vêtements communs
Le drapeau d'un navire perdu en mer.


## Personnalité

| Aspect     | Détail                                                                                                  |
| ---------- | ------------------------------------------------------------------------------------------------------- |
| **Traits** | Je n'ai aucune confiance dans les êtres divins.                                                         |
| **Idéal**  | Un obscur appel me donne le droit d'outrepasser les lois (Chaotique).                                   |
| **Lien**   | Je consigne mes pensées et découvertes dans un journal. Ce journal est mon héritage.                    |
| **Défaut** | Je m'attend toujours au pire de la part des gens.                                                       |

## Alliés et organisations

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre créativité artistique. Vous êtes incapable de créer de la musique et de chanter.

Événement effroyable :
Vous avez ouvert un livre sans âge, et vu une chose qu'un esprit sain ne devrait pas voir. Vous avez brûlé le livre, mais ses mots et ses images se sont incrustés dans votre esprit.

## Description physique
**Age :** 
**Taille :** 
**Poids :** 
**Yeux :** 
**Peau :** 
**Cheveux :** 
**Autre :** 