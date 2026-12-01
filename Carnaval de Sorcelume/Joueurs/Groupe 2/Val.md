---
type: personnage
player: "Valentin"
class: "Roublard"
level: 1
species: "Gnome de forêt"
background: "Criminel"
languages: "Commun"
str: 8
dex: 17
con: 12
inte: 14
wis: 10
cha: 12
ac: 13
max_hp: 8
hp: 8
hit_dice: "1d8"
speed: 7
saves:
  - Dextérité
  - Intelligence
skills:
  - Escamotage
  - Discrétion
  - Tromperie
  - Investigation
expertise:
  - Escamotage
  - Tromperie
groupe: "Groupe 2"
---
# Val

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : Valentin*

## Caractéristiques

| Caractéristique | Valeur | Modificateur |
| --- | --- | --- |
| Force | `= this.str` | `= choice(floor((this.str - 10) / 2) >= 0, "+" + string(floor((this.str - 10) / 2)), string(floor((this.str - 10) / 2)))` |
| Dextérité | `= this.dex` | `= choice(floor((this.dex - 10) / 2) >= 0, "+" + string(floor((this.dex - 10) / 2)), string(floor((this.dex - 10) / 2)))` |
| Constitution | `= this.con` | `= choice(floor((this.con - 10) / 2) >= 0, "+" + string(floor((this.con - 10) / 2)), string(floor((this.con - 10) / 2)))` |
| Intelligence | `= this.inte` | `= choice(floor((this.inte - 10) / 2) >= 0, "+" + string(floor((this.inte - 10) / 2)), string(floor((this.inte - 10) / 2)))` |
| Sagesse | `= this.wis` | `= choice(floor((this.wis - 10) / 2) >= 0, "+" + string(floor((this.wis - 10) / 2)), string(floor((this.wis - 10) / 2)))` |
| Charisme | `= this.cha` | `= choice(floor((this.cha - 10) / 2) >= 0, "+" + string(floor((this.cha - 10) / 2)), string(floor((this.cha - 10) / 2)))` |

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
if (!p) { dv.paragraph("⚠️ Données non chargées."); return; }
const level = p.level ?? 1;
const prof = Math.floor((level - 1) / 4) + 2;
const scores = { str: p.str ?? 10, dex: p.dex ?? 10, con: p.con ?? 10, inte: p.inte ?? 10, wis: p.wis ?? 10, cha: p.cha ?? 10 };
const mod = (score) => Math.floor((score - 10) / 2);
const sign = (n) => (n >= 0 ? "+" : "") + n;
const has = (list, name) => (list ?? []).includes(name);
const abilities = [["Force", "str"], ["Dextérité", "dex"], ["Constitution", "con"], ["Intelligence", "inte"], ["Sagesse", "wis"], ["Charisme", "cha"]];
const skillList = [["Acrobaties", "dex"], ["Arcanes", "inte"], ["Athlétisme", "str"], ["Discrétion", "dex"], ["Dressage", "wis"], ["Escamotage", "dex"], ["Histoire", "inte"], ["Intimidation", "cha"], ["Investigation", "inte"], ["Médecine", "wis"], ["Nature", "inte"], ["Perception", "wis"], ["Perspicacité", "wis"], ["Persuasion", "cha"], ["Religion", "inte"], ["Représentation", "cha"], ["Survie", "wis"], ["Tromperie", "cha"]];
const short = { str: "FOR", dex: "DEX", con: "CON", inte: "INT", wis: "SAG", cha: "CHA" };
dv.header(3, "Jets de sauvegarde");
dv.table(["Sauvegarde", "Bonus"], abilities.map(([name, key]) => {
  const isProficient = has(p.saves, name);
  return [(isProficient ? "● " : "○ ") + name, sign(mod(scores[key]) + (isProficient ? prof : 0))];
}));
dv.header(3, "Compétences");
dv.table(["Compétence", "Car.", "Bonus"], skillList.map(([name, key]) => {
  const isExpert = has(p.expertise, name);
  const isProficient = isExpert || has(p.skills, name);
  const bonus = mod(scores[key]) + (isExpert ? 2 * prof : isProficient ? prof : 0);
  return [(isExpert ? "◆ " : isProficient ? "● " : "○ ") + name, short[key], sign(bonus)];
}));
```

## Armes

Rapière (1d8+3 perforant), Arbalète de poing (1d6+3 perforant, 18/36 m)

## Capacités et traits

Attaque sournoise (1d6), Argot des voleurs, Expertise, Illusionnisme gnome

## Équipement

Rapière, Arbalète de poing, Outils de voleur, Habit sombre, 15 po

## Langues

Commun

## Personnalité

| Aspect | Détail |
|--------|--------|
| **Traits** | Tout se paie, rien ne se donne. |
| **Idéal** | La liberté se conquiert. |
| **Lien** | Je dois 300 po à quelqu'un de dangereux. |
| **Défaut** | Je ne résiste pas à un défi. |

## Notes

> Zone libre pour notes de session, PV temporaires, effets actifs, etc.
