---
type: personnage
player: Simon
class: Magicien
level: 4
species: Haut-elfe
background: Sage
languages: Nain, Commun, Elfique, Céleste, Draconique
str: 10
dex: 15
con: 14
inte: 16
wis: 14
cha: 8
ac: 12
max_hp: 20
hp: 20
hit_dice: d6
speed: 9
saves:
  - Intelligence
  - Sagesse
skills:
  - Arcane
  - Histoire
  - Investigation
  - Intuition
  - Perception
expertise:
  - 
groupe: Table n°1
alignement: Neutre bon
---
# Elendil de Tyr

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

[[Armes|Épée courte]] - 1d6 perforant, guerre, Finesse, légère
[[Armes|Dague]]- 1d4 perforant, courant, Finesse, légère, lancer (portée 6 m/18 m)

## Maîtrises
Armures : aucune 
Armes : dague, fléchettes, fronde, bâton, arbalète légère
Elfe - Maîtrise des épées (longues et courtes) et des arcs (longs et courts)

## Capacités et traits
Ecole de l'évocation
- Restauration magique
- Vision dans le noir 
- Ascendance féerique
- Transe
- Sort mineur

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().inte - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().inte - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Sorts/Prestidigitation|Prestidigitation]]
- [[Main du mage]]
- [[Sorts/Poigne-electrique|Poigne-electrique]]
- [[Sorts/Rayon-de-givre|Rayon-de-givre]]
- [[Sorts/Reparation|Reparation]]

**Niveau 1**
<input type="checkbox"> <input type="checkbox"> <input type="checkbox"> <input type="checkbox"> 
- [ ] [[Sorts/Armure-de-mage|Armure-de-mage]]
- [ ] [[Sorts/Bouclier|Bouclier]]
- [ ] [[Sorts/Comprehension-des-langues|Comprehension-des-langues]] (rituel)
- [ ] [[Sorts/Detection-de-la-magie|Detection-de-la-magie]] (rituel)
- [ ] [[Sorts/Projectile-magique|Projectile-magique]]
- [ ] [[Sorts/Protection-contre-le-mal-et-le-bien|Protection-contre-le-mal-et-le-bien]]
- [ ] [[Sorts/Rayon-empoisonne|Rayon-empoisonne]]
- [ ] [[Sorts/Sommeil|Sommeil]]
- [ ] [[Sorts/Vague-tonnante|Vague-tonnante]]

**Niveau 2**
<input type="checkbox"> <input type="checkbox"> <input type="checkbox"> 
- [ ] [[Sorts/Foulee-brumeuse|Foulee-brumeuse]]
- [ ] [[Sorts/Fracassement|Fracassement]]
- [ ] [[Sorts/Immobilisation-de-personne|Immobilisation-de-personne]]
- [ ] [[Sorts/Invisibilite|Invisibilite]]
- [ ] [[Sorts/Sphere-de-feu|Sphere-de-feu]]

### Sorts :
Nombre de Sorts préparés :  `= floor((this.inte - 10) / 2)+floor(this.level / 2)`

## Équipement

- 172 Pièces d'or
- 5 Pièces d'argent
- Trésor de dragon
- Epée courte
- Sacoche à composants
- Grimoire
- Sac à dos
- Ouvrage savant
- 2 bouteilles d'encre
- Porte-plume
- 10 feuilles de parchemin
- Petit sac de sable
- Petit couteau
- Lettre d'un collègue défunt posant une question à laquelle vous n'avez pas encore su répondre
- Vêtements ordinaire
- Sacoche
- Outil de cartographe
- Botte elfique (discrétion)
- Corne d'alicorne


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
Vous avez perdu votre capacité à sourire.

Vos parents qui avaient identifié vos talents magiques dés le début de votre longue existence elfique, ont fait en sorte qu'un affable magicien de la cité de Padhiver vous accueille comme disciple. Élève brillantissime, vous avez forgé des liens d'amitié, parfois de rivalité, avec d'autres apprentis. Vous  avez toujours eu le don de manipuler les forces énergétiques les plus spectaculaires, concernant vos études sur l'école d'évocation.
Votre historique a grandement façonné votre personnage. L'un de vos collègues était sur la piste de mystères qui vous fascinaient. Votre maitrise des compétences Arcanes et Histoire reflètent également votre parcours d'étude de la nature magique et des grands mages du passé. 
Une fois votre apprentissage validé, vous avez perdu le contact avec vos camarades, pour vous consacré à vos recherches. Vous avezrécemment reçu la lettre d'un collègue qui vous a donné une piste vers la source d'un savoir perdu. Peu de temps après avoir reçu cette missive, vous avez appris la terrible nouvelle : votre ami est mort dans des circonstances mystérieuses.

- un peu hautain, mais pas méchant
- Discret, bougon, va s'ouvrir
- Passionné de magie

## Description physique
**Age :** 
**Taille :** 1m95
**Poids :** 70kg
**Yeux :** 
**Peau :** 
**Cheveux :** 
**Autre :** Marque de brûlure sur le bras, à cause d'un sort non maîtrise