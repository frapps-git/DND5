---
type: personnage
player: Remi
class: Clerc
level: 4
species: Nain des collines
background: Soldat
languages: Nain, Commun, Elfique, Gobelin
str: 14
dex: 8
con: 15
inte: 10
wis: 18
cha: 12
ac: 18
max_hp: 33
hp: 25
hit_dice: d8
speed: 7.5
saves:
  - Charisme
  - Sagesse
skills:
  - Athlétisme
  - Religion
  - Médecine
  - Intimidation
expertise:
  - 
groupe: Table n°1
alignement: Loyal bon
---
# Edwin de Togr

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

[[Armes|Hachette]] - 1d6 tranchant, courant, Légère, lancer (portée 6 m/18 m)
[[Armes|Masse d'armes]] - 1d6 contondant, courant

## Maîtrises
Armures : armures légères et intermédiaires, boucliers 
Armes : armes courantes

## Capacités et traits

- Vision dans le noir

- Résistance naine : résistance dégâts de poisons

- Connaissance de la pierre : avantages sur les tests d'histoire liés à la maçonnerie

- Ténacité naine : Votre maximum de points de vie augmente de 1 à chaque niveau.

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Sorts/Lumiere|Lumiere]]
- [[Sorts/Flamme-sacree|Flamme-sacree]]
- [[Sorts/Thaumaturgie|Thaumaturgie]]
- [[Sorts/Resistance|Resistance]]

**Niveau 1**
<input type="checkbox"> <input type="checkbox"> <input type="checkbox"> <input type="checkbox"> 
- [ ] [[Sorts/Benediction|Benediction]]
- [ ] [[Sorts/Bouclier-de-la-foi|Bouclier-de-la-foi]]
- [ ] [[Sorts/Detection-de-la-magie|Detection-de-la-magie]] (rituel)
- [ ] [[Sorts/Injonction|Injonction]]
- [ ] [[Sorts/Mot-de-guerison|Mot-de-guerison]]
- [ ] [[Sorts/Protection-contre-le-mal-et-le-bien|Protection-contre-le-mal-et-le-bien]]
- [ ] [[Sorts/Rayon-tracant|Rayon-tracant]]
- [ ] [[Sorts/Sanctuaire|Sanctuaire]]
- [ ] [[Sorts/Soins|Soins]]

**Niveau 2**
<input type="checkbox"> <input type="checkbox"> <input type="checkbox"> 
- [ ] [[Sorts/Arme-spirituelle|Arme-spirituelle]]
- [ ] [[Sorts/Immobilisation-de-personne|Immobilisation-de-personne]]
- [ ] [[Sorts/Restauration-partielle|Restauration-partielle]]

### Sorts :
Nombre de Sorts préparés :  `= floor((this.wis - 10) / 2)+floor(this.level / 2)`

## Équipement

- 172 Pièces d'or
- 5 Pièces d'argent
- Cotte de maille (désavantage sur jet de discrétion)
- Bouclier
- Masse d'armes
- Hachette
- Symbole sacré
- Sac à dos
- Sac de couchage
- Gamelle
- Boite à amadou
- 9 torches
- 10 jours de rations
- Outre
- Corde en chanvre (15m)
- Insigne militaire
- Lame brisée d'un ennemi vaincu (trophée)
- dés en os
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
Vous avez perdu la capacité a garder un secret.

Après votre formation de soldat sur l'île de Mintarn, vous avez rejoint une compagnie de mercenaires. Cette compagnie s'est rendue à la cité de Padhiver, et vous avez officié dans l'armée et le guet de la ville. Au fil du temps, vos compagnons d'armes n'ont souvent été que source de déception. L'autorité dont ils jouissaient semblait leur importer davantage que les gens qu'ils étaient censés protéger.
Votre historique a grandement façonné votre personnage. Vous avez appris plusieurs langues au gré de votre carrière militaire.
Votre maitrise des compétences Athlétisme et intimidation reflète votre entraînement physique et votre capacité à impressionner l'ennemi.
Depuis peu, vos rêves vous montrent une ombre qui se déploie en flottant comme un linceul sur la mer jusqu'à engloutir une île dans les ténèbres.
Vous n'avez dans un premier temps pas porté attention à ces songes jusqu'à ce qu'une petite voix vous exhorte à vous dresser contre la voracité insatiable de la mort. Telle est pour vous la volonté divine, et vous avez démissionné pour entreprendre cette quête.

## Description physique
**Age :** 100 ans
**Taille :** 1m45
**Poids :** 110kg
**Yeux :** 
**Peau :** 
**Cheveux :** 
**Autre :** Il manque deux doigts à la mains droites