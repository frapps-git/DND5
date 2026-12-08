#!/usr/bin/env python3
"""
Scrape tous les sorts de https://www.aidedd.org/spell/fr/
et génère un fichier Markdown par sort dans le dossier OUT.
"""

import requests
import re
import os
import time
import unicodedata
from bs4 import BeautifulSoup

BASE_URL = "https://www.aidedd.org"
LIST_URL = "https://www.aidedd.org/spell/fr/"
OUT = "./Sorts/"  # ← modifie ce chemin vers ton vault Obsidian

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; vault-builder/1.0)"}


def slugify(name):
    n = unicodedata.normalize("NFKD", name)
    n = "".join(c for c in n if not unicodedata.combining(c))
    n = re.sub(r"[^a-zA-Z0-9 \-/]", "", n)
    n = n.replace("/", "-").replace(" ", "-")
    n = re.sub(r"-+", "-", n).strip("-")
    return n


def parse_sort(url, name):
    r = requests.get(url, headers=HEADERS, timeout=15)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    # Supprimer les éléments de navigation/footer pour éviter le bruit
    for tag in soup.select("nav, footer, .breadcrumb, ol.breadcrumb, script, style"):
        tag.decompose()

    # ----- Titre -----
    h1 = soup.find("h1")
    titre = h1.get_text(strip=True) if h1 else name

    # ----- Zone principale du sort -----
    # Chercher le div principal contenant le contenu du sort
    main = soup.find("div", class_=re.compile(r"(spell|content|main|bloc|card)", re.I))
    if not main:
        main = soup.find("main") or soup.find("article") or soup.body

    # Récupérer tout le texte ligne par ligne (en utilisant les <br> et <p> comme séparateurs)
    lines = []
    for tag in main.find_all(["p", "div", "li", "h2", "h3"]):
        # Ignorer les balises imbriquées déjà traitées
        if tag.find_parent(["p"]):
            continue
        txt = tag.get_text(" ", strip=True)
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            lines.append((tag.name, txt, tag))

    # ----- Parser la ligne école/niveau/classes -----
    ecole = ""
    niveau = ""
    classes = []
    rituel = False
    incantation = ""
    portee = ""
    composantes = ""
    duree = ""
    desc_lines = []
    source = ""

    # Trouver la ligne "École de niveau N (Classes)"
    for tag_name, txt, tag in lines:
        m = re.match(
            r"(.+?)\s+de niveau\s+(\d+)\s*(\(rituel\))?\s*(?:\((.+?)\))?",
            txt, re.I
        )
        if m:
            ecole = m.group(1).strip()
            niveau = m.group(2).strip()
            rituel = bool(m.group(3))
            if m.group(4):
                classes = [c.strip() for c in m.group(4).split(",")]
            break

    # ----- Parser les champs du sort -----
    for tag_name, txt, tag in lines:
        # Chaque champ est "Label : valeur" ou "Label: valeur"
        m = re.match(r"Temps d.incantation\s*[:：]\s*(.+)", txt, re.I)
        if m:
            incantation = m.group(1).strip()
            continue
        m = re.match(r"Portée\s*[:：]\s*(.+)", txt, re.I)
        if m:
            portee = m.group(1).strip()
            continue
        m = re.match(r"Composantes\s*[:：]\s*(.+)", txt, re.I)
        if m:
            composantes = m.group(1).strip()
            continue
        m = re.match(r"Durée\s*[:：]\s*(.+)", txt, re.I)
        if m:
            duree = m.group(1).strip()
            continue

    # ----- Description -----
    # On prend le texte APRÈS les champs (incantation/portée/compo/durée)
    # et AVANT les liens EN/ES et le breadcrumb
    champs_found = 0
    desc_started = False
    skip_patterns = [
        r"\[EN\]", r"\[ES\]", r"Sorts D&D", r"›",
        r"Player.s Handbook", r"Unearthed Arcana", r"Arcana Unleashed",
        r"Forgotten Realms", r"Eberron"
    ]

    for tag_name, txt, tag in lines:
        # Compter les champs trouvés pour savoir quand commence la desc
        if re.match(r"(Temps d.incantation|Portée|Composantes|Durée)\s*[:：]", txt, re.I):
            champs_found += 1
            if champs_found == 4:
                desc_started = True
            continue

        if not desc_started:
            continue

        # Arrêter aux liens de navigation
        if any(re.search(p, txt, re.I) for p in skip_patterns):
            # Si c'est la source, la capturer
            if re.search(r"Player.s Handbook|Unearthed Arcana|Arcana Unleashed|Forgotten Realms|Eberron", txt, re.I):
                # Nettoyer : enlever les liens EN/ES et breadcrumb
                src = re.sub(r"\[.+?\]\(.+?\)", "", txt)
                src = re.sub(r"Sorts D&D.*", "", src)
                src = src.strip().rstrip("›").strip()
                if src:
                    source = src
            continue

        if txt:
            desc_lines.append((tag, txt))

    # ----- Construction des tags -----
    tags_list = ["sort", f"niveau-{niveau}"] if niveau else ["sort"]
    if rituel:
        tags_list.append("rituel")

    # Concentration dans la durée
    concentration = "oui" if duree and re.search(r"concentration", duree, re.I) else "non"

    # ----- École avec rituel -----
    ecole_yaml = ecole
    if rituel:
        ecole_yaml = f"{ecole} (rituel)"

    # ----- Frontmatter -----
    classes_yaml = "[" + ", ".join(f'"{c}"' for c in classes) + "]" if classes else "[]"
    tags_yaml = "[" + ", ".join(tags_list) + "]"

    # Nettoyer incantation pour yaml (enlever les deux-points problématiques)
    def yaml_str(s):
        if any(c in s for c in [":", "#", "[", "]", "{", "}", ","]):
            return f'"{s}"'
        return s

    fm = "---\n"
    fm += f"type: sort\n"
    fm += f"niveau: {niveau}\n" if niveau else "niveau: 0\n"
    fm += f"ecole: {yaml_str(ecole_yaml)}\n" if ecole else ""
    fm += f"classes: {classes_yaml}\n"
    fm += f"incantation: {yaml_str(incantation)}\n" if incantation else ""
    fm += f"portee: {yaml_str(portee)}\n" if portee else ""
    fm += f"composantes: {yaml_str(composantes)}\n" if composantes else ""
    fm += f"duree: {yaml_str(duree)}\n" if duree else ""
    fm += f"concentration: {concentration}\n"
    fm += f"tags: {tags_yaml}\n"
    fm += "---\n"

    # ----- Corps du document -----
    classes_str = f" ({', '.join(classes)})" if classes else ""
    ecole_ligne = ecole_yaml if ecole else ""
    ligne_type = f"*Niveau {niveau} · {ecole_ligne}{classes_str}*" if niveau else ""

    body = f"# {titre}\n\n"
    if ligne_type:
        body += ligne_type + "\n\n"
    body += f"**Classes :** {', '.join(classes)}  \n" if classes else ""
    body += f"**Incantation :** {incantation}  \n" if incantation else ""
    body += f"**Portée :** {portee}  \n" if portee else ""
    body += f"**Composantes :** {composantes}  \n" if composantes else ""
    body += f"**Durée :** {duree}\n" if duree else ""
    body += "\n---\n\n"
    body += "## Description\n\n"

    for tag, txt in desc_lines:
        # Sous-titres en gras (Agrandissement., Rapetissement., etc.)
        bold = tag.find("strong") or tag.find("b")
        if bold:
            sous = bold.get_text(strip=True).rstrip(".")
            reste = txt[len(bold.get_text(strip=True)):].strip().lstrip(".")
            if reste:
                body += f"\n**{sous}.** {reste}\n"
            else:
                body += f"\n**{sous}**\n"
        else:
            body += txt + "\n\n"

    if source:
        body += f"\n---\n\n*{source}*\n"

    body += "\n---\n\n*Voir aussi : [[Livres/Manuel du Joueur/Manuel du Joueur|Manuel du Joueur]]*\n"

    return fm + "\n" + body


