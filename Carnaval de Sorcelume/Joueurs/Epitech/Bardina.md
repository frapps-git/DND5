---
type: personnage
player: Santiago
class: Barde
level: 2
species: Drow
background: Enfant des rues
languages: Commun, Elfique
str: 5
dex: 17
con: 16
inte: 10
wis: 12
cha: 17
ac: 14
max_hp: 22
hp: 11
hit_dice: d8
speed: 9
saves:
  - Dextérité
  - Charisme
skills:
  - Escamotage
  - Discretion
  - Perception
  - Tromperie
  - Intimidation
  - Persuasion
expertise:
groupe: Epitech
alignement: Chaotique mauvais
---
# Bardina

Niveau `= this.level` · `= this.species` · `= this.class` · `= this.background`

*Joueur : `= this.player`*
![[Pasted image 20261221110037.png]]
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

[[Armes|Rapière]] - Finesse
[[Armes|Dague]] - Finesse, légère, lancer (6/18m)
[[Armes|Arbalète légère]] - Portée 24/96m

## Maîtrises
Luth et Lyre
Kit de déguisement
outil de voleur
Armes courantes, épée longue, épée courte, rapière
Armures légères

## Capacités et traits
Secret de la ville - Vous connaissez les ruelles secrètes, vous vous déplacez à toute vitesse dans les cités, des passages que d'autres rateraient. Hors combat, vous vous déplacez 2x plus vite en ville

Vision dans le noir - 36m 

Ascendance féérique - Avantage JS contre les effets charme, la magie ne peut pas vous endormir

Transe - Les elfes n'ont pas besoin de dormir, ils méditent profondément 4h par jour (équivalent repos long)

Sensibilité au soleil - Desavantage aux jets d'attaques et Perception basé sur la vue quand vous êtes exposé au soleil

Inspiration bardique - dans un rayon de 18 mètres autour de vous et qui peut vous entendre. Cette créature gagne un dé d'Inspiration bardique (d6). Une fois dans les 10 minutes suivantes, la créature peut lancer le dé et ajouter le nombre obtenu à un jet de caractéristique, d'attaque ou de sauvegarde qu'elle vient de faire.

Touche-à-tout (Jack of All Trades) : Ajoute +1 à tout test de
caractéristique qui n'inclut pas déjà ta maîtrise (déjà
appliqué à l'initiative et aux compétences ci-dessus).

Chant de repos (Song of Rest) : Lors d'un repos court, toi et
tes alliés récupérez 1d6 PV supplémentaires si vous
dépensez au moins 1 dé de vie.

