---
type: personnage
player: Fanny
class: Moine
level: 3
species: Hiboulin
background: Sauvageonne
languages: Hiboulin, Commun
str: 12
dex: 15
con: 15
inte: 11
wis: 13
cha: 8
ac: 13
max_hp: 20
hp: 12
hit_dice: d8
speed: 15
saves:
  - Force
  - Dextérité
skills:
  - Acrobaties
  - Athlétisme
  - Perspicacité
  - Survie
expertise:
  - 
groupe: Groupe 2
alignement: Neutre bon
---
# Galathé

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

Coup de poing 
[[Armes|Bâton]] - 1d6 contondant, Polyalente (1d8)
## Maîtrises
Hiboulin :
- Vision dans le noir
- Perception de la magie
- Vol agile
- Plumage silencieux.


Moine :
- Défense sans armure
- Arts martiaux
- Déplacement sans armure
- Tradition monastique, Parade de projectiles
- Défense patiente
- Déluge de coups
- Déplacement aérien
- Déplacement sans armure
- Parade de projectiles
 
Moine de la voie des 4 éléments
- Harmonisation élémentaire
- Poing de l'air comprimé
 

## Capacités et traits
ki :
<input type="checkbox"> <input type="checkbox"> <input type="checkbox"> 
Origine : trappeur
Capacité : Éternel vagabond
Vous avez une excellente mémoire en ce qui concerne les cartes et la géographie, et vous pouvez toujours vous rappeler de la configuration générale d'un terrain, d'une agglomération ou d'autres agencements autour de vous. De plus, vous pouvez trouver de la nourriture et de l'eau fraîche pour vous même et jusqu'à 5 autres personnes chaque jour, à condition que la terre offre des baies, du petit gibier, de l'eau, etc.
 
Défense patiente :Vous pouvez dépenser 1 point ki pour utiliser l'action Esquiver via une action bonus au cours de votre tour.
 
Déluge de coups: Immédiatement après avoir utilisé une action Attaquer au cours de votre tour, vous pouvez dépenser 1 point ki pour effectuer deux attaques à mains nues via une action bonus.
 
Déplacement aérien: Vous pouvez dépenser 1 point ki pour utiliser l'action Se Désengager ou l'action Foncer via une action bonus au cours de votre tour, de plus votre distance de saut est doublée pour le tour.
 
Parade de projectiles: réaction pour dévier ou attraper les projectiles lorsque vous êtes touché lors d'une attaque à distance avec une arme. Lorsque vous choisissez d'utiliser la parade de projectiles, les dégâts que vous subissez de l'attaque sont réduits de 1d10 + votre modificateur de Dextérité + votre niveau de moine. Si vous réduisez les dégâts à 0, vous pouvez attraper le projectile s'il est suffisamment petit pour que vous puissiez le tenir à une main et si bien sûr vous avez une main de libre. Si vous attrapez le projectile de cette façon, vous pouvez dépenser 1 point ki pour effectuer une attaque à distance avec cette arme ou cette munition (portée 6/18 mètres) ; cette attaque fait partie de votre réaction. Vous effectuez cette attaque avec votre bonus de maîtrise, que vous maîtrisiez ou non l'arme en question, et le projectile compte comme une arme de moine pour cette attaque.
 
Poing de l'air. Vous pouvez créer un souffle d'air compact qui frappe tel un gigantesque poing. Par une action, vous pouvez dépenser 2 points ki et choisir une créature dans les 9 mètres autour de vous. Cette créature doit effectuer un jet de sauvegarde de Force. Si elle l'échoue, la créature subit 3d10 dégâts contondants, ainsi que 1d10 dégâts contondants pour chaque point ki supplémentaire que vous dépensez, et vous pouvez repousser la créature sur 6 mètres et la jeter à terre. Si elle réussit son jet de sauvegarde, la créature ne subit que la moitié des dégâts, et n'est ni repoussée ni mise à terre.

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Prestidigitation]]

## Équipement

- un bâton
- 10 fléchettes
- Le reçu d'un dépôt de banque dans une ville lointaine
- Sac a dos
- Sac de couchage
- Violon
- gamelle
- Boite à amadou
- 10 torches
- 10 jours de rations
- une outre
- 15m de corde de chanvre
 - un piège à mâchoires
- un trophée d'animal que vous avez tué
- des vêtements de voyage
- billets
- sac de truffes
- ailes de papillons de sorcelume
- boule à facette


## Personnalité

| Aspect     | Détail                                                                                                                          |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **Traits** | Je ramasse toujours ce qui traîne, jouant distraitement avec, et parfois les cassant accidentellement.                          |
| **Idéal**  | Honneur. Si je me déshonore, je déshonore l'ensemble de ma tribu (Loyal).                                                       |
| **Lien**   | Ma famille, mon clan ou ma tribu sont les choses les plus importantes dans ma vie, même lorsqu'ils sont loin de moi.            |
| **Défaut** | Je me rappelle de toutes les injures que j'ai reçues, et nourris une haine silencieuse envers tous ceux qui m'ont fait du tort. |

## Alliés et organisations

## Historique du personnage

Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre sens de l'orientation, et depuis il t'es impossible d'ouvrir une porte sans toquer.

Originaire d’une île appelée port du temps où se trouve un monastère owlin qui a pour but de protéger les secrets des arts martiaux anciens des hommes oiseaux. 
A l’occasion de ses 120 ans elle est partie en expédition avec son père (rite de passage à l’âge adulte) 
Un jour durant cette expédition elle et son père ont été frappés par une tempête et des bandits ont profité de l’occasion pour les attaquer, souhaitant leur dérober force et leurs techniques secrètes. 
A son réveil Galathé était seule et a retrouvé l’apparence d’une enfant. Vulnérable et n’ayant aucune idée d’où elle était, elle est partie à la recherche des bandits à l’origine de l’attaque dans l’espoir de retrouver son apparence et peut-être son père. 
 
Aime : le thé 
Déteste : les brutes

## Description physique
**Age :** 21 ans
**Taille :** 1m40
**Poids :** 27 kg
**Yeux :** marrons
**Peau :** Plumes
**Cheveux :** Blanches et marrons
**Autre :** 