def get_all_spell_links():
    r = requests.get(LIST_URL, headers=HEADERS, timeout=15)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    links = []
    for a in soup.select("table a"):
        href = a.get("href", "")
        if "/spell/fr/" in href and href.rstrip("/") != "/spell/fr":
            full_url = BASE_URL + href if href.startswith("/") else href
            links.append((a.get_text(strip=True), full_url))

    seen = set()
    unique = []
    for name, url in links:
        if url not in seen:
            seen.add(url)
            unique.append((name, url))
    return unique


def build_index(spells_data, out_root):
    """
    Génère Sorts.md à la racine (out_root) avec :
    - index par niveau (0 à 9)
    - index par classe
    - index par école
    Chaque sort est un wikilink vers son fichier dans Sorts/
    spells_data : liste de dict {name, niveau, ecole, classes, slug}
    """
    # Trier alphabétiquement
    spells_data.sort(key=lambda s: s["name"].lower())

    # ── Par niveau ──
    by_level = {}
    for s in spells_data:
        niv = s["niveau"] or "?"
        by_level.setdefault(niv, []).append(s)

    # ── Par classe ──
    by_class = {}
    for s in spells_data:
        for c in s["classes"]:
            by_class.setdefault(c, []).append(s)

    # ── Par école ──
    by_school = {}
    for s in spells_data:
        ec = s["ecole"] or "Inconnue"
        by_school.setdefault(ec, []).append(s)

    md = "---\ntype: index\ntags: [index, sorts]\n---\n\n"
    md += "# Sorts\n\n"
    md += "> Index généré automatiquement depuis [aidedd.org](https://www.aidedd.org/spell/fr/)\n\n"

    # ── Section par niveau ──
    md += "## Par niveau\n\n"
    for niv in sorted(by_level.keys(), key=lambda x: (int(x) if str(x).isdigit() else 99)):
        label = f"Tours (niveau {niv})" if str(niv).isdigit() and int(niv) == 0 else \
                f"Niveau {niv}" if str(niv).isdigit() else f"Niveau {niv}"
        if niv == "0":
            label = "Tours (sorts mineurs)"
        md += f"### {label}\n\n"
        for s in sorted(by_level[niv], key=lambda x: x["name"].lower()):
            ecole_str = f" · *{s['ecole']}*" if s["ecole"] else ""
            classes_str = f" · {', '.join(s['classes'])}" if s["classes"] else ""
            md += f"- [[Sorts/{s['slug']}|{s['name']}]]{ecole_str}{classes_str}\n"
        md += "\n"

    # ── Section par classe ──
    md += "## Par classe\n\n"
    for classe in sorted(by_class.keys()):
        md += f"### {classe}\n\n"
        for s in sorted(by_class[classe], key=lambda x: (int(x["niveau"]) if str(x["niveau"]).isdigit() else 99, x["name"].lower())):
            niv_str = f"niv. {s['niveau']} · " if s["niveau"] else ""
            md += f"- [[Sorts/{s['slug']}|{s['name']}]] · *{niv_str}{s['ecole']}*\n"
        md += "\n"

    # ── Section par école ──
    md += "## Par école\n\n"
    for ecole in sorted(by_school.keys()):
        md += f"### {ecole}\n\n"
        for s in sorted(by_school[ecole], key=lambda x: x["name"].lower()):
            niv_str = f"niv. {s['niveau']}" if s["niveau"] else "?"
            classes_str = f" · {', '.join(s['classes'])}" if s["classes"] else ""
            md += f"- [[Sorts/{s['slug']}|{s['name']}]] · *{niv_str}*{classes_str}\n"
        md += "\n"

    index_path = os.path.join(out_root, "Sorts.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"\n✓ Index généré : {index_path}")


def main():
    os.makedirs(OUT, exist_ok=True)
    # Dossier parent de Sorts/ = racine pour l'index
    out_root = os.path.dirname(OUT.rstrip("/\\")) or "."

    print("Récupération de la liste des sorts...")
    spells = get_all_spell_links()
    print(f"{len(spells)} sorts trouvés.\n")

    errors = []
    spells_data = []  # pour l'index

    for i, (name, url) in enumerate(spells, 1):
        filename = slugify(name) + ".md"
        filepath = os.path.join(OUT, filename)
        slug = slugify(name)

        # Lire le frontmatter existant si déjà scrappé
        if os.path.exists(filepath):
            print(f"[{i}/{len(spells)}] ✓ déjà fait : {name}")
            # Récupérer les métadonnées depuis le fichier existant
            meta = {"name": name, "slug": slug, "niveau": "", "ecole": "", "classes": []}
            with open(filepath, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    m = re.match(r"niveau:\s*(.+)", line)
                    if m: meta["niveau"] = m.group(1).strip()
                    m = re.match(r"ecole:\s*(.+)", line)
                    if m: meta["ecole"] = m.group(1).strip().strip('"')
                    m = re.match(r"classes:\s*\[(.+)\]", line)
                    if m:
                        meta["classes"] = [c.strip().strip('"') for c in m.group(1).split(",")]
                    if line == "---" and meta["niveau"]:
                        break
            spells_data.append(meta)
            continue

        try:
            content = parse_sort(url, name)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"[{i}/{len(spells)}] ✓ {name}")

            # Extraire métadonnées pour l'index
            meta = {"name": name, "slug": slug, "niveau": "", "ecole": "", "classes": []}
            for line in content.split("\n"):
                m = re.match(r"niveau:\s*(.+)", line)
                if m: meta["niveau"] = m.group(1).strip()
                m = re.match(r"ecole:\s*(.+)", line)
                if m: meta["ecole"] = m.group(1).strip().strip('"')
                m = re.match(r"classes:\s*\[(.+)\]", line)
                if m:
                    meta["classes"] = [c.strip().strip('"') for c in m.group(1).split(",")]
            spells_data.append(meta)

        except Exception as e:
            print(f"[{i}/{len(spells)}] ✗ ERREUR {name}: {e}")
            errors.append((name, url, str(e)))
            spells_data.append({"name": name, "slug": slug, "niveau": "", "ecole": "", "classes": []})

        time.sleep(0.6)

    # Générer l'index
    build_index(spells_data, out_root)

    print(f"\nTerminé ! {len(spells) - len(errors)} sorts générés dans {OUT}")
    if errors:
        print(f"{len(errors)} erreurs :")
        for name, url, err in errors:
            print(f"  - {name} ({url}): {err}")


if __name__ == "__main__":
    main()