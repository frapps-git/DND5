#!/usr/bin/env python3
"""
Scrape les classes et races depuis aidedd.org
et génère des fichiers Markdown pour un vault Obsidian.
"""

import requests
import re
import os
import time
import unicodedata
from bs4 import BeautifulSoup

BASE_URL = "https://www.aidedd.org"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; vault-builder/1.0)"}

# ← Modifie ces chemins vers ton vault Obsidian
OUT_CLASSES = "./Livres/Manuel du Joueur/Classes/"
OUT_RACES   = "./Livres/Manuel du Joueur/Races/"

CLASSES = [
    ("Barbare",     "https://www.aidedd.org/regles/classes/barbare/"),
    ("Barde",       "https://www.aidedd.org/regles/classes/barde/"),
    ("Clerc",       "https://www.aidedd.org/regles/classes/clerc/"),
    ("Druide",      "https://www.aidedd.org/regles/classes/druide/"),
    ("Ensorceleur", "https://www.aidedd.org/regles/classes/ensorceleur/"),
    ("Guerrier",    "https://www.aidedd.org/regles/classes/guerrier/"),
    ("Magicien",    "https://www.aidedd.org/regles/classes/magicien/"),
    ("Moine",       "https://www.aidedd.org/regles/classes/moine/"),
    ("Occultiste",  "https://www.aidedd.org/regles/classes/occultiste/"),
    ("Paladin",     "https://www.aidedd.org/regles/classes/paladin/"),
    ("Rôdeur",      "https://www.aidedd.org/regles/classes/rodeur/"),
    ("Roublard",    "https://www.aidedd.org/regles/classes/roublard/"),
]

RACES = [
    ("Elfe",                   "https://www.aidedd.org/regles/races/elfe/"),
    ("Halfelin",               "https://www.aidedd.org/regles/races/halfelin/"),
    ("Humain",                 "https://www.aidedd.org/regles/races/humain/"),
    ("Nain",                   "https://www.aidedd.org/regles/races/nain/"),
    ("Demi-elfe",              "https://www.aidedd.org/regles/races/demi-elfe/"),
    ("Demi-orc",               "https://www.aidedd.org/regles/races/demi-orc/"),
    ("Drakéide",               "https://www.aidedd.org/regles/races/drakeide/"),
    ("Gnome",                  "https://www.aidedd.org/regles/races/gnome/"),
    ("Tieffelin",              "https://www.aidedd.org/regles/races/tieffelin/"),
    ("Aarakocra",              "https://www.aidedd.org/regles/races/aarakocra/"),
    ("Génasi",                 "https://www.aidedd.org/regles/races/genasis/"),
    ("Gnome des profondeurs",  "https://www.aidedd.org/regles/races/gnome-des-profondeurs/"),
    ("Goliath",                "https://www.aidedd.org/regles/races/goliath/"),
]


def slugify(name):
    n = unicodedata.normalize("NFKD", name)
    n = "".join(c for c in n if not unicodedata.combining(c))
    n = re.sub(r"[^a-zA-Z0-9 \-]", "", n)
    n = n.replace(" ", "-")
    n = re.sub(r"-+", "-", n).strip("-")
    return n


def yaml_str(s):
    """Entoure de guillemets si la valeur contient des caractères YAML spéciaux."""
    if not s:
        return '""'
    if any(c in str(s) for c in [':', '#', '[', ']', '{', '}', ',', '"', "'"]):
        return '"' + str(s).replace('"', '\\"') + '"'
    return str(s)


def clean_text(s):
    """Nettoie les espaces multiples."""
    return re.sub(r"\s+", " ", s).strip()


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.encoding = "utf-8"
    return BeautifulSoup(r.text, "html.parser")


# ─────────────────────────────────────────────
#  CLASSES
# ─────────────────────────────────────────────

