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
            if href.startswith("http"):
                full_url = href
            elif href.startswith("/"):
                full_url = BASE_URL + href
            else:
                # href relatif comme "../dnd/monstres.php?vf=slug"
                full_url = "https://www.aidedd.org/dnd/monstres.php?vf=" + slug
            if slug not in seen:
                seen.add(slug)
                monsters.append({"name": name, "slug": slug, "url": full_url})

    return monsters


# ─────────────────────────────────────────────
#  PARSER UN MONSTRE
# ─────────────────────────────────────────────

def _segments_from_sansserif(sansserif):
    """
    Extrait les blocs de texte du div.sansSerif.
    Structure réelle aidedd.org :
      - noeuds texte bruts + <br> → capacités/actions (PAS des <p>)
      - div.rub  → séparateur de section ("Actions", "Réactions"...)
      - div.red / div.type → déjà traités, on skip
      - <p> → utilisé sur certaines fiches plus détaillées
    """
    sections = {}
    current_section = None   # None = capacités spéciales
    cap_speciales = []
    buf = []

    def flush_buf():
        txt = clean(" ".join(buf))
        buf.clear()
        if not txt or len(txt) < 3:
            return
        if current_section is None:
            cap_speciales.append(txt)
        else:
            sections.setdefault(current_section, []).append(txt)

    for node in sansserif.children:
        # Nœud texte brut
        if node.name is None:
            t = (node.string or "").strip()
            if t:
                buf.append(t)
            continue

        # <br> → fin de ligne
        if node.name == "br":
            flush_buf()
            continue

        # div.rub → nouvelle section
        if node.name == "div" and "rub" in node.get("class", []):
            flush_buf()
            current_section = clean(node.get_text()).lower()
            sections.setdefault(current_section, [])
            continue

        # div.red / div.type / div (svg, déco) → skip
        if node.name == "div":
            continue

        # <p> avec balises <strong><em> (fiches détaillées)
        if node.name == "p":
            flush_buf()
            txt = clean(node.get_text(" "))
            if txt and len(txt) >= 3:
                strong = node.find("strong")
                em_in_strong = strong.find("em") if strong else None
                if strong and em_in_strong:
                    nom = clean(strong.get_text()).rstrip(".")
                    reste = clean(node.get_text(" ")[len(strong.get_text()):]).lstrip(".").strip()
                    formatted = f"***{nom}.*** {reste}"
                elif strong:
                    nom = clean(strong.get_text()).rstrip(".")
                    reste = clean(node.get_text(" ")[len(strong.get_text()):]).lstrip(".").strip()
                    formatted = f"**{nom}.** {reste}"
                else:
                    formatted = txt
                if current_section is None:
                    cap_speciales.append(formatted)
                else:
                    sections.setdefault(current_section, []).append(formatted)
            continue

        # Tout autre tag inline (<strong>, <em>...) → concatène
        t = clean(node.get_text(" "))
        if t:
            buf.append(t)

    flush_buf()
    return cap_speciales, sections


