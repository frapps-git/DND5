---
type: personnage
player: Elena
class: Guerrier
level: 4
species: Elfe Sylvestre
background: Héros du peuple
languages: Nain, Commun, Elfique, Halfelin
str: 10
dex: 17
con: 14
inte: 10
wis: 13
cha: 8
ac: 14
max_hp: 34
hp: 34
hit_dice: d10
speed: 10.5
saves:
  - Force
  - Constitution
skills:
  - Acrobaties
  - Histoire
  - Dressage
  - Survie
  - Perception
expertise:
  - 
groupe: Table n°1
alignement: Neutre bon
---
# Nihal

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

[[Armes|Arc long ]]- 1d8 perforant, guerre, Munitions (portée 45 m/180 m), lourde, à deux mains
[[Armes|Épée à deux mains ]]- 2d6 tranchant, guerre, Lourde, à deux mains

## Maîtrises
Armures : toutes les armures, boucliers 
Armes : armes courantes, armes de guerre
Elfe - Maîtrise des épées (longues et courtes) et des arcs (longs et courts)

## Capacités et traits
- Vision dans le noir
- Ascendance féerique
- Transe
- Cachette naturelle
- Second souffle
- fougue : action supplémentaire
- Critique amélioré : critique sur 19 ou 20
- Archerie +2 attaque a distance
- Archer acranique
Une fois par tour, lorsque vous décochez une flèche d'un arc court ou d'un arc long dans le cadre de l'action Attaquer, vous pouvez appliquer une de vos options de Tir arcanique à cette flèche. Vous décidez d'utiliser l'option lorsque la flèche touche une créature, sauf si l'option n'implique pas un jet d'attaque. Vous avez deux utilisations de cette capacité, et vous récupérez toutes les utilisations dépensées lorsque vous terminez un repos court ou long.

- Flèche agrippante. 
Quand cette flèche rencontre sa cible, une magie d'invocation crée des ronces épineuses qui s'enroulent autour de la cible. La créature touchée par la flèche subit 2d6 dégâts de poison supplémentaires, sa vitesse est réduite de 3 mètres, et elle subit 2d6 dégâts tranchants la première fois de chaque tour si elle se déplace de 30 cm ou plus sans se téléporter. La cible ou toute autre créature qui peut l'atteindre peut utiliser son action pour essayer d'enlever les ronces, ce qui nécessite un jet de Force (Athlétisme) réussi contre le DD du jet de sauvegarde de votre Tir arcanique. Sinon, les ronces perdurent pendant 1 minute ou jusqu'à ce que vous utilisiez cette option de nouveau. Les dégâts de poison et tranchants augmentent à 4d6 lorsque vous atteignez le niveau 18 dans cette classe.

- Flèche chercheuse. 
Utilisant une magie divinatoire, vous donnez à votre flèche la possibilité de chercher une cible. Lorsque vous utilisez cette option, vous ne lancez pas de jet d'attaque pour l'attaque. Au lieu de cela, choisissez une créature que vous avez vue au cours la dernière minute écoulée. La flèche vole vers cette créature, contourne les angles si nécessaire, et ignore les abris partiels (50 %) ou importants (75 %). Si la cible est à portée de l'arme et qu'il y a un chemin assez large pour que la flèche l'atteigne, la cible doit faire un jet de sauvegarde de Dextérité. Sinon, la flèche disparaît une fois qu'elle a atteint sa portée. En cas d'échec au jet de sauvegarde, la cible subit les dégâts normaux de la flèche, plus 1d6 dégâts de force supplémentaires, et vous apprenez l'emplacement actuel de la cible. En cas de réussite, la cible ne prend que la moitié de ces dégâts et vous n'apprenez pas son emplacement. Les dégâts de la force augmentent à 2d6 lorsque vous atteignez le niveau 18 dans cette classe.


- Parle avec les animaux

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().inte - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().inte - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Sorts/Prestidigitation|Prestidigitation]]

## Équipement

- 120 Pièces d'or
- Armure de cuir
- Arc long
- 20 flèches
- Epée à deux mains
- Sac à dos
- Sac de couchage
- Gamelle
- Boite à amadou
- 10 torches
- 10 jours de rations
- Outre
- Corde de chanvre, 15m
- Pelle
- Pot en fer
- Vêtements ordinaires
- Sacoche


## Personnalité

| Aspect     | Détail                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------       |
| **Traits** |                                    |
| **Idéal**  |                                                 |
| **Lien**   |         |
| **Défaut** |                                                           |

## Alliés et organisations

## Historique du personnage

Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à écrire de manière lisible. Il faut lancer le sort compréhension des langues pour le déchiffrer.

Votre famille vivait dans le village prospère d'Arbrefoudre, à l'est de la cité de Padhiver et en lisière du bois de Padhiver. Quand le Mont Chaudenow est entré en éruption, il y a trente ans, vos parents ont fui les lieux. Votre famille erra ensuite de village en village de la région pour gagner sa croûte comme elle le pouvait.
Votre historique à grandement façonné votre personnage. Vous avez appris les langues de diverses cultures. Votre maitrise des compétences Dressage et Survie reflète aussi votre parcours dans le monde naturel, à côtoyer la faune.
Vous avez passé ces dernières années à Padhiver dans les chantiers navals des quais affairés. A vos yeux et à ceux de votre entourage, il est pourtant clair que votre destin est ailleurs. Vous avez naguère tenu tête à un capitaine de navire violent, suscitant l'admiration des autres débardeurs. Un jour, vous vous accomplirez, vous serez une légende.

## Description physique
**Age :** 119 ans
**Taille :** 1m65
**Poids :** 60kg
**Yeux :** Yeux violets (voit bien dans le soleil)
**Peau :** 
**Cheveux :** bleus
**Autre :** 
- Tatouage du dos - ailes de dragons
- Manque une oreille (tah Van Gogh)
- 1 épée que j'ai forgée moi même