## Sorts
### Caractéristique d'incantation
**DD de sauvegarde des sorts** = `$= 8 + Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
**Modificateur aux attaques avec un sort** = `$=Math.floor((dv.current().cha - 10) / 2) + Math.floor((dv.current().level - 1) / 4) + 2`
### Emplacement de sorts :
**Niveau 0**
- [[Lumieres-dansantes]] (A,V,S,M,Concentration)
- [[Moquerie-cruelle]] (A,V)
- [[Prestidigitation]] (A,V,S)

**Niveau 1**
<input type="checkbox"> <input type="checkbox"> 
- [ ] [[Mot-de-guerison]] (AB,V)
- [ ] [[Fou-rire-de-Tasha]] (A,V,S,M,Concentration)
- [ ] [[Vague-tonnante]] (A,V,S)
- [ ] [[Lueurs-feeriques]] (A,V)
- [ ] [[Detection-de-la-magie]] (A, V, S, Concentration, Rituel)

## Équipement

10 Pièces d'or
Armure de cuir
1 petit couteau
1 carte de la ville dans laquelle vous avez grandi
1 souris domestiquée
1 souvenir de vos parents
des vêtements communs
1 sac à dos
1 sac de couchage
1 gamelle
1 boite d'allume-feu
10 torches
10 jours de rations
1 gourde d'eau
15 mètres de corde de chanvre
Rapière
Arbalète légère
20 carreaux


## Personnalité

| Aspect     | Détail                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------                             |
| **Traits** | Les faibles doivent s'élever, et les élites et les puissants doivent être mis à terre. Le changement est dans la nature des choses. |
| **Idéal**  | Je dis crûment ce que les autres insinuent ou cachent.                                                                              |
| **Lien**   | J'ai échappé à mon sort en volant une personne très importante, et je suis recherché pour cela.                                     |
| **Défaut** | suis recherché pour cela. L'or me paraît être une énorme quantité d'argent, et je ferai n'importe quoi pour                         |

## Alliés et organisations
Mes Ennemis : Le Syndicat et le Noble Spolié
![[Pasted image 20261221110119.png]]
Pour récupérer ce que le Carnaval de Sorcelume m'avait volé dans mon enfance — mon précieux sens de l'orientation —, j'ai dû me salir les mains. J'ai passé un accord avec le Syndicat des Objets Trouvés : je leur ramenais l'Astrolabe de Sorcelume, un artefact inestimable dérobé à une cible richissime, et en échange, ils me rendaient mon nord. Ces escrocs ont cru pouvoir me doubler dans une ruelle pour récupérer l'objet sans payer. J'ai fui avec l'Astrolabe, mais le noble que j'ai détroussé a répliqué en mettant un contrat très lucratif sur ma tête.

L'Ombre du Contrat (Le lien futur avec Kao'Mo) (Note HRP pour le début de la campagne) : Ce contrat d'assassinat a atterri entre les mains de la redoutable guilde de La Main Noire. Je l'ignore encore, mais un assassin drow cynique nommé Kao'Mo a vu passer mon dossier. Il a récemment quitté cette guilde de son plein gré et sans être traqué par son ancien maître. En tant qu'électron libre qui ne travaille jamais gratuitement, lorsqu'il croisera ma route, il connaîtra déjà mon visage et le prix de ma vie. Reste à savoir si, face à moi, il choisira d'exécuter le contrat ou s'il calculera que je vaux bien plus vivante.

Le Bouclier Social :
Si je manie la tromperie et les faux-semblants avec l'aisance d'une seconde nature face au reste du monde, je fais preuve d'une franchise absolue, voire brutale, envers mes alliés. Je dis crûment ce que les autres insinuent ou cachent. J'use de mon éloquence et de ma force de persuasion pour captiver les figures d'autorité et monopoliser l'attention, offrant ainsi une couverture inestimable à mes compagnons d'infortune qui préfèrent opérer dans l'ombre.

Mépris de la Haute :
Les faibles doivent s'élever, et je suis intimement persuadée que les élites et les puissants doivent être mis à terre. Face à la noblesse ou à toute figure d'autorité arrogante, mon mépris est viscéral : je ne puis réfréner les sarcasmes cinglants ni m'empêcher de souligner leurs innombrables hypocrisies avec un plaisir non dissimulé.

L'Instinct des Ruelles :
Mon passé d'enfant des rues a forgé en moi un instinct de survie particulièrement aiguisé. Je déchiffre les bas-fonds et leurs murmures comme un livre ouvert ; un simple coup d'oeil me suffit pour identifier les receleurs, démasquer les tire-laines ou repérer l'issue de secours la plus discrète dans les bouges les plus malfamés.

L'Écorché d'Ombre (Tatouage) :
Mon bras gauche est marqué, de l'épaule jusqu'au coude, par un imposant tatouage tracé à l'encre drow, d'un noir abyssal qui semble absorber la lumière. L'oeuvre, d'une précision anatomique troublante, épouse les lignes de force de mon membre et révèle, de manière allégorique et ténébreuse, la musculature sous-jacente.

Le Fardeau de l'Astrolabe :
L'Astrolabe de Sorcelume est mon fardeau autant que mon trésor, et je le garde précieusement dissimulé au fond de mon paquetage. Cette obsession a fait naître en moi une paranoïa lancinante, se traduisant par un besoin irrépressible : je palpe frénétiquement mon sac à intervalles réguliers pour m'assurer que l'artefact ne m'a pas échappé.

La Phobie du Nord :
Le Carnaval de Sorcelume m'a arraché ma capacité à m'orienter dans l'espace. Quiconque me demande son chemin ou ose me suggérer avec désinvolture de « marcher vers le nord » ravive une plaie béante, déclenchant instantanément en moi un violent tourment où se mêlent l'angoisse, une colère sourde et un chagrin amer.

## Historique du personnage
Objectif personnel : Le festival ambulant connu sous le nom de Carnaval de Sorcelume fait escale en votre monde une fois tous les 8 ans.
Vous gardez le souvenir d'avoir resquillé enfant pour accéder à ces réjouissances. Le temps a rendu ce souvenir nébuleux, pourtant il invoque toujours chez vous un étrange mélange de d'émotions : émerveillement et admiration, mais aussi regret et chagrin. Ce fut au cours de cette première visite que vous avez perdu quelque chose.
Vous avez perdu votre capacité à vous orienter dans l'espace et à trouver le nord.

## Description physique
**Age :** 185 ans
**Taille :** 1m65
**Poids :** 55kg
**Yeux :** Violet
**Peau :** Noir pâle
**Cheveux :** Blanc argenté
**Autre :** 