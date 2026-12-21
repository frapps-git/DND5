---
type: personnage
player: Nicolas
class: Occultiste
level: 2
species: Drow
background: Noble
languages: Commun, Elfique, Infernal
str: 9
dex: 14
con: 14
inte: 7
wis: 12
cha: 16
ac: 14
max_hp: 17
hp: 6
hit_dice: d8
speed: 9
saves:
  - Sagesse
  - Charisme
skills:
  - Arcane
  - Histoire
  - Religion
  - Perception
  - Persuasion
expertise:
  - 
groupe: Epitech
alignement: Loyal bon
---
# Bruno Boulon, seigneur de l'Aile Noire

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[Pasted image 20261221110151.png]]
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

[[Armes|Epée courte]] - Finesse, légère
[[Armes|Dague]] - Finesse, légère, lancer (6/18m)

## Maîtrises
1 Type de jeu
Armures légères
Armes courantes

## Capacités et traits
Apanage de la noblesse - Les gens sont enclins à penser le meilleur de vous, vous êtes le bienvenu dans la haute société, les gens supposent que vous avez le droit d'être là où vous êtes
Vous obtenez une audience avec un noble local si vous avez besoin

Vision dans le noir - 36m

Ascendance féérique - Avantage JS contre les effets charme, la magie ne peut pas vous endormir

Transe - Les elfes n'ont pas besoin de dormir, ils méditent profondément 4h par jour (équivalent repos long)

Sensibilité au soleil - Desavantage aux jets d'attaques et Perception basé sur la vue quand vous êtes exposé au soleil

Patron d'outremonde - Archifée

Présence féerique - Projter la présence des fées (A) Toute créature dans un cube de 3m autour de vous JS de sag, sinon charmé ou effrayé selon votre choix a chaque repos court

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Lumieres-dansantes]] (A,V,S,M,Concentration)
- [[Decharge-occulte]] (A,V,S)
- [[Illusion-mineure]] (A,S,M)

**Niveau 1**
<input type="checkbox">
- [ ] [[Represailles-infernales]] (RA,V,S)
- [ ] [[Tentacules-de-Hadar]] (A,V,S)

### Sorts :
Nombre de Sorts préparés :  `= floor((this.cha - 10) / 2)+floor(this.cha / 2)`

## Équipement

25 Pièces d'or
Epee courte
Focaliseur arcanique
Armure de cuir
Deux dagues
Vêtement fin
1 chevalière
1 lettre de noblesse
1 coffre
2 étuis à cartes ou parchemins
des vêtements fins
1 bouteille d'encre
1 plume d'écriture
1 lampe
2 flasques d'huile
5 feuilles de papier
1 flacon de parfum
de la cire à cacheter 
du savon


## Personnalité

| Aspect     | Détail                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------       |
| **Traits** | Sang froid / Rien ne peut ébranler mon optimisme désabusé, blasé de sa situation avec le démon                |
| **Idéal**  | La vérité ne doit jamais être dissimulé                                                                       |
| **Lien**   | Je veux détruire le pacte qui lie le démon à ma famille                                                       |
| **Défaut** | Je suis obsédé par le fait de détruire ce pacte                                                               |

## Alliés et organisations

## Historique du personnage

Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans. Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à écrire de manière lisible. Il faut lancer le sort compréhension des langues pour le déchiffrer. De plus, vous êtes affublé d'une seconde malédiction : tu ne peux pas ouvrir une porte sans y frapper auparavant.

La Maison Valemyr est une ancienne famille noble elfique, respectée pour sa richesse, son influence et son savoir.
 
Pendant des siècles, ses membres ont prospéré alors que d'autres lignées disparaissaient. Les Valemyr attribuaient cette réussite à leur intelligence et à leur sens politique.
 
La vérité était différente.
 
Il y a plusieurs centaines d'années, un ancêtre conclut un marché avec une puissante entité infernale. En échange de protection et de prospérité, la famille accepta qu'à chaque génération un héritier porte une partie du pacte.
 
Le contrat fut dissimulé, oublié par la plupart des membres de la famille.
 
Jusqu'à toi.
 
À l'âge adulte, des phénomènes étranges commencèrent à apparaître :
 
rêves d'une bibliothèque infinie remplie de contrats ;
voix murmurant ton nom ;
pouvoirs surgissant lors de situations de stress ;
symbole brûlant parfois sur ta peau.
 
Tes parents connaissent l'existence du pacte mais refusent d'en parler.
 
Tu as quitté le domaine familial pour comprendre la vérité et découvrir s'il est possible de rompre la dette qui pèse sur ta lignée.
 
Noble éduqué + humour noir + arrogance légère + refus d'être victime du pacte.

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