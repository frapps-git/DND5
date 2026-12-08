#!/usr/bin/env python3
"""
Scrape toutes les pages de règles de https://www.aidedd.org/regles/
(sauf listes de sorts/monstres/objets déjà gérées par les autres scripts)
et génère un fichier Markdown par page dans le vault Obsidian.
"""

import requests
import re
import os
import time
import unicodedata
from bs4 import BeautifulSoup, NavigableString, Tag

BASE_URL = "https://www.aidedd.org"

# Pages à scraper → (url, chemin de sortie dans le vault)
PAGES = [
    # Manuel du Joueur
    ("https://www.aidedd.org/regles/creation-de-perso/",  "Livres/Manuel du Joueur/Création de personnage.md"),
    ("https://www.aidedd.org/regles/historiques/",         "Livres/Manuel du Joueur/Historiques.md"),
    ("https://www.aidedd.org/regles/equipement/",          "Livres/Manuel du Joueur/Équipement.md"),
    ("https://www.aidedd.org/regles/personnalisation/",    "Livres/Manuel du Joueur/Personnalisation.md"),
    ("https://www.aidedd.org/regles/caracteristiques/",    "Livres/Manuel du Joueur/Caractéristiques.md"),
    ("https://www.aidedd.org/regles/aventure/",            "Livres/Manuel du Joueur/Aventure.md"),
    ("https://www.aidedd.org/regles/combat/",              "Livres/Manuel du Joueur/Combat.md"),
    ("https://www.aidedd.org/regles/magie/",               "Livres/Manuel du Joueur/Incantations.md"),
    ("https://www.aidedd.org/regles/etats/",               "Livres/Manuel du Joueur/États.md"),
    # Manuel des Monstres
    ("https://www.aidedd.org/regles/monstres/",            "Livres/Manuel des Monstres/Lire un bloc de stats.md"),
    # Manuel du Maître
    ("https://www.aidedd.org/regles/rencontres/",          "Livres/Manuel du Maître/Rencontres.md"),
    ("https://www.aidedd.org/regles/objets-magiques/",     "Livres/Manuel du Maître/Règles Objets Magiques.md"),
    ("https://www.aidedd.org/regles/pieges/",              "Livres/Manuel du Maître/Pièges.md"),
    ("https://www.aidedd.org/regles/temps-morts/",         "Livres/Manuel du Maître/Temps morts.md"),
    ("https://www.aidedd.org/regles/objets/",              "Livres/Manuel du Maître/Objets.md"),
    ("https://www.aidedd.org/regles/maladies/",            "Livres/Manuel du Maître/Maladies.md"),
    ("https://www.aidedd.org/regles/poisons/",             "Livres/Manuel du Maître/Poisons.md"),
    ("https://www.aidedd.org/regles/folie/",               "Livres/Manuel du Maître/Folie.md"),
    # Xanathar's Guide
    ("https://www.aidedd.org/regles/pieges-xgte/",         "Livres/Xanathar/Pièges (Xanathar).md"),
    ("https://www.aidedd.org/regles/temps-morts-xgte/",    "Livres/Xanathar/Temps morts (Xanathar).md"),
    # Essentials Kit
    ("https://www.aidedd.org/regles/comparses/",           "Livres/Essentials Kit/Comparses.md"),
]

# Source associée à chaque livre
SOURCE_MAP = {
    "Manuel du Joueur":    "Manuel du Joueur",
    "Manuel des Monstres": "Manuel des Monstres",
    "Manuel du Maître":    "Manuel du Maître",
    "Xanathar":            "Le Guide de Xanathar",
    "Essentials Kit":      "D&D Essentials Kit",
}

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; vault-builder/1.0)"}


# ─────────────────────────────────────────────
#  UTILITAIRES
# ─────────────────────────────────────────────

def clean(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.encoding = "utf-8"
    return BeautifulSoup(r.text, "html.parser")


def source_from_path(out_path):
    for folder, source in SOURCE_MAP.items():
        if folder in out_path:
            return source
    return ""


# ─────────────────────────────────────────────
#  CONVERTISSEUR HTML → MARKDOWN
# ─────────────────────────────────────────────

def html_to_md(tag):
    """Convertit récursivement un tag BS4 en Markdown."""
    if isinstance(tag, NavigableString):
        return str(tag)

    name = tag.name
    if name is None:
        return ""

    children_md = "".join(html_to_md(c) for c in tag.children)
    children_md_clean = children_md.strip()

    if name in ["script", "style", "nav", "header", "footer"]:
        return ""

    if name == "h1":
        return f"\n# {children_md_clean}\n\n"
    if name == "h2":
        return f"\n## {children_md_clean}\n\n"
    if name == "h3":
        return f"\n### {children_md_clean}\n\n"
    if name == "h4":
        return f"\n#### {children_md_clean}\n\n"
    if name == "h5":
        return f"\n##### {children_md_clean}\n\n"

    if name == "p":
        if not children_md_clean:
            return ""
        return f"\n{children_md_clean}\n"

    if name == "br":
        return "\n"

    if name in ["strong", "b"]:
        return f"**{children_md_clean}**"

    if name in ["em", "i"]:
        return f"*{children_md_clean}*"

    if name == "a":
        href = tag.get("href", "")
        text = children_md_clean
        if not text:
            return ""
        if href and href.startswith("http"):
            return f"[{text}]({href})"
        return text

    if name == "ul":
        items = []
        for li in tag.find_all("li", recursive=False):
            li_md = "".join(html_to_md(c) for c in li.children).strip()
            items.append(f"- {li_md}")
        return "\n" + "\n".join(items) + "\n"

    if name == "ol":
        items = []
        for n, li in enumerate(tag.find_all("li", recursive=False), 1):
            li_md = "".join(html_to_md(c) for c in li.children).strip()
            items.append(f"{n}. {li_md}")
        return "\n" + "\n".join(items) + "\n"

    if name == "li":
        return children_md_clean

    if name == "table":
        return _table_to_md(tag)

    if name == "blockquote":
        lines = children_md_clean.split("\n")
        return "\n" + "\n".join(f"> {l}" for l in lines if l.strip()) + "\n"

    if name == "hr":
        return "\n---\n"

    if name == "img":
        return ""  # on ignore les images

    if name in ["div", "section", "article", "main", "span"]:
        return children_md

    # Tout le reste : juste le contenu
    return children_md


def _table_to_md(table):
    """Convertit une table HTML en tableau Markdown."""
    rows = []
    for tr in table.find_all("tr"):
        cells = []
        for cell in tr.find_all(["th", "td"]):
            txt = clean(cell.get_text(" "))
            cells.append(txt)
        if cells:
            rows.append(cells)

    if not rows:
        return ""

    # Normaliser le nombre de colonnes
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]

    # En-tête = première ligne
    header = rows[0]
    separator = ["---"] * ncols
    md = "\n"
    md += "| " + " | ".join(header) + " |\n"
    md += "| " + " | ".join(separator) + " |\n"
    for row in rows[1:]:
        md += "| " + " | ".join(row) + " |\n"
    md += "\n"
    return md