def parse_monstre(url, name, slug):
    soup = fetch(url)

    # Titre
    h1 = soup.find("h1")
    titre = clean(h1.get_text()) if h1 else name

    # ── Type/taille/alignement : div.type ──
    type_div = soup.find("div", class_="type")
    type_line = clean(type_div.get_text()) if type_div else ""
    taille = alignement = type_ = ""
    m = re.match(r"(.+?)\s+de taille\s+(\w+),?\s*(.*)", type_line, re.I)
    if m:
        type_      = clean(m.group(1))
        taille     = clean(m.group(2))
        alignement = clean(m.group(3))
    else:
        type_ = type_line

    # ── Bloc rouge : div.red ──
    red = soup.find("div", class_="red")

    # On extrait le texte du div.red en excluant les div.carac (gérés séparément)
    # pour éviter que les stats polluent les regex
    red_copy = BeautifulSoup(str(red), "html.parser").find("div") if red else None
    if red_copy:
        for d in red_copy.find_all("div", class_="carac"):
            d.decompose()
    red_text = clean(red_copy.get_text(" ")) if red_copy else ""

    def extr(pattern, text=red_text):
        mm = re.search(pattern, text, re.I | re.DOTALL)
        return clean(mm.group(1)) if mm else ""

    ca        = extr(r"Classe d.armure\s+(.+?)(?=\s+Points de vie)")
    pv        = extr(r"Points de vie\s+(.+?)(?=\s+Vitesse)")
    vitesse   = extr(r"Vitesse\s+(.+?)(?=\s+Jets de sauvegarde|\s+Compétences|\s+Résistances|\s+Immunités|\s+Vulnérabilités|\s+Sens|\s+Langues|\s+Puissance|\Z)")
    saves     = extr(r"Jets de sauvegarde\s+(.+?)(?=\s+Compétences|\s+Résistances|\s+Immunités|\s+Sens|\Z)")
    compet    = extr(r"Compétences\s+(.+?)(?=\s+Résistances|\s+Immunités|\s+Vulnérabilités|\s+Sens|\s+Langues|\s+Puissance|\Z)")
    vulner    = extr(r"Vulnérabilités aux dégâts\s+(.+?)(?=\s+Résistances|\s+Immunités|\s+Sens|\Z)")
    resist    = extr(r"Résistances aux dégâts\s+(.+?)(?=\s+Immunités|\s+Sens|\s+Langues|\s+Puissance|\Z)")
    immunit_d = extr(r"Immunités aux dégâts\s+(.+?)(?=\s+Immunités aux états|\s+Sens|\s+Langues|\s+Puissance|\Z)")
    immunit_e = extr(r"Immunités aux états\s+(.+?)(?=\s+Sens|\s+Langues|\s+Puissance|\Z)")
    sens      = extr(r"Sens\s+(.+?)(?=\s+Langues|\s+Puissance|\Z)")
    langues   = extr(r"Langues\s+(.+?)(?=\s+Puissance|\Z)")
    fp_raw    = extr(r"Puissance\s+([0-9/]+)")
    bonus_m   = extr(r"Bonus de maîtrise\s+\+?(\d+)")

    # ── Caractéristiques : div.carac ──
    stat_order = ["FOR", "DEX", "CON", "INT", "SAG", "CHA"]
    stats = {}
    carac_divs = red.find_all("div", class_="carac") if red else []
    for i, div in enumerate(carac_divs):
        if i >= 6:
            break
        txt = clean(div.get_text(" "))
        mm = re.search(r"(\d+)\s*\([+-]\d+\)", txt)
        if mm:
            stats[stat_order[i]] = mm.group(1)
        else:
            mm2 = re.search(r"\b(\d+)\b", txt)
            if mm2:
                stats[stat_order[i]] = mm2.group(1)
    # Fallback
    for stat in stat_order:
        if stat not in stats:
            stats[stat] = "10"

    # ── Capacités & sections : div.sansSerif ──
    cap_speciales = []
    sections = {}
    sansserif = soup.find("div", class_="sansSerif")
    if sansserif:
        cap_speciales, sections = _segments_from_sansserif(sansserif)

    # Source
    source_div = soup.find("div", class_="source")
    source = clean(source_div.get_text()) if source_div else ""

    # ── FP numérique pour tri ──
    fp_num = 0
    if fp_raw:
        if "/" in fp_raw:
            parts = fp_raw.split("/")
            try: fp_num = int(parts[0]) / int(parts[1])
            except: fp_num = 0
        else:
            try: fp_num = float(fp_raw)
            except: fp_num = 0

    # ── Frontmatter ──
    fm  = "---\n"
    fm += f"type: monstre\n"
    fm += f"nom: {yaml_str(titre)}\n"
    fm += f"fp: {yaml_str(fp_raw)}\n" if fp_raw else "fp: \"\"\n"
    fm += f"fp_num: {fp_num}\n"
    fm += f"type_monstre: {yaml_str(type_)}\n" if type_ else ""
    fm += f"taille: {yaml_str(taille)}\n" if taille else ""
    fm += f"alignement: {yaml_str(alignement)}\n" if alignement else ""
    fm += f"ca: {yaml_str(ca)}\n" if ca else ""
    fm += f"pv: {yaml_str(pv)}\n" if pv else ""
    fm += f"vitesse: {yaml_str(vitesse)}\n" if vitesse else ""
    fm += f"source: {yaml_str(source)}\n" if source else ""
    fm += f"tags: [monstre]\n"
    fm += "---\n"

    # ── Corps ──
    body = f"# {titre}\n\n"

    # Ligne type/taille/alignement
    if type_line:
        body += f"*{type_line}*\n\n"

    # Bloc stats de base
    body += f"**Classe d'armure :** {ca}  \n" if ca else ""
    body += f"**Points de vie :** {pv}  \n" if pv else ""
    body += f"**Vitesse :** {vitesse}  \n" if vitesse else ""
    body += "\n---\n\n"

    # Tableau caractéristiques
    body += "| FOR | DEX | CON | INT | SAG | CHA |\n"
    body += "|-----|-----|-----|-----|-----|-----|\n"
    vals = [stats.get(s, "10") for s in stat_order]
    mods = []
    for v in vals:
        try:
            mod = (int(v) - 10) // 2
            mods.append(f"+{mod}" if mod >= 0 else str(mod))
        except:
            mods.append("+0")
    body += "| " + " | ".join(f"{v} ({md})" for v, md in zip(vals, mods)) + " |\n\n"
    body += "---\n\n"

    # Champs complémentaires
    if saves:     body += f"**Jets de sauvegarde :** {saves}  \n"
    if compet:    body += f"**Compétences :** {compet}  \n"
    if resist:    body += f"**Résistances aux dégâts :** {resist}  \n"
    if immunit_d: body += f"**Immunités aux dégâts :** {immunit_d}  \n"
    if immunit_e: body += f"**Immunités aux états :** {immunit_e}  \n"
    if sens:      body += f"**Sens :** {sens}  \n"
    if langues:   body += f"**Langues :** {langues}  \n"
    fp_line = f"**Puissance :** {fp_raw}" if fp_raw else ""
    bm_line = f"&emsp;**Bonus de maîtrise :** +{bonus_m}" if bonus_m else ""
    body += fp_line + bm_line + "  \n" if fp_line else ""
    if any([saves, compet, resist, immunit_d, immunit_e, sens, langues, fp_raw]):
        body += "\n---\n\n"

    # Capacités spéciales (avant les rubriques)
    if cap_speciales:
        body += "## Capacités spéciales\n\n"
        for item in cap_speciales:
            body += item + "\n\n"

    # Sections d'actions
    section_labels = {
        "actions":             "Actions",
        "actions bonus":       "Actions bonus",
        "réactions":           "Réactions",
        "actions légendaires": "Actions légendaires",
        "actions de repaire":  "Actions de repaire",
        "repaire":             "Actions de repaire",
    }
    for key, label in section_labels.items():
        if key in sections and sections[key]:
            body += f"## {label}\n\n"
            for item in sections[key]:
                body += item + "\n\n"

    if source:
        body += f"---\n\n*{source}*\n\n"
    body += "---\n\n"
    body += f"*Voir aussi : [[Livres/Manuel des Monstres/Manuel des Monstres|Manuel des Monstres]]*\n"

    return fm + "\n" + body, {
        "name": name, "slug": slugify(name),
        "fp": fp_raw, "fp_num": fp_num,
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
    md += "|---------|-----|------|--------|----|----||\n".replace("||", "|")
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