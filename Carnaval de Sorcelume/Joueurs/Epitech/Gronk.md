---
type: personnage
player: Brice
class: Barbare
level: 2
species: Demi Orc
background: Sauvageon
languages: Nain, Commun, Orc
str: 17
dex: 14
con: 16
inte: 8
wis: 13
cha: 13
ac: 15
max_hp: "22"
hp: 1
hit_dice: d12
speed: 9
saves:
  - Force
  - Constitution
skills:
  - Athlétisme
  - Dressage
  - Perception
  - Survie
  - Intimidation
expertise:
  - 
groupe: Epitech
alignement: Chaotique Neutre
---
# Gronk le chanceux

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[gronk-firecamp.png]]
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

[[Armes|Bâton]] - polyvalente (1d8), courant
[[Armes|Javeline]] - Lancer(6m/18m), courant
[[Armes|Hache a deux mains]] - Lourde, guerre
[[Armes|Lance]] - Lancer, polyvalent (1d8)

## Maîtrises
Armures légères, armures intermédiaires, boucliers
Armes courantes, armes de guerre
Instrument Musique

## Capacités et traits
Rages consommés :
<input type="checkbox"> <input type="checkbox"> 

La marque de Gruumsh

Vision dans le noir - 18m

Endurance implacable - Par long repos, tombe a 1 pt de vie au lieu de 0

Attaques sauvages - Relance un dé de dégats sur coup critique

Rage - AB, Si pas d'armures lourde: avantage jet de force

Degats +2 au corps a corps avec une arme qui utilise la force

Resistance dégates contondants, perforants, tranchants pendant 1 minute

Defense sans armure - 10 + dex + Const

Chasseur de prime

Attaque téméraire - Avantage aux jets d'attaques utilisant la force, les adversaires ont un avantage pour te toucher

Sens du danger - Avantage aux jets de sauvegarde de Dextérité contre les effets que vous pouvez voir, comme les pièges ou les sorts. Pour bénéficier de cet effet vous ne devez pas être aveuglé, assourdi ou incapable d'agir.

## Équipement

10 Pièces d'or
Hache a 2 mains
2 hachette ou arme courante
4 Javelines
Baton
Pièges à machoir
Trophée d'animal tué
Vetement de voyage
Comprend un sac à dos
1 sac de couchage
1 gamelle
1 boite d'allume-feu
10 torches
10 jours de rations
1 gourde d'eau 
15 mètres de corde de chanvre attachée sur son côté.
Chaussette magique qui donne un charbon par jour


## Personnalité

| Aspect     | Détail                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------       |
| **Traits** | Je me sens bien plus dans mon élément entouré d'animaux que de personnes.                                     |
| **Idéal**  | Puissance. Les plus forts sont destinés à gouverner (Mauvais).                                                |
| **Lien**   | Je suis le dernier des membres de ma tribu, et il me revient de faire entrer leur nom dans la légende.        |
| **Défaut** | La violence est ma réponse à presque tous les défis.                                                          |

## Alliés et organisations
![[Capture d'écran 2026-07-03 184524.png]]
Clan Grakhar — Tribu d'origine (disparue)
Le Clan Grakhar vivait en lisière de forêt, loin de toute civilisation. Une tribu de chasseurs rudes et fiers, dont le symbole représentait la force et les griffes de la bête. Gronk en porte le tatouage sur l'épaule gauche et le sceau autour du cou. Le clan a été massacré lors d'une attaque alors que Gronk était parti chasser. Il est le seul survivant connu. Le Clan Grakhar n'existe plus que sur la peau de Gronk.
 
Parpping — Nain, ami de route
Le premier Nain que Gronk ait jamais croisé, rencontré en errant après le massacre. Parpping lui a offert de l'alcool. C'était suffisant. Gronk le considère comme son ami sans se poser plus de questions. Cette rencontre lui a laissé une impression durable — depuis, il respecte tous les Nains instinctivement. Parpping est probablement la seule personne au monde en qui Gronk a une confiance totale. Et le seul qui peut s'en tirer avec une remarque sur le caillou. Probablement.

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à vous habiller, vous manquez cruellement de style.

Il parle peu, réfléchit encore moins, et son visage n'exprime presque rien — sauf quand il se bat, là il est enfin à sa place.
La force est la seule chose qui compte vraiment. Pas les beaux discours, pas les grands plans, pas les titres de noblesse. Celui qui frappe le plus fort a raison, le reste c'est du vent.
La force est la seule chose qui compte vraiment. Pas les beaux discours, pas les grands plans, pas les titres de noblesse. Celui qui frappe le plus fort a raison, le reste c'est du vent.
Il supporte pas les gens qui se donnent des grands airs, Ça l'énerve sans qu'il sache vraiment pourquoi.
Il fonce dans le tas sans réfléchir.
il ne frappe jamais dans le dos, parce que regarder l'adversaire dans les yeux c'est la seule façon pour lui de savoir s'il est vraiment plus fort.

Gronk est né dans une petite tribu de Demi-Orcs vivant en lisière de forêt, loin de toute civilisation. Une vie simple, rude, mais la sienne. Il n'a jamais été le plus malin de la tribu — tout le monde le savait, personne ne le lui reprochait. Ce qu'il savait faire, c'était chasser, frapper fort, et rentrer avec de quoi nourrir les siens. Et se battre. Gronk adore se battre. Pas par cruauté, pas par colère — juste parce que c'est le seul moment où tout devient simple et clair dans sa tête.
 
Un jour comme les autres, il part seul à la chasse. Il s'enfonce loin dans la forêt, comme toujours. Il rentre le soir avec une bête sur l'épaule.
Il ne reste plus rien.
 
Cendres, silence, et des traces de bottes qu'il ne reconnaît pas. Gronk ne comprend pas vraiment ce qui s'est passé. Il ne comprend pas non plus pourquoi ses pieds refusent de partir pendant trois jours. Il ramasse un petit caillou dans les ruines du campement, sans trop savoir pourquoi, et le noue autour de son cou.
 
Depuis, il marche. Pas vraiment pour venger les siens — la vengeance c'est un concept trop compliqué pour Gronk. Il marche parce qu'il ne sait pas quoi faire d'autre, et parce qu'au fond de lui brûle une question qu'il ne saurait pas formuler : est-ce qu'il existe quelqu'un de plus fort que lui ? Il cherche la réponse à chaque combat, provoque des adversaires deux fois plus grands que lui, et repart à chaque fois déçu ou à moitié mort — souvent les deux.
 
Il se retrouve mêlé à des aventures par hasard, survit à des situations où n'importe qui d'autre serait mort, et continue d'avancer avec ce regard vide et ce caillou autour du cou.
Certains appellent ça de la chance. Gronk appelle pas ça du tout. Il sait pas encore comment on appelle ça.

Traits distinctifs :
Petites défenses qui dépassent légèrement des lèvres inférieures
Un tatouage tribal sur l'épaule gauche (symbole de sa tribu disparue)
Un regard vide et légèrement perdu, comme s'il réfléchissait à quelque chose mais qu'il avait oublié quoi
Quelques cicatrices mal soignés.
 
Tenue : Des peaux de bêtes mal tannées, une ceinture faite de dents d'animaux tués, et sa hache à deux mains portée dans le dos comme si c'était rien. Autour du cou, une lanière de cuir avec un petit caillou — symbole de sa tribu, mais attention aucune personne ne peut le toucher.
Background

## Description physique
**Age :** 25 ans
**Taille :** 2m15
**Poids :** 130 kg
**Yeux :** Jaune / Ambrés
**Peau :** Gris-vert olive
**Cheveux :** Noirs