# ─────────────────────────────────────────────
#  PARSER UNE PAGE DE RÈGLES
# ─────────────────────────────────────────────

# Sélecteurs CSS pour le contenu principal (dans l'ordre de priorité)
CONTENT_SELECTORS = [
    ("div", "description"),   # div.description — contenu principal sur aidedd
    ("div", "col1"),          # div.col1 — colonne principale
    ("div", "content"),
    ("div", "main"),
    ("article", None),
    ("main", None),
]

# Blocs à supprimer du contenu (navigation, breadcrumb, etc.)
REMOVE_SELECTORS = [
    ("nav", None),
    ("div", "menu"),
    ("div", "nav"),
    ("ol", "breadcrumb"),    # fil d'Ariane souvent en <ol>
    ("div", "trad"),         # lien vers version anglaise
    ("div", "noprint"),
    ("div", "orange"),       # séparateurs décoratifs
    ("div", "col2"),         # colonne image (droite)
    ("div", "pub"),          # publicités
]

# Patterns à supprimer du texte final (navigation, mentions légales…)
STRIP_PATTERNS = [
    r"^AideDD\s*$",
    r"^D&D 5\s*$",
    r"^Règles 20\d{2}\s*$",
    r"^Aides de jeu\s*$",
    r"^Univers\s*$",
    r"^Forum\s*$",
    r"^English\s*$",
    r"^Site\s*$",
    r"Donjons et Dragons 5",
    r"↳",
]


def parse_regle(url, out_path):
    soup = fetch(url)

    # Supprimer les blocs parasites
    for tag_name, cls in REMOVE_SELECTORS:
        for el in soup.find_all(tag_name, class_=cls) if cls else soup.find_all(tag_name):
            el.decompose()

    # Trouver le contenu principal
    content_tag = None
    for tag_name, cls in CONTENT_SELECTORS:
        content_tag = soup.find(tag_name, class_=cls) if cls else soup.find(tag_name)
        if content_tag:
            break
    if not content_tag:
        content_tag = soup.body

    # Extraire le titre h1
    h1 = content_tag.find("h1") if content_tag else soup.find("h1")
    titre = clean(h1.get_text()) if h1 else os.path.splitext(os.path.basename(out_path))[0]

    # Convertir en Markdown
    raw_md = html_to_md(content_tag) if content_tag else ""

    # Nettoyer : supprimer les lignes parasites
    lines = raw_md.split("\n")
    clean_lines = []
    for line in lines:
        stripped = line.strip()
        skip = False
        for pat in STRIP_PATTERNS:
            if re.search(pat, stripped):
                skip = True
                break
        if not skip:
            clean_lines.append(line)
    raw_md = "\n".join(clean_lines)

    # Supprimer les blocs de lignes vides excessifs (> 2)
    raw_md = re.sub(r"\n{3,}", "\n\n", raw_md).strip()

    # Source
    source = source_from_path(out_path)

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: regle\n"
    fm += f"titre: \"{titre}\"\n"
    fm += f"source: \"{source}\"\n" if source else ""
    fm += f"url: \"{url}\"\n"
    fm += f"tags: [regle]\n"
    fm += "---\n\n"

    footer = f"\n\n---\n\n*Source : [{source}]({url})*\n" if source else f"\n\n---\n\n*[Source]({url})*\n"

    return fm + raw_md + footer, titre


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    errors = []

    for url, out_path in PAGES:
        # Créer les dossiers si besoin
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        if os.path.exists(out_path):
            print(f"✓ déjà fait : {out_path}")
            continue

        try:
            content, titre = parse_regle(url, out_path)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"✓ {titre} → {out_path}")
        except Exception as e:
            print(f"✗ ERREUR {url}: {e}")
            errors.append((url, out_path, str(e)))

        time.sleep(0.5)

    print(f"\nTerminé ! {len(PAGES) - len(errors)}/{len(PAGES)} pages générées.")
    if errors:
        print(f"\n{len(errors)} erreurs :")
        for url, path, err in errors:
            print(f"  ✗ {path}: {err}")


if __name__ == "__main__":
    main()