def parse_classe(url, name):
    soup = fetch(url)

    # Supprimer nav/footer/breadcrumb
    for tag in soup.select("nav, footer, .breadcrumb, ol, script, style, header"):
        tag.decompose()

    # Titre
    h1 = soup.find("h1")
    titre = h1.get_text(strip=True) if h1 else name

    # Collecter tout le contenu structuré
    main = soup.find("main") or soup.find("article") or soup.find("div", class_=re.compile(r"content|main|bloc", re.I)) or soup.body

    # Extraire les caractéristiques de la classe (liste en début de page)
    carac = {
        "des_de_vie": "",
        "armures": "",
        "armes": "",
        "outils": "",
        "jets_de_sauvegarde": "",
        "competences": "",
        "equipement": [],
    }

    # Parser les listes de caractéristiques
    for li in main.find_all("li"):
        txt = clean_text(li.get_text(" "))
        tl = txt.lower()
        if tl.startswith("dé") and "vie" in tl:
            carac["des_de_vie"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("armure"):
            carac["armures"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("arme"):
            carac["armes"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("outil"):
            carac["outils"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("jet") and "sauvegarde" in tl:
            carac["jets_de_sauvegarde"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("compétence"):
            carac["competences"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt

    # Tableau de progression
    table_md = ""
    table = main.find("table")
    if table:
        rows = []
        for tr in table.find_all("tr"):
            cells = [clean_text(td.get_text(" ")) for td in tr.find_all(["th", "td"])]
            if cells:
                rows.append("| " + " | ".join(cells) + " |")
        if rows:
            # Ajouter ligne de séparation après l'en-tête
            sep = "| " + " | ".join(["---"] * len(rows[0].split("|")[1:-1])) + " |"
            rows.insert(1, sep)
            table_md = "\n".join(rows)

    # Sections h2/h3 et leurs contenus
    sections = []
    current_h = None
    current_content = []

    for tag in main.find_all(["h2", "h3", "p", "ul", "ol", "table", "blockquote"]):
        if tag.name in ["h2", "h3"]:
            if current_h is not None:
                sections.append((current_h[0], current_h[1], "\n".join(current_content)))
            current_h = (tag.name, clean_text(tag.get_text(" ")))
            current_content = []
        elif current_h is not None:
            if tag.name in ["p"]:
                txt = clean_text(tag.get_text(" "))
                if txt and len(txt) > 5:
                    current_content.append(txt + "\n")
            elif tag.name in ["ul", "ol"]:
                for li in tag.find_all("li"):
                    txt = clean_text(li.get_text(" "))
                    if txt:
                        # Vérifier si sous-titre en gras
                        bold = li.find(["strong", "b"])
                        if bold:
                            sous = clean_text(bold.get_text())
                            reste = txt[len(sous):].strip().lstrip(":").strip()
                            current_content.append(f"- **{sous}** : {reste}" if reste else f"- **{sous}**")
                        else:
                            current_content.append(f"- {txt}")

    if current_h is not None:
        sections.append((current_h[0], current_h[1], "\n".join(current_content)))

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: classe\n"
    fm += f"nom: {yaml_str(titre)}\n"
    fm += f"des_de_vie: {yaml_str(carac['des_de_vie'])}\n" if carac["des_de_vie"] else ""
    fm += f"jets_de_sauvegarde: {yaml_str(carac['jets_de_sauvegarde'])}\n" if carac["jets_de_sauvegarde"] else ""
    fm += f"tags: [classe]\n"
    fm += "---\n"

    # ── Corps ──
    body = f"# {titre}\n\n"

    # Caractéristiques
    body += "## Caractéristiques\n\n"
    if carac["des_de_vie"]:
        body += f"**Dés de vie :** {carac['des_de_vie']}  \n"
    if carac["armures"]:
        body += f"**Armures :** {carac['armures']}  \n"
    if carac["armes"]:
        body += f"**Armes :** {carac['armes']}  \n"
    if carac["outils"]:
        body += f"**Outils :** {carac['outils']}  \n"
    if carac["jets_de_sauvegarde"]:
        body += f"**Jets de sauvegarde :** {carac['jets_de_sauvegarde']}  \n"
    if carac["competences"]:
        body += f"**Compétences :** {carac['competences']}  \n"
    body += "\n"

    # Tableau de progression
    if table_md:
        body += "## Progression\n\n"
        body += table_md + "\n\n"

    # Sections
    for h_level, h_title, content in sections:
        # Ignorer les sections vides ou les doublons de tableau
        if not content.strip():
            continue
        hashes = "##" if h_level == "h2" else "###"
        body += f"{hashes} {h_title}\n\n"
        body += content.strip() + "\n\n"

    body += "---\n\n"
    body += f"*Voir aussi : [[Livres/Manuel du Joueur/Manuel du Joueur|Manuel du Joueur]]*\n"

    return fm + "\n" + body


# ─────────────────────────────────────────────
#  RACES
# ─────────────────────────────────────────────

def parse_race(url, name):
    soup = fetch(url)

    for tag in soup.select("nav, footer, .breadcrumb, ol, script, style, header"):
        tag.decompose()

    h1 = soup.find("h1")
    titre = h1.get_text(strip=True) if h1 else name

    main = soup.find("main") or soup.find("article") or soup.find("div", class_=re.compile(r"content|main|bloc", re.I)) or soup.body

    # Métadonnées de race
    meta = {
        "bonus_carac": "",
        "taille": "",
        "vitesse": "",
        "langues": "",
        "age": "",
        "alignement": "",
    }

    # Parser les paragraphes et listes pour les métadonnées
    for tag in main.find_all(["p", "li"]):
        txt = clean_text(tag.get_text(" "))
        tl = txt.lower()
        if "bonus" in tl and "caractéristique" in tl:
            meta["bonus_carac"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("taille"):
            meta["taille"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("vitesse"):
            meta["vitesse"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("langue"):
            meta["langues"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("âge"):
            meta["age"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt
        elif tl.startswith("alignement"):
            meta["alignement"] = txt.split(":", 1)[-1].strip() if ":" in txt else txt

    # Sections h2/h3
    sections = []
    current_h = None
    current_content = []

    for tag in main.find_all(["h2", "h3", "p", "ul", "ol", "blockquote"]):
        if tag.name in ["h2", "h3"]:
            if current_h is not None:
                sections.append((current_h[0], current_h[1], "\n".join(current_content)))
            current_h = (tag.name, clean_text(tag.get_text(" ")))
            current_content = []
        elif current_h is not None:
            if tag.name == "p":
                txt = clean_text(tag.get_text(" "))
                if txt and len(txt) > 5:
                    current_content.append(txt + "\n")
            elif tag.name in ["ul", "ol"]:
                for li in tag.find_all("li", recursive=False):
                    txt = clean_text(li.get_text(" "))
                    if txt:
                        bold = li.find(["strong", "b"])
                        if bold:
                            sous = clean_text(bold.get_text())
                            reste = txt[len(sous):].strip().lstrip(":").strip()
                            current_content.append(f"- **{sous}** : {reste}" if reste else f"- **{sous}**")
                        else:
                            current_content.append(f"- {txt}")

    if current_h is not None:
        sections.append((current_h[0], current_h[1], "\n".join(current_content)))

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: race\n"
    fm += f"nom: {yaml_str(titre)}\n"
    fm += f"bonus_carac: {yaml_str(meta['bonus_carac'])}\n" if meta["bonus_carac"] else ""
    fm += f"taille: {yaml_str(meta['taille'])}\n" if meta["taille"] else ""
    fm += f"vitesse: {yaml_str(meta['vitesse'])}\n" if meta["vitesse"] else ""
    fm += f"langues: {yaml_str(meta['langues'])}\n" if meta["langues"] else ""
    fm += f"tags: [race]\n"
    fm += "---\n"

    # ── Corps ──
    body = f"# {titre}\n\n"

    # Traits de base
    if any(meta.values()):
        body += "## Traits raciaux\n\n"
        if meta["bonus_carac"]:
            body += f"**Bonus de caractéristiques :** {meta['bonus_carac']}  \n"
        if meta["taille"]:
            body += f"**Taille :** {meta['taille']}  \n"
        if meta["vitesse"]:
            body += f"**Vitesse :** {meta['vitesse']}  \n"
        if meta["age"]:
            body += f"**Âge :** {meta['age']}  \n"
        if meta["alignement"]:
            body += f"**Alignement :** {meta['alignement']}  \n"
        if meta["langues"]:
            body += f"**Langues :** {meta['langues']}  \n"
        body += "\n"

    # Sections
    for h_level, h_title, content in sections:
        if not content.strip():
            continue
        hashes = "##" if h_level == "h2" else "###"
        body += f"{hashes} {h_title}\n\n"
        body += content.strip() + "\n\n"

    body += "---\n\n"
    body += f"*Voir aussi : [[Livres/Manuel du Joueur/Manuel du Joueur|Manuel du Joueur]]*\n"

    return fm + "\n" + body


# ─────────────────────────────────────────────
#  INDEX CLASSES
# ─────────────────────────────────────────────

def build_index_classes(classes_data, out_root):
    """
    Génère Classes.md à la racine avec :
    - liste alphabétique de toutes les classes
    - caractéristiques rapides (dés de vie, jets de sauvegarde)
    classes_data : liste de dict {name, slug, des_de_vie, jets_de_sauvegarde}
    """
    classes_data.sort(key=lambda c: c["name"].lower())

    md  = "---\ntype: index\ntags: [index, classes]\n---\n\n"
    md += "# Classes\n\n"
    md += "> Index généré automatiquement depuis [aidedd.org](https://www.aidedd.org/regles/classes/)\n\n"
    md += "## Toutes les classes\n\n"
    md += "| Classe | Dés de vie | Jets de sauvegarde |\n"
    md += "|--------|-----------|--------------------|\n"
    for c in classes_data:
        link = f"[[Classes/{c['slug']}|{c['name']}]]"
        md += f"| {link} | {c['des_de_vie']} | {c['jets_de_sauvegarde']} |\n"

    md += "\n---\n\n"
    md += "## Index alphabétique\n\n"
    for c in classes_data:
        md += f"- [[Classes/{c['slug']}|{c['name']}]]\n"

    index_path = os.path.join(out_root, "Classes.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"✓ Index généré : {index_path}")


# ─────────────────────────────────────────────
#  INDEX RACES
# ─────────────────────────────────────────────

def build_index_races(races_data, out_root):
    """
    Génère Races.md à la racine avec :
    - tableau de toutes les races (bonus carac, taille, vitesse)
    races_data : liste de dict {name, slug, bonus_carac, taille, vitesse, langues}
    """
    races_data.sort(key=lambda r: r["name"].lower())

    md  = "---\ntype: index\ntags: [index, races]\n---\n\n"
    md += "# Races\n\n"
    md += "> Index généré automatiquement depuis [aidedd.org](https://www.aidedd.org/regles/races/)\n\n"
    md += "## Toutes les races\n\n"
    md += "| Race | Bonus de caractéristiques | Taille | Vitesse |\n"
    md += "|------|--------------------------|--------|---------|\n"
    for r in races_data:
        link = f"[[Races/{r['slug']}|{r['name']}]]"
        md += f"| {link} | {r['bonus_carac']} | {r['taille']} | {r['vitesse']} |\n"

    md += "\n---\n\n"
    md += "## Par bonus de caractéristique\n\n"
    # Grouper par première caractéristique mentionnée
    groupes = {}
    for r in races_data:
        b = r["bonus_carac"]
        # Extraire la première carac (ex: "Dextérité +2" → "Dextérité")
        m = re.match(r"([A-ZÀ-Ü][a-zà-ü]+)", b)
        key = m.group(1) if m else "Autre"
        groupes.setdefault(key, []).append(r)
    for key in sorted(groupes.keys()):
        md += f"### {key}\n\n"
        for r in groupes[key]:
            md += f"- [[Races/{r['slug']}|{r['name']}]] — {r['bonus_carac']}\n"
        md += "\n"

    index_path = os.path.join(out_root, "Races.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"✓ Index généré : {index_path}")


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def process_list(items, out_dir, parser, label):
    os.makedirs(out_dir, exist_ok=True)
    errors = []
    results = []
    print(f"\n{'='*50}")
    print(f"  {label} ({len(items)} entrées)")
    print(f"{'='*50}")

    for i, (name, url) in enumerate(items, 1):
        filename = slugify(name) + ".md"
        filepath = os.path.join(out_dir, filename)
        sl = slugify(name)

        if os.path.exists(filepath):
            print(f"[{i}/{len(items)}] ✓ déjà fait : {name}")
            # Lire les métadonnées depuis le fichier existant
            meta = {"name": name, "slug": sl,
                    "des_de_vie": "", "jets_de_sauvegarde": "",
                    "bonus_carac": "", "taille": "", "vitesse": "", "langues": ""}
            with open(filepath, encoding="utf-8") as f:
                in_fm = False
                for line in f:
                    line = line.strip()
                    if line == "---":
                        if not in_fm: in_fm = True
                        else: break
                    if not in_fm: continue
                    for key in ["des_de_vie", "jets_de_sauvegarde", "bonus_carac", "taille", "vitesse", "langues"]:
                        m = re.match(rf"{key}:\s*(.+)", line)
                        if m: meta[key] = m.group(1).strip().strip('"')
            results.append(meta)
            continue

        try:
            content = parser(url, name)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"[{i}/{len(items)}] ✓ {name}")

            # Extraire métadonnées pour l'index
            meta = {"name": name, "slug": sl,
                    "des_de_vie": "", "jets_de_sauvegarde": "",
                    "bonus_carac": "", "taille": "", "vitesse": "", "langues": ""}
            in_fm = False
            for line in content.split("\n"):
                if line.strip() == "---":
                    if not in_fm: in_fm = True
                    else: break
                if not in_fm: continue
                for key in ["des_de_vie", "jets_de_sauvegarde", "bonus_carac", "taille", "vitesse", "langues"]:
                    m = re.match(rf"{key}:\s*(.+)", line)
                    if m: meta[key] = m.group(1).strip().strip('"')
            results.append(meta)

        except Exception as e:
            print(f"[{i}/{len(items)}] ✗ ERREUR {name}: {e}")
            errors.append((name, url, str(e)))
            results.append({"name": name, "slug": sl,
                            "des_de_vie": "", "jets_de_sauvegarde": "",
                            "bonus_carac": "", "taille": "", "vitesse": "", "langues": ""})

        time.sleep(0.6)

    print(f"\n{label} : {len(items) - len(errors)}/{len(items)} générés dans {out_dir}")
    if errors:
        for name, url, err in errors:
            print(f"  ✗ {name}: {err}")

    return results


def main():
    # Dossier parent de Classes/ et Races/ = racine pour les index
    out_root_classes = os.path.dirname(OUT_CLASSES.rstrip("/\\")) or "."
    out_root_races   = os.path.dirname(OUT_RACES.rstrip("/\\")) or "."

    classes_data = process_list(CLASSES, OUT_CLASSES, parse_classe, "CLASSES")
    races_data   = process_list(RACES,   OUT_RACES,   parse_race,   "RACES")

    print("\nGénération des index...")
    build_index_classes(classes_data, out_root_classes)
    build_index_races(races_data, out_root_races)

    print("\nTerminé !")


if __name__ == "__main__":
    main()