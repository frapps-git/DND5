---
type: personnage
player: Sebastien
class: Rôdeur
level: 2
species: Nain des collines
background: Sauvageon
languages: Nain, Commun, Elfique
str: 15
dex: 13
con: 15
inte: 10
wis: 14
cha: 7
ac: 15
max_hp: 17
hp: 4
hit_dice: d10
speed: 7.5
saves:
  - Force
  - Dextérité
skills:
  - Athlétisme
  - Investigation
  - Perception
  - Survie
expertise:
  - 
groupe: Epitech
alignement: Chaotique Neutre
---
# Parrping

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[Pasted image 20261221110510.png]]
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

2 [[Armes|haches d'armes]] - Polyvalente (1d10)
[[Armes|Arc long]] (45/180 m) - lourde, deux mains

## Maîtrises
Matériel de brasseur
Armures légères, intermédiaires, boucliers
Armes courantes, Arme de guerre

## Capacités et traits

Chasseur de prime
 
Éternel Vagabond - Excellente mémoire concernant les cartes et la géographie. Vous trouvez de la nourriture et de l'eau fraiche pour vous et jusqu'à 5 personnes chaque jour.
 
Vision dans le noir (18 m)
 
Résistance Naine - Avantage JS poison, Résistance poison
 
Connaissance de la pierre - Sur un jet d'histoire lié au travail de la pierre,  Maitrise de la compétence Histoire + 2x bonus maitrise
 
Ténacité naine - Votre maximum de points de vie augmente de 1 à chaque niveau.
 
Ennemi juré- Bêtes : Vous avez un avantage aux jets de Sagesse (Survie) pour pister vos ennemis favoris, ainsi qu'aux jets d’Intelligence permettant de se rappeler des informations sur ceux-ci.
 
Explorateur-né - Forêts Lorsque vous faites un jet d’Intelligence ou de Sagesse lié à votre terrain favori, votre bonus de maîtrise est doublé si vous utilisez une compétence que vous maîtrisez. Le terrain difficile ne ralentit pas le voyage de votre groupe. Votre groupe ne peut pas se perdre, sauf par des moyens magiques. Même lorsque vous êtes engagé dans une autre activité tout en voyageant (comme la recherche de nourriture, la navigation ou le pistage), vous restez alerte face au danger. Si vous voyagez seul, vous pouvez vous déplacer furtivement à un rythme normal. Lorsque vous cherchez de la nourriture, vous en trouvez deux fois plus que normalement. Lorsque vous pistez d'autres créatures, vous découvrez aussi leur nombre exact, leurs tailles, et depuis combien de temps elles sont passées dans la zone.

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().wis - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 1**
<input type="checkbox"> <input type="checkbox"> 
### Sorts :
Nombre de Sorts préparés :  `= floor((this.wis - 10) / 2)+floor(this.level / 2)`
- [ ] [[Soins]]
- [ ] [[Communication-avec-les-animaux]]

## Équipement

10 Pièces d'or
3 Pièces d'argent
Armure écaille
2 haches d'armes
Arc long
20 flèches
1 sac à dos
1 pied de biche
1 marteau
10 pitons
10 torches
1 boite d'allume-feu
10 jours de rations 
1 gourde d'eau
15 mètres de corde de chanvre attachée sur son côté.


## Personnalité

| Aspect     | Détail                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------       |
| **Traits** | Je ramasse toujours ce qui traîne, jouant distraitement avec, et parfois les cassant accidentellement.        |
| **Idéal**  | Nature. Le monde naturel est bien plus important que toutes les constructions des peuples civilisés (Neutre). |
| **Lien**   | J'ai eu d'horribles visions d'un grand désastre imminent et vais tout faire pour l'empêcher.                  |
| **Défaut** | Je ne suis pas du tout résistant à la bière, au vin et autres boissons alcoolisées.                           |

## Alliés et organisations

Haut membre du royaume des cavernes scintillantes

Propriétaire de la bière "La pougnette du brave"

## Historique du personnage
Objectif personnel : À 8 ans, le Carnaval de Sorcelume fit escale près de son village. Belor s'y faufila sans permission, émerveillé par les lumières, les créatures étranges et la magie omniprésente. Mais quelque chose se passa ce soir-là — quelque chose qu'il ne sait plus exactement nommer. Il en ressortit différent, avec un vide là où vivait autrefois son instinct créatif. Il ne peut plus brasser, sculpter, forger, ni même fredonner sans que ça sonne faux. Il a perdu quelque chose d'essentiel, et il ne sait pas quoi. (quête personnelle)

Né dans les carvenes scintillantes à l'Est, Belor nait dans la famille de brasseurs de bière la plus réputée du royaume. Voué au départ a reprendre l'affaire familiale, il maitrisera très tot l'art de faire de la bière, ayant baigné dedans depuis toujours. Il se découvre toutefois une affinité remarquable pour le combat rapproché et devient rapidement un expert du combat à deux armes. Enfant curieux et turbulent, il ramassait tout ce qui traînait — cailloux, babioles abandonnées, outils oubliés — avec cette manie qui ne l'a jamais quitté. 
Depuis, une vision le hante : un désastre imminent, grand et silencieux, qui avale tout sur son passage. Il ne sait pas si c'est une prémonition ou un souvenir déformé de cette nuit au carnaval. Mais il y croit assez pour avoir tout quitté, en quête de ce qui etait sien jadis.

Il est devenu rôdeur par nécessité — les collines, les forêts, les routes lui parlent mieux que les hommes désormais. Son instinct de survie est affûté, sa mémoire des territoires quasi parfaite. Il piste, observe, consigne mentalement. Il boit trop quand l'occasion se présente, ce qu'il reconnaît sans honte. Il peu paraitre bourru et borné aux premiers abords mais ses compagnons de route (aussi rares soient ils) se souviennent d'un nain fort, impétueux et méticuleux.

## Description physique
**Age :** 175 ans
**Taille :** 1m35
**Poids :** 85 kg
**Yeux :** Marrons
**Peau :** Clair
**Cheveux :** Roux