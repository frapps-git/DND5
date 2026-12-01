---
type: personnage
player: "Galathé (joueur)"
class: "Moine"
level: 3
species: "Hiboulin"
background: "Sauvageonne"
languages: "Commun"
str: 10
dex: 15
con: 12
inte: 10
wis: 16
cha: 8
ac: 15
max_hp: 22
hp: 22
hit_dice: "3d8"
speed: 10
saves:
  - Force
  - Dextérité
skills:
  - Acrobaties
  - Discrétion
  - Perception
  - Survie
expertise:
  -
groupe: "Groupe 2"
---
# Galathé

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : Galathé (joueur)*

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

Poings (1d4+2 contondant), Bâton court (1d6+2 contondant)

## Capacités et traits

Arts martiaux, Défense sans armure, Ki (3 points), Déviation des projectiles

## Équipement

Vêtements simples, Bâton court, Carnet de voyage, 15 po

## Langues

Commun

## Personnalité

| Aspect | Détail |
|--------|--------|
| **Traits** | J'observe avant d'agir. |
| **Idéal** | La sagesse vient de la nature. |
| **Lien** | Je protège mon habitat naturel. |
| **Défaut** | Je suis trop méfiante. |

## Notes

> Zone libre pour notes de session, PV temporaires, effets actifs, etc.
