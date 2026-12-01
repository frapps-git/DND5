# 🎪 Par-delà le Carnaval de Sorcelume

> *Le Carnaval de Sorcelume est arrivé, et avec lui, la magie de la Féerie. Quiconque entre dans Prismeer risque de ne jamais revenir...*

---

## 🗺️ La Campagne

| Chapitre                                                                 | Lieu principal                           | Statut                          |            |
| ------------------------------------------------------------------------ | ---------------------------------------- | ------------------------------- | ---------- |
| [[Campagne/Chapitre 1 - Le Carnaval de Sorcelume/Carnaval de Sorcelume   | Chapitre 1 — Le Carnaval de Sorcelume]]  | Le carnaval itinérant           | ✅ En cours |
| [[Campagne/Chapitre 2 - Ceans/Ceans                                      | Chapitre 2 — Céans]]                     | La première région de Prismeer  | 🔒 À venir |
| [[Campagne/Chapitre 3 - Ca-et-la/Ca-et-la                                | Chapitre 3 — Çà-et-là]]                  | La deuxième région de Prismeer  | 🔒 À venir |
| [[Campagne/Chapitre 4 - Decheance/Decheance                              | Chapitre 4 — Déchéance]]                 | La troisième région de Prismeer | 🔒 À venir |
| [[Campagne/Chapitre 5 - Le Palais du Desir Ardent/Palais du Desir Ardent | Chapitre 5 — Le Palais du Désir Ardent]] | La demeure de Zybilna           | 🔒 À venir |

---

## 👥 Les Groupes de Joueurs

- [[Joueurs/Groupe Epitech/Groupe Epitech|🎓 Groupe Epitech]]
- [[Groupe 1|⚔️ Groupe 1]]
- [[Groupe 2|🛡️ Groupe 2]]

---

## 📚 Références & Règles

- [[Livres/Player Handbook/Index Players Handbook|📖 Player's Handbook]]
- [[Livres/Dungeon Master Guide/Index Dungeon Masters Guide|📖 Dungeon Master's Guide]]
- [[Livres/Monster Manual/Index Monster Manual|📖 Monster Manual]]

---

## 🎵 Musique d'Ambiance

[[Musique dAmbiance|🎵 Playlist & Sons d'ambiance]]

---

## 🗓️ Dernières Séances

```dataview
TABLE date, number AS "N°"
FROM "Campagne/Séances"
SORT number DESC
LIMIT 5
```

---

## 🧙 PNJ Récents

```dataview
TABLE role, location, attitude
FROM "Campagne/PNJ"
WHERE attitude != "inconnu"
SORT file.mtime DESC
LIMIT 8
```
