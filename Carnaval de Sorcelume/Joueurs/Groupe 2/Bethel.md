---
type: personnage
player: "Martin"
class: "Druide"
level: 1
species: "Drow"
background: "Hanté"
languages: "Commun"
str: 10
dex: 12
con: 12
inte: 17
wis: 16
cha: 10
ac: 13
max_hp: 9
hp: 9
hit_dice: "1d8"
speed: 9
saves:
  - Intelligence
  - Sagesse
skills:
  - Arcanes
  - Nature
  - Perspicacité
  - Médecine
expertise:
  -
groupe: "Groupe 2"
---
# Bethel

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : Martin*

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

Bâton (1d6 contondant), Dague (1d4 perforant)

## Capacités et traits

Sorts de Druide, Forme sauvage (CR 1/4 max), Langue des druides

## Équipement

Bâton druidique, Foyer sacré, Vêtements de voyage, 20 po

## Langues

Commun

## Personnalité

| Aspect | Détail |
|--------|--------|
| **Traits** | Les esprits me parlent — je dois écouter. |
| **Idéal** | La nature nous protège si on la respecte. |
| **Lien** | Je poursuis l'esprit qui hante mes rêves. |
| **Défaut** | Je me perds dans les visions. |

## Notes

> Zone libre pour notes de session, PV temporaires, effets actifs, etc.
