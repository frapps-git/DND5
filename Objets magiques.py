#!/usr/bin/env python3
"""
Scrape tous les objets magiques de https://www.aidedd.org/regles/liste-objets-magiques/
et génère un fichier Markdown par objet + un index Objets Magiques.md

Structure HTML aidedd.org (même moteur que monstres) :
  div.jaune > div.sansSerif
    h1                    → nom
    div.type              → "Objet merveilleux, peu commun (nécessite un lien)"
    div.red               → (absent pour les objets simples, présent pour armes/armures)
    <texte><br>…          → description (nœuds texte + <br>, parfois <p>)
    div.rub               → sous-sections ("Propriétés", "Variantes"…)
    div.source            → source
"""

import requests
import re
import os
import time
import unicodedata
from bs4 import BeautifulSoup

BASE_URL = "https://www.aidedd.org"
LIST_URL = "https://www.aidedd.org/regles/liste-objets-magiques/"
ITEM_URL = "https://www.aidedd.org/dnd/om.php?vf="

OUT = "./Livres/Manuel du Maître/Objets Magiques/"   # ← adapte vers ton vault

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; vault-builder/1.0)"}


# ─────────────────────────────────────────────
#  UTILITAIRES
# ─────────────────────────────────────────────

def slugify(name):
    n = unicodedata.normalize("NFKD", name)
    n = "".join(c for c in n if not unicodedata.combining(c))
    n = re.sub(r"[^a-zA-Z0-9 \-]", "", n)
    n = n.replace(" ", "-")
    n = re.sub(r"-+", "-", n).strip("-")
    return n


def yaml_str(s):
    s = str(s).strip()
    if not s or s == "non indiqué":
        return '""'
    if any(c in s for c in [':', '#', '[', ']', '{', '}', '"', "'"]):
        return '"' + s.replace('"', '\\"') + '"'
    return s


def yaml_list(items):
    if not items:
        return "[]"
    return "[" + ", ".join(f'"{i}"' for i in items) + "]"


