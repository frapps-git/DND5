---
type: personnage
player: "Santiago"
class: "Barde"
level: 1
species: "Drow"
background: "Enfant des rues"
languages: "Commun"
str: 9
dex: 14
con: 10
inte: 12
wis: 11
cha: 17
ac: 11
max_hp: 9
hp: 9
hit_dice: "1d8"
speed: 9
saves:
  - Dextérité
  - Charisme
skills:
  - Représentation
  - Persuasion
  - Tromperie
  - Discrétion
expertise:
  -
groupe: "Epitech"
---
# Bardina

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : Santiago*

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

Dague (1d4 perforant, Contact), Arbalète de poing (1d6 perforant, 18/36 m)

## Capacités et traits

Inspiration bardique (1d6), Maîtrise des armures légères, Maîtrise de 3 instruments

## Équipement

Luth, Dague, Habit de scène, 15 po

## Langues

Commun

## Personnalité

| Aspect | Détail |
|--------|--------|
| **Traits** | Je dis crûment ce que je pense. Les faibles doivent s'élever. |
| **Idéal** | Le changement est dans la nature des choses. |
| **Lien** | Je veux aider ceux qui souffrent comme j'ai souffert. |
| **Défaut** | Je ne fais confiance à personne. |

## Notes

> Zone libre pour notes de session, PV temporaires, effets actifs, etc.
