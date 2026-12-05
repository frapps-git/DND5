#!/usr/bin/env python3
"""
Scrape tous les monstres de https://www.aidedd.org/regles/liste-monstres/
et génère un fichier Markdown par monstre + un index Monstres.md
"""

import requests
import re
import os
import time
import unicodedata
from bs4 import BeautifulSoup
BASE_URL    = "https://www.aidedd.org"
LIST_URL    = "https://www.aidedd.org/regles/liste-monstres/"
MONSTER_URL = "https://www.aidedd.org/dnd/monstres.php?vf="

OUT = "./Livres/Manuel des Monstres/Monstres/"  # ← modifie vers ton vault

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


def clean(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.encoding = "utf-8"
    return BeautifulSoup(r.text, "html.parser")


# ─────────────────────────────────────────────
#  LISTE DES MONSTRES
# ─────────────────────────────────────────────

def get_all_monster_links():
    soup = fetch(LIST_URL)
    monsters = []
    seen = set()

    for a in soup.find_all("a", href=True):
        href = a["href"]
        # URLs du type /dnd/monstres.php?vf=slug ou monstres.php?vf=slug
        m = re.search(r"monstres\.php\?vf=(.+)", href)
        if m:
            slug = m.group(1)
            name = clean(a.get_text())
            if not name:
                continue
            full_url = MONSTER_URL + name.lower()
            if slug not in seen:
                seen.add(slug)
                monsters.append({"name": name, "slug": slug, "url": full_url})

    return monsters


# ─────────────────────────────────────────────
#  PARSER UN MONSTRE
# ─────────────────────────────────────────────

def parse_monstre(url, name, slug):
    soup = fetch(url)

    for tag in soup.select("nav, footer, .breadcrumb, ol, script, style, header"):
        tag.decompose()

    # Titre
    h1 = soup.find("h1")
    titre = clean(h1.get_text()) if h1 else name

    main = (soup.find("div", class_=re.compile(r"(bloc|stat|monster|content|main)", re.I))
            or soup.find("main") or soup.find("article") or soup.body)

    # Récupérer tout le texte structuré
    all_text = []
    for tag in main.find_all(["p", "div", "li", "h2", "h3", "table", "tr"]):
        if tag.find_parent(["li", "p"]):
            continue
        txt = clean(tag.get_text(" "))
        if txt:
            all_text.append((tag.name, txt, tag))

    # Champs principaux (chercher dans tout le texte)
    full_text = " ".join(t for _, t, _ in all_text)

    def extract(pattern, text=full_text):
        m = re.search(pattern, text, re.I)
        return clean(m.group(1)) if m else ""

    fp        = extract(r"FP\s*[:\-]?\s*([0-9/]+)")
    type_     = extract(r"Type\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    taille    = extract(r"Taille\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    alignement= extract(r"Alignement\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    ca        = extract(r"CA\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    pv        = extract(r"PV\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    vitesse   = extract(r"Vitesse\s*[:\-]\s*([^\n\|]+?)(?:\s*[\|\n]|$)")
    langues   = extract(r"Langues?\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")
    sens      = extract(r"Sens\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")
    saves     = extract(r"Jets de sauvegarde\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")
    compet    = extract(r"Compétences\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")
    resist    = extract(r"Résistances\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")
    immunit   = extract(r"Immunités\s*[:\-]\s*([^\n]+?)(?:\s*[\|\n]|$)")

    # Caractéristiques FOR/DEX/CON/INT/SAG/CHA
    stats = {}
    for stat in ["FOR", "DEX", "CON", "INT", "SAG", "CHA"]:
        m = re.search(rf"{stat}\s*[:\|]?\s*(\d+)", full_text)
        stats[stat] = m.group(1) if m else "10"

    # Sections : Capacités spéciales, Actions, Réactions, Actions légendaires
    sections = {}
    current = None
    current_items = []

    section_keys = ["capacités spéciales", "actions", "réactions",
                    "actions légendaires", "actions bonus", "repaire"]

    for tag_name, txt, tag in all_text:
        tl = txt.lower().strip(":")
        if tl in section_keys:
            if current:
                sections[current] = current_items[:]
            current = tl
            current_items = []
        elif current:
            if tag_name == "li" or (tag_name in ["p", "div"] and len(txt) > 10):
                # Chercher nom en gras
                bold = tag.find(["strong", "b"])
                if bold:
                    bold_txt = clean(bold.get_text())
                    reste = txt[len(bold_txt):].strip().lstrip(".").strip()
                    current_items.append(f"***{bold_txt}.*** {reste}")
                else:
                    current_items.append(txt)

    if current:
        sections[current] = current_items

    # FP numérique pour tri
    fp_num = 0
    if fp:
        if "/" in fp:
            parts = fp.split("/")
            try:
                fp_num = int(parts[0]) / int(parts[1])
            except:
                fp_num = 0
        else:
            try:
                fp_num = float(fp)
            except:
                fp_num = 0

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: monstre\n"
    fm += f"nom: {yaml_str(titre)}\n"
    fm += f"fp: {yaml_str(fp)}\n" if fp else "fp: \"\"\n"
    fm += f"fp_num: {fp_num}\n"
    fm += f"type_monstre: {yaml_str(type_)}\n" if type_ else ""
    fm += f"taille: {yaml_str(taille)}\n" if taille else ""
    fm += f"alignement: {yaml_str(alignement)}\n" if alignement else ""
    fm += f"ca: {yaml_str(ca)}\n" if ca else ""
    fm += f"pv: {yaml_str(pv)}\n" if pv else ""
    fm += f"vitesse: {yaml_str(vitesse)}\n" if vitesse else ""
    fm += f"tags: [monstre]\n"
    fm += "---\n"

    # ── Corps ──
    body = f"# {titre}\n\n"

    # Ligne type
    type_line_parts = []
    if taille: type_line_parts.append(taille)
    if type_: type_line_parts.append(type_)
    if alignement: type_line_parts.append(alignement)
    if type_line_parts:
        body += f"*{', '.join(type_line_parts)}*\n\n"

    # Bloc stats de base
    body += f"**FP :** {fp}  \n" if fp else ""
    body += f"**Classe d'armure :** {ca}  \n" if ca else ""
    body += f"**Points de vie :** {pv}  \n" if pv else ""
    body += f"**Vitesse :** {vitesse}  \n" if vitesse else ""
    body += "\n---\n\n"

    # Tableau caractéristiques
    body += "| FOR | DEX | CON | INT | SAG | CHA |\n"
    body += "|-----|-----|-----|-----|-----|-----|\n"
    vals = [stats.get(s, "10") for s in ["FOR", "DEX", "CON", "INT", "SAG", "CHA"]]
    mods = []
    for v in vals:
        try:
            mod = (int(v) - 10) // 2
            mods.append(f"+{mod}" if mod >= 0 else str(mod))
        except:
            mods.append("+0")
    body += "| " + " | ".join(f"{v} ({m})" for v, m in zip(vals, mods)) + " |\n\n"
    body += "---\n\n"

    # Champs complémentaires
    if saves:   body += f"**Jets de sauvegarde :** {saves}  \n"
    if compet:  body += f"**Compétences :** {compet}  \n"
    if resist:  body += f"**Résistances :** {resist}  \n"
    if immunit: body += f"**Immunités :** {immunit}  \n"
    if sens:    body += f"**Sens :** {sens}  \n"
    if langues: body += f"**Langues :** {langues}  \n"
    if any([saves, compet, resist, immunit, sens, langues]):
        body += "\n---\n\n"

    # Sections d'actions
    section_labels = {
        "capacités spéciales": "Capacités spéciales",
        "actions":             "Actions",
        "actions bonus":       "Actions bonus",
        "réactions":           "Réactions",
        "actions légendaires": "Actions légendaires",
        "repaire":             "Actions de repaire",
    }
    for key, label in section_labels.items():
        if key in sections and sections[key]:
            body += f"## {label}\n\n"
            for item in sections[key]:
                body += item + "\n\n"

    body += "---\n\n"
    body += f"*Voir aussi : [[Livres/Manuel des Monstres/Manuel des Monstres|Manuel des Monstres]]*\n"

    return fm + "\n" + body, {
        "name": name, "slug": slugify(name),
        "fp": fp, "fp_num": fp_num,
        "type_": type_, "taille": taille, "alignement": alignement,
        "ca": ca, "pv": pv,
    }


# ─────────────────────────────────────────────
#  INDEX MONSTRES
# ─────────────────────────────────────────────

def build_index_monstres(monsters_data, out_root):
    # Trier par FP puis alphabétique
    monsters_data.sort(key=lambda m: (m["fp_num"], m["name"].lower()))

    md  = "---\ntype: index\ntags: [index, monstres]\n---\n\n"
    md += "# Manuel des Monstres\n\n"
    md += "> Index généré automatiquement depuis [aidedd.org](https://www.aidedd.org/regles/liste-monstres/)\n\n"

    # ── Par FP ──
    md += "## Par Facteur de Puissance\n\n"
    fp_groups = {}
    for m in monsters_data:
        fp_groups.setdefault(m["fp_num"], []).append(m)

    fp_labels = {0: "0 (sorts mineurs / FP 0)", 0.125: "1/8", 0.25: "1/4", 0.5: "1/2"}
    for fp_num in sorted(fp_groups.keys()):
        label = fp_labels.get(fp_num, str(int(fp_num)) if fp_num == int(fp_num) else str(fp_num))
        md += f"### FP {label}\n\n"
        for m in sorted(fp_groups[fp_num], key=lambda x: x["name"].lower()):
            type_str = f" · *{m['type_']}*" if m.get("type_") else ""
            md += f"- [[Monstres/{m['slug']}|{m['name']}]]{type_str}\n"
        md += "\n"

    # ── Alphabétique ──
    md += "## Index alphabétique\n\n"
    md += "| Monstre | FP | Type | Taille | CA | PV |\n"
    md += "|---------|-----|------|--------|----|----||\n"
    for m in sorted(monsters_data, key=lambda x: x["name"].lower()):
        link = f"[[Monstres/{m['slug']}|{m['name']}]]"
        md += f"| {link} | {m['fp']} | {m.get('type_','')} | {m.get('taille','')} | {m.get('ca','')} | {m.get('pv','')} |\n"

    index_path = os.path.join(out_root, "Manuel des Monstres.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"\n✓ Index généré : {index_path}")


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    os.makedirs(OUT, exist_ok=True)
    out_root = os.path.dirname(OUT.rstrip("/\\")) or "."

    print("Récupération de la liste des monstres...")
    monsters = get_all_monster_links()
    print(f"{len(monsters)} monstres trouvés.\n")

    if not monsters:
        print("⚠️  Aucun monstre trouvé. Vérifiez l'URL ou la structure de la page.")
        return

    errors = []
    monsters_data = []

    for i, m in enumerate(monsters, 1):
        name  = m["name"]
        slug  = m["slug"]
        url   = m["url"]
        fname = slugify(name) + ".md"
        fpath = os.path.join(OUT, fname)
        file_slug = slugify(name)

        if os.path.exists(fpath):
            print(f"[{i}/{len(monsters)}] ✓ déjà fait : {name}")
            # Lire métadonnées depuis le fichier
            meta = {"name": name, "slug": file_slug, "fp": "", "fp_num": 0,
                    "type_": "", "taille": "", "alignement": "", "ca": "", "pv": ""}
            with open(fpath, encoding="utf-8") as f:
                in_fm = False
                for line in f:
                    line = line.strip()
                    if line == "---":
                        if not in_fm: in_fm = True
                        else: break
                    if not in_fm: continue
                    for key in ["fp", "fp_num", "type_monstre", "taille", "alignement", "ca", "pv"]:
                        mm = re.match(rf"{key}:\s*(.+)", line)
                        if mm:
                            val = mm.group(1).strip().strip('"')
                            if key == "fp_num":
                                try: meta["fp_num"] = float(val)
                                except: pass
                            elif key == "type_monstre":
                                meta["type_"] = val
                            else:
                                meta[key] = val
            monsters_data.append(meta)
            continue

        try:
            content, meta = parse_monstre(url, name, slug)
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"[{i}/{len(monsters)}] ✓ {name} (FP {meta['fp']})")
            monsters_data.append(meta)
        except Exception as e:
            print(f"[{i}/{len(monsters)}] ✗ ERREUR {name}: {e}")
            errors.append((name, url, str(e)))
            monsters_data.append({"name": name, "slug": file_slug, "fp": "", "fp_num": 0,
                                   "type_": "", "taille": "", "alignement": "", "ca": "", "pv": ""})

        time.sleep(0.5)

    # Générer l'index
    build_index_monstres(monsters_data, out_root)

    print(f"\nTerminé ! {len(monsters) - len(errors)}/{len(monsters)} monstres générés dans {OUT}")
    if errors:
        print(f"\n{len(errors)} erreurs :")
        for name, url, err in errors:
            print(f"  ✗ {name}: {err}")


if __name__ == "__main__":
    main()