def clean(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.encoding = "utf-8"
    return BeautifulSoup(r.text, "html.parser")


# ─────────────────────────────────────────────
#  LISTE DES OBJETS
# ─────────────────────────────────────────────

def get_all_item_links():
    soup = fetch(LIST_URL)
    items = []
    seen = set()

    for a in soup.find_all("a", href=True):
        href = a["href"]
        m = re.search(r"om\.php\?vf=(.+)", href)
        if m:
            slug = m.group(1)
            name = clean(a.get_text())
            if not name:
                continue
            if href.startswith("http"):
                full_url = href
            elif href.startswith("/"):
                full_url = BASE_URL + href
            else:
                full_url = ITEM_URL + slug
            if slug not in seen:
                seen.add(slug)
                items.append({"name": name, "slug": slug, "url": full_url})

    return items


# ─────────────────────────────────────────────
#  PARSER UN OBJET
# ─────────────────────────────────────────────

# Raretés reconnues (pour normalisation)
RARETES = {
    "courant":          "Courant",
    "peu commun":       "Peu commun",
    "peu commune":      "Peu commun",
    "inhabituel":       "Peu commun",
    "rare":             "Rare",
    "très rare":        "Très rare",
    "tres rare":        "Très rare",
    "légendaire":       "Légendaire",
    "legendaire":       "Légendaire",
    "artefact":         "Artefact",
    "variable":         "Variable",
}

# Catégories d'objets reconnues
CATEGORIES = {
    "objet merveilleux":    "Objet merveilleux",
    "armure":               "Armure",
    "arme":                 "Arme",
    "baguette":             "Baguette",
    "bâton":                "Bâton",
    "baton":                "Bâton",
    "anneau":               "Anneau",
    "potion":               "Potion",
    "parchemin":            "Parchemin",
    "sceptre":              "Sceptre",
    "bâton de combat":      "Bâton",
}


def parse_type_line(type_line):
    """
    Parse "Objet merveilleux, peu commun (nécessite un lien)"
    → categorie, rarete, lien_requis (bool), type_detail
    """
    tl = type_line.lower()

    # Lien requis ?
    lien = bool(re.search(r"nécessite un lien|attunement", tl, re.I))

    # Catégorie
    categorie = ""
    for key, label in CATEGORIES.items():
        if key in tl:
            categorie = label
            break
    if not categorie:
        # Prendre la partie avant la première virgule
        categorie = type_line.split(",")[0].strip().title()

    # Rareté
    rarete = ""
    for key, label in RARETES.items():
        if key in tl:
            rarete = label
            break

    # Type détail (ex: "armure légère" ou le type_line complet épuré)
    type_detail = type_line.split("(")[0].strip().rstrip(",").strip()

    return categorie, rarete, lien, type_detail


def _segments_from_div(container):
    """
    Extrait texte + sections depuis un conteneur HTML.
    Même logique que pour les monstres :
      - noeuds texte + <br> → lignes
      - div.rub → séparateur de section
      - <p> → paragraphes structurés
    Retourne (intro_lines, sections)
    intro_lines = liste de str avant le premier div.rub
    sections = { "nom_section": [str, ...] }
    """
    intro = []
    sections = {}
    current = None   # None = intro
    buf = []

    def flush():
        txt = clean(" ".join(buf))
        buf.clear()
        if not txt or len(txt) < 2:
            return
        if current is None:
            intro.append(txt)
        else:
            sections.setdefault(current, []).append(txt)

    for node in container.children:
        # Nœud texte
        if node.name is None:
            t = (node.string or "").strip()
            if t:
                buf.append(t)
            continue

        # <br>
        if node.name == "br":
            flush()
            continue

        # div.rub → nouvelle section
        if node.name == "div" and "rub" in node.get("class", []):
            flush()
            current = clean(node.get_text()).lower()
            sections.setdefault(current, [])
            continue

        # divs de structure → skip
        if node.name == "div":
            continue

        # <p>
        if node.name == "p":
            flush()
            txt = clean(node.get_text(" "))
            if txt and len(txt) >= 2:
                strong = node.find("strong")
                em_in = strong.find("em") if strong else None
                if strong and em_in:
                    nom = clean(strong.get_text()).rstrip(".")
                    reste = clean(node.get_text(" ")[len(strong.get_text()):]).lstrip(".").strip()
                    fmt = f"***{nom}.*** {reste}"
                elif strong:
                    nom = clean(strong.get_text()).rstrip(".")
                    reste = clean(node.get_text(" ")[len(strong.get_text()):]).lstrip(".").strip()
                    fmt = f"**{nom}.** {reste}"
                else:
                    fmt = txt
                if current is None:
                    intro.append(fmt)
                else:
                    sections.setdefault(current, []).append(fmt)
            continue

        # Autres tags inline
        t = clean(node.get_text(" "))
        if t:
            buf.append(t)

    flush()
    return intro, sections


def parse_objet(url, name, slug):
    soup = fetch(url)

    # Titre
    h1 = soup.find("h1")
    titre = clean(h1.get_text()) if h1 else name

    # Type/rareté : div.type
    type_div = soup.find("div", class_="type")
    type_line = clean(type_div.get_text()) if type_div else ""
    categorie, rarete, lien, type_detail = parse_type_line(type_line)

    # Description et sections : div.sansSerif
    sansserif = soup.find("div", class_="sansSerif")
    intro_lines = []
    sections = {}
    if sansserif:
        intro_lines, sections = _segments_from_div(sansserif)

    # Source : div.source
    source_div = soup.find("div", class_="source")
    source = clean(source_div.get_text()) if source_div else ""

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: objet-magique\n"
    fm += f"nom: {yaml_str(titre)}\n"
    fm += f"categorie: {yaml_str(categorie)}\n"
    fm += f"rarete: {yaml_str(rarete)}\n"
    fm += f"lien: {str(lien).lower()}\n"
    fm += f"source: {yaml_str(source)}\n" if source else ""
    fm += f"tags: [objet-magique"
    if rarete:
        fm += f", {rarete.lower().replace(' ', '-')}"
    if lien:
        fm += ", lien"
    fm += "]\n"
    fm += "---\n"

    # ── Corps ──
    body = f"# {titre}\n\n"

    if type_line:
        body += f"*{type_line}*\n\n"

    # Description principale
    for line in intro_lines:
        body += line + "\n\n"

    # Sections supplémentaires
    section_labels = {
        "propriétés":   "Propriétés",
        "proprietes":   "Propriétés",
        "variantes":    "Variantes",
        "charges":      "Charges",
        "destruction":  "Destruction",
        "histoire":     "Histoire",
        "malédiction":  "Malédiction",
        "malediction":  "Malédiction",
    }
    for key, label in section_labels.items():
        if key in sections and sections[key]:
            body += f"## {label}\n\n"
            for item in sections[key]:
                body += item + "\n\n"

    # Sections non reconnues
    known = set(section_labels.keys())
    for sec_key, items in sections.items():
        if sec_key not in known and items:
            body += f"## {sec_key.title()}\n\n"
            for item in items:
                body += item + "\n\n"

    if source:
        body += f"---\n\n*{source}*\n\n"
    body += "---\n\n"
    body += f"*Voir aussi : [[Livres/Manuel du Maître/Objets Magiques/Objets Magiques|Objets Magiques]]*\n"

    return fm + "\n" + body, {
        "name": name,
        "slug": slugify(name),
        "categorie": categorie,
        "rarete": rarete,
        "lien": lien,
        "source": source,
    }


# ─────────────────────────────────────────────
#  INDEX
# ─────────────────────────────────────────────

RARETE_ORDER = ["Courant", "Peu commun", "Rare", "Très rare", "Légendaire", "Artefact", "Variable", ""]

def rarete_key(r):
    try:
        return RARETE_ORDER.index(r)
    except ValueError:
        return len(RARETE_ORDER)


def build_index(items_data, out_root):
    items_data.sort(key=lambda x: (rarete_key(x["rarete"]), x["name"].lower()))

    md  = "---\ntype: index\ntags: [index, objets-magiques]\n---\n\n"
    md += "# Objets Magiques\n\n"
    md += "> Index généré automatiquement depuis [aidedd.org](https://www.aidedd.org/regles/liste-objets-magiques/)\n\n"

    # ── Par rareté ──
    md += "## Par rareté\n\n"
    rarete_groups = {}
    for item in items_data:
        rarete_groups.setdefault(item["rarete"] or "Non précisé", []).append(item)

    for rarete in RARETE_ORDER:
        label = rarete or "Non précisé"
        group = rarete_groups.get(label, [])
        if not group:
            continue
        md += f"### {label}\n\n"
        for item in sorted(group, key=lambda x: x["name"].lower()):
            lien_str = " *(lien)*" if item["lien"] else ""
            md += f"- [[Objets Magiques/{item['slug']}|{item['name']}]]{lien_str}\n"
        md += "\n"

    # ── Par catégorie ──
    md += "## Par catégorie\n\n"
    cat_groups = {}
    for item in items_data:
        cat_groups.setdefault(item["categorie"] or "Autre", []).append(item)

    for cat in sorted(cat_groups.keys()):
        md += f"### {cat}\n\n"
        for item in sorted(cat_groups[cat], key=lambda x: x["name"].lower()):
            md += f"- [[Objets Magiques/{item['slug']}|{item['name']}]] · *{item['rarete']}*\n"
        md += "\n"

    # ── Index alphabétique ──
    md += "## Index alphabétique\n\n"
    md += "| Objet | Catégorie | Rareté | Lien |\n"
    md += "|-------|-----------|--------|------|\n"
    for item in sorted(items_data, key=lambda x: x["name"].lower()):
        link = f"[[Objets Magiques/{item['slug']}|{item['name']}]]"
        lien_str = "✓" if item["lien"] else ""
        md += f"| {link} | {item['categorie']} | {item['rarete']} | {lien_str} |\n"

    index_path = os.path.join(out_root, "Objets Magiques.md")
    os.makedirs(out_root, exist_ok=True)
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"\n✓ Index généré : {index_path}")


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    os.makedirs(OUT, exist_ok=True)
    out_root = os.path.dirname(OUT.rstrip("/\\")) or "."

    print("Récupération de la liste des objets magiques...")
    items = get_all_item_links()
    print(f"{len(items)} objets trouvés.\n")

    if not items:
        print("⚠️  Aucun objet trouvé. Vérifiez l'URL ou la structure de la page.")
        return

    errors = []
    items_data = []

    for i, item in enumerate(items, 1):
        name  = item["name"]
        slug  = item["slug"]
        url   = item["url"]
        fname = slugify(name) + ".md"
        fpath = os.path.join(OUT, fname)
        file_slug = slugify(name)

        if os.path.exists(fpath):
            print(f"[{i}/{len(items)}] ✓ déjà fait : {name}")
            # Lire métadonnées depuis le fichier existant
            meta = {"name": name, "slug": file_slug,
                    "categorie": "", "rarete": "", "lien": False, "source": ""}
            with open(fpath, encoding="utf-8") as f:
                in_fm = False
                for line in f:
                    line = line.strip()
                    if line == "---":
                        if not in_fm:
                            in_fm = True
                        else:
                            break
                    if not in_fm:
                        continue
                    for key in ["categorie", "rarete", "lien", "source"]:
                        mm = re.match(rf"{key}:\s*(.+)", line)
                        if mm:
                            val = mm.group(1).strip().strip('"')
                            if key == "lien":
                                meta["lien"] = val.lower() == "true"
                            else:
                                meta[key] = val
            items_data.append(meta)
            continue

        try:
            content, meta = parse_objet(url, name, slug)
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(content)
            lien_str = " (lien)" if meta["lien"] else ""
            print(f"[{i}/{len(items)}] ✓ {name} · {meta['rarete']}{lien_str}")
            items_data.append(meta)
        except Exception as e:
            print(f"[{i}/{len(items)}] ✗ ERREUR {name}: {e}")
            errors.append((name, url, str(e)))
            items_data.append({"name": name, "slug": file_slug,
                               "categorie": "", "rarete": "", "lien": False, "source": ""})

        time.sleep(0.4)

    build_index(items_data, out_root)

    print(f"\nTerminé ! {len(items) - len(errors)}/{len(items)} objets générés dans {OUT}")
    if errors:
        print(f"\n{len(errors)} erreurs :")
        for name, url, err in errors:
            print(f"  ✗ {name}: {err}")


if __name__ == "__main__":
    main()