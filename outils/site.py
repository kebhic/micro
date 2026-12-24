"""Construit le portail à partir de donnees/ et des livres déjà convertis.

    python3 outils/site.py

Relancer après chaque ajout : volume (donnees/disponibles.yml), nouveauté
(donnees/journal.yml), livre (outils/livre_web.py).
"""
import csv, html, json, re, subprocess
from pathlib import Path
import yaml
from bs4 import BeautifulSoup

R = Path(__file__).resolve().parent.parent
D = R / "donnees"
e = html.escape
SERIES = {"A": ("Histoire et fondements", "D'où vient la théorie, et ce qu'elle a vraiment démontré"),
          "B": ("Mathématiques", "Les outils, chacun attaché à l'usage qui le rend nécessaire"),
          "C": ("Microéconomie", "Le corps de la théorie, avec ses démonstrations"),
          "D": ("Théories spécialisées", "Jeux, information, contrats, choix social, conception de marchés"),
          "E": ("Microéconométrie", "Du modèle aux données, et retour"),
          "F": ("Exercices et annales", "S'entraîner, volume par volume"),
          "G": ("Applications", "Études complètes sur données publiques, en R et en Python")}
NIV = ["L1", "L2", "L3", "Master", "Doctorat"]


def ico(d):
    return f'<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


ICO = {
    "catalogue": ico('<path d="M6 34h28"/><rect x="8" y="9" width="6" height="25"/><rect x="14" y="14" width="5" height="20"/><path d="M22 33l5-23 6 1.400-5 22z"/>'),
    "parcours": ico('<circle cx="8" cy="31" r="3.500"/><circle cx="20" cy="18" r="3.500"/><circle cx="32" cy="8" r="3.500"/><circle cx="32" cy="29" r="3.500"/><path d="M10.500 28.500l7-8M22.500 15.500l7-5.500M22.800 20.500l6.400 6"/>'),
    "labo": ico('<path d="M6 6v28h28"/><path d="M10 12c4 10 11 15 22 17"/><path d="M10 30C20 28 27 20 31 9"/><circle cx="21.500" cy="23.500" r="3" fill="currentColor"/>'),
    "enonces": ico('<circle cx="17" cy="17" r="10.500"/><path d="M25 25l9 9M12.500 17h9M17 12.500v9"/>'),
    "histoire": ico('<path d="M5 20h30"/><circle cx="10" cy="20" r="3" fill="currentColor"/><circle cx="22" cy="20" r="3" fill="currentColor"/><circle cx="32" cy="20" r="3" fill="currentColor"/><path d="M10 14V8M22 26v6M32 14V8"/>'),
    "classe": ico('<rect x="5" y="7" width="30" height="20"/><path d="M20 27v7M13 34h14M10 22l6-7 5 4 8-8"/>'),
    "code": ico('<path d="M13 12l-8 8 8 8M27 12l8 8-8 8M23 8l-6 24"/>'),
    "biblio": ico('<path d="M20 10c-4-3-9-3.500-14-3v24c5-.500 10 0 14 3 4-3 9-3.500 14-3V7c-5-.500-10 0-14 3zM20 10v24"/>'),
}
NAV = [("catalogue.html", "Catalogue"), ("parcours.html", "Parcours"), ("enonces.html", "Énoncés"), ("laboratoire.html", "Laboratoire"),
       ("classe.html", "En classe"), ("histoire.html", "Histoire"), ("codes.html", "R et Python"), ("bibliographie.html", "Références")]


def page(chemin, titre, desc, corps, scripts=(), actif=None):
    h = "../" * chemin.count("/")
    nav = "".join(f'<li><a href="{h}{u}"{" aria-current=page" if u == (actif or chemin) else ""}>{t}</a></li>' for u, t in NAV)
    s = "".join(f'<script src="{h}assets/{x}" defer></script>' for x in ("site.js", *scripts))
    t = titre if chemin == "index.html" else f"{titre} · Bibliothèque de microéconomie"
    (R / chemin).parent.mkdir(exist_ok=True)
    if "MathJax" not in corps:  # formules courtes hors MathJax : \\(n\\) devient n en italique
        corps = corps.replace(r"\\(\\mathbb{R}^n\\)".replace("\\\\", "\\"), "ℝ<sup><i>n</i></sup>")
        corps = re.sub(r"\\\((\w)\\\)", r"<i>\1</i>", corps)
    corps = "".join(x if x.startswith("<") else re.sub(r" ([:;?!»])|(«) ", lambda m: "\u00a0" + m[1] if m[1] else "«\u00a0", x) for x in re.split(r"(<script.*?</script>|<[^>]+>)", corps, flags=re.S))
    (R / chemin).write_text(f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:locale" content="fr_FR">
<link rel="icon" href="{h}assets/icone.svg" type="image/svg+xml"><link rel="stylesheet" href="{h}assets/site.css">{s}</head>
<body><a class="saut" href="#contenu">Aller au contenu</a>
<header class="tete"><div class="cadre"><a class="marque" href="{h}index.html">{(R / 'assets/icone.svg').read_text().strip()}<span>Bibliothèque<br>de microéconomie</span></a>
<button class="btn menu" type="button" aria-expanded="false">Menu</button><nav aria-label="Rubriques"><ul>{nav}</ul></nav></div></header>
<main id="contenu">{corps}</main>
<footer class="pied"><div class="cadre"><p><b>Hicham Kebieche</b><br>Faculté des sciences économiques, commerciales et des sciences de gestion, Université Abderrahmane Mira de Béjaïa</p>
<p>Les nombres des exemples et des exercices sont fictifs, sauf mention d'une source.<br><a href="{h}apropos.html">À propos, méthode et sources</a></p></div></footer></body></html>
""")


# ---------------------------------------------------------------- données
dispo = yaml.safe_load((D / "disponibles.yml").read_text())
apports = json.loads((D / "apports.json").read_text())
vols = {}
for r in csv.DictReader(open(D / "volumes.csv")):
    c = r["code"]; d = dispo.get(c, {})
    vols[c] = {**r, "apport": apports.get(c, ""), "pre": r["prerequis"].split(), "ali": r["alimente"].split(), "rang": int(r["rang"]), **d,
               "la": bool(d), "url": f"volumes/{d.get('code', c.lower())}.html"}
vols["B1"]["attente"] = "bientôt en ligne"
vols["B1b"] = {"code": "B1+", "serie": "B", "niveau": "L1", "rang": 1, "pre": ["B1"], "ali": [], "apport": "", "la": True, **dispo["B1b"], "url": "volumes/complements.html"}


def npages(pdf):
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", R / "pdf" / pdf], capture_output=True, text=True).stdout)[1])


for v in vols.values():
    if v.get("pdf"):
        v["pages"] = npages(v["pdf"]); v["mo"] = (R / "pdf" / v["pdf"]).stat().st_size / 1e6
cote = lambda c: "B1+" if c == "B1b" else c
fr = lambda x: f"{x:,}".replace(",", " ")

# ---------------------------------------------------------------- énoncés et chapitres, lus dans les livres convertis
enonces, chapitres, gens = [], {}, []
for c, v in vols.items():
    w = v.get("web")
    if not w: continue
    acc = BeautifulSoup((R / "livres" / w / "index.html").read_text(), "html.parser")
    titre_v = v["titre"].split(" : ")[0]
    L, partie = [], ""
    for li in acc.select("#quarto-sidebar .sidebar-item"):
        if "sidebar-item-section" in li.get("class", []):
            partie = li.select_one(".menu-text").get_text(" ", strip=True); continue
        a = li.select_one("a.sidebar-item-text"); u = a["href"].lstrip("./")
        n = a.select_one(".chapter-number"); t = a.select_one(".chapter-title")
        L.append({"u": u, "n": n.get_text(strip=True) if n else "", "t": (t or a).get_text(" ", strip=True), "partie": partie})
    for ch in L:
        s = BeautifulSoup((R / "livres" / w / ch["u"]).read_text(), "html.parser"); nb = {}
        for d in s.select("div.theorem[id]"):
            g = d["id"][:3]
            tt = d.select_one(".theorem-title")
            if g not in ("def", "thm", "prp", "lem", "cor", "exm", "exr") or not tt: continue
            brut = " ".join(tt.get_text(" ", strip=True).split()); m = re.match(r"\S+\s+([\w.]+)\s*(?:\((.*)\))?$", brut)
            if not m: continue
            nb[g] = nb.get(g, 0) + 1
            tx = re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", " ", " ".join(d.get_text(" ", strip=True).split())[len(brut):], flags=re.S)
            tx = re.sub(r"\s+", " ", tx).strip()[:170]
            enonces.append({"g": g, "n": m[1], "t": re.sub(r"\s+([,.)])", r"\1", m[2] or "Sans titre").replace("\\(", "").replace("\\)", ""), "u": f"livres/{w}/{ch['u']}#{d['id']}", "v": titre_v, "x": tx, "c": ("chapitre " if ch["n"].isdigit() else "annexe ") + ch["n"]})
        ch["nb"] = nb; ch["fig"] = len(s.select("div[id^=fig-]"))
        pb = s.select_one(".enc-enonce"); ch["pb"] = ""
        if pb and "problème" in pb.select_one(".enc-titre").get_text():
            tx = " ".join(p.get_text() for p in pb.find_all("p", recursive=True) if not p.find_parent(class_="enc-titre"))
            ch["pb"] = re.sub(r"\s+", " ", tx).strip()
        for p in s.select(".portrait"):
            im = p.select_one("img.medaillon"); med = p.select_one("div.medaillon")
            gens.append({"nom": p.select_one(".p-nom").get_text(strip=True), "dates": p.select_one(".p-dates").get_text(strip=True), "ini": med.get_text(strip=True) if med else "",
                         "img": f"livres/{w}/" + im["src"].replace("../", "") if im else "", "u": f"livres/{w}/{ch['u']}", "ou": f"{titre_v}, chapitre {ch['n']}"})
    chapitres[c] = L
enonces.sort(key=lambda x: not x["v"].startswith("Micro"))
(D / "enonces.json").write_text(json.dumps(enonces, ensure_ascii=False, separators=(",", ":")))
tot = lambda *g: sum(x["g"] in g for x in enonces)
print(len(enonces), "énoncés ;", len(gens), "portraits")

# ---------------------------------------------------------------- accueil
def dos(c, v):
    court = v["titre"].split(" : ")[0] if v["la"] else re.sub(r"^Banque d'exercices d[e'] ?", "Exercices : ", v["titre"])
    court = {"Compléments d'algèbre pour l'économiste": "Compléments d'algèbre", "Annales commentées et études de cas": "Annales et études de cas"}.get(court, court)
    if v["la"]:
        w = max(38, round(v["pages"] / 6)); return f'<a class="dos la" href="{v["url"]}" style="--w:{w}px;--h:196px" title="{e(v["titre"])}, {v["pages"]} pages"><span class="t">{e(court)}</span><span class="k">{cote(c)}</span></a>'
    return f'<a class="dos prevu" href="{v["url"]}" style="--w:{26 + 14 * -(-len(court) // 26)}px;--h:{168 + 8 * NIV.index(v["niveau"]) if v["niveau"] in NIV else 176}px" title="{e(v["titre"])}, en projet"><span class="t">{e(court)}</span><span class="k">{cote(c)}</span></a>'


rayons = ""
for s, (t, st) in SERIES.items():
    L = sorted([(c, v) for c, v in vols.items() if v["serie"] == s], key=lambda x: (x[0][:2], len(x[0])))
    rayons += f'<div class="rayon s{s}"><h3>{s}. {t}<span>{st}</span></h3><div class="planche">{"".join(dos(c, v) for c, v in L)}</div></div>'
portes = [("parcours.html", "parcours", "Choisir un parcours", "De la première année de licence au doctorat : quoi lire, et dans quel ordre."),
          ("enonces.html", "enonces", "Retrouver un énoncé", f"{fr(tot('def', 'thm', 'prp', 'lem', 'cor'))} définitions et résultats, {fr(tot('exm'))} exemples, {fr(tot('exr'))} exercices, chacun avec son lien."),
          ("laboratoire.html", "labo", "Manipuler un modèle", "Déplacer une taxe, un prix, une dotation, et voir l'équilibre changer."),
          ("classe.html", "classe", "Préparer un cours", "Les modèles et les diaporamas à projeter devant la salle."),
          ("histoire.html", "histoire", "Lire l'histoire", "Les textes qui ont fait la théorie, de Cournot à aujourd'hui, et leurs auteurs."),
          ("codes.html", "code", "Calculer en R et en Python", "Le même calcul dans les deux langages, toujours après la main.")]
journal = yaml.safe_load((D / "journal.yml").read_text())
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
dfr = lambda d: f"{d.day} {MOIS[d.month - 1]} {d.year}"
jl = lambda n: "".join(f'<li><time datetime="{j["date"]}">{dfr(j["date"])}</time><span>{e(j["texte"])}</span></li>' for j in journal[:n])
page("index.html", "Bibliothèque de microéconomie", "Manuels, exercices, modèles à manipuler et textes fondateurs de la microéconomie, de la licence au doctorat, avec R et Python.", f"""
<div class="cadre"><div class="ouv"><div><h1>Bibliothèque de microéconomie</h1>
<p class="chapo">Des manuels démontrés pas à pas, des exercices corrigés et des modèles à manipuler, de la licence au doctorat.</p>
<form class="cherche" action="enonces.html" role="search"><label class="saut" for="qa">Chercher un énoncé</label><input id="qa" name="q" type="search" placeholder="Une notion, un théorème, un auteur" autocomplete="off"><button type="submit">Chercher</button></form>
<p class="ex-rech">Par exemple : <a href="enonces.html?q=elasticite">élasticité</a>, <a href="enonces.html?q=giffen">Giffen</a>, <a href="enonces.html?q=farkas">Farkas</a>, <a href="enonces.html?q=surplus">surplus</a></p></div>
<figure class="boite"><svg id="boite-accueil" role="img" aria-label="Boîte d'Edgeworth : deux agents, leurs courbes d'indifférence, la courbe des contrats et l'équilibre"></svg>
<figcaption>Une boîte d'Edgeworth. Déplacez le point noir : la zone claire réunit les échanges qui profitent aux deux agents, et l'équilibre reste sur la courbe des contrats.</figcaption></figure></div></div>
<section class="section fond"><div class="cadre"><h2>Le rayonnage</h2><p>La collection compte {sum(1 for c in vols if c != 'B1b')} volumes en sept séries. L'épaisseur d'un livre est son nombre de pages. Ceux en pointillé restent à écrire.</p>
{rayons}<div class="legende"><span><i style="--c:var(--encre)"></i>à lire dès maintenant</span><span><i class="p"></i>en projet</span></div></div></section>
<section class="section"><div class="cadre"><h2>Que voulez-vous faire ?</h2><div class="grille">{"".join(f'<a class="porte" href="{u}">{ICO[i]}<div><h3>{t}</h3><p>{p}</p></div></a>' for u, i, t, p in portes)}</div></div></section>
<section class="section"><div class="cadre"><h2>Dernières nouveautés</h2><ul class="journal">{jl(5)}</ul></div></section>""", ("labo.js",))

# ---------------------------------------------------------------- catalogue et fiches
etat = lambda v: f'<span class="etat oui">{e(v["version"])}</span>' if v["la"] else f'<span class="etat non">{e(v.get("attente", "en projet"))}</span>'
ordre = sorted(vols.items(), key=lambda x: (x[1]["serie"], x[0]))
lig = "".join(f'<tr class="s{v["serie"]}" data-s="{v["serie"]}" data-d="{"la" if v["la"] else "projet"}"><td><span class="cote{"" if v["la"] else " vide"}">{cote(c)}</span></td><td><a href="{v["url"]}">{e(v["titre"])}</a></td><td class="ui">{v["niveau"]}</td><td class="n">{v.get("pages", "")}</td><td>{etat(v)}</td></tr>' for c, v in ordre)
fil = '<button class="btn" data-k="s" data-v="" aria-pressed="true">Toutes les séries</button>' + "".join(f'<button class="btn" data-k="s" data-v="{s}" aria-pressed="false">{s}. {t[0]}</button>' for s, t in SERIES.items())
page("catalogue.html", "Catalogue", "Tous les volumes de la collection, par série, niveau et état d'avancement.", f"""<div class="cadre page"><h1>Catalogue</h1><p class="chapo">Chaque théorème n'est démontré qu'une fois, dans le volume qui en a la charge ; les autres y renvoient. Une fiche dit ce qu'un livre apporte, et ce qu'il faut avoir lu avant.</p>
<div class="filtres">{fil}</div><div class="filtres"><button class="btn" data-k="d" data-v="" aria-pressed="true">Tous</button><button class="btn" data-k="d" data-v="la" aria-pressed="false">À lire maintenant</button><button class="btn" data-k="d" data-v="projet" aria-pressed="false">En projet</button></div>
<div class="defile"><table id="catalogue"><thead><tr><th>Cote</th><th>Titre</th><th>Niveau</th><th class="n">Pages</th><th>État</th></tr></thead><tbody>{lig}</tbody></table></div></div>""")

lien = lambda c: f'<a href="../{vols[c]["url"]}">{cote(c)}, {e(vols[c]["titre"])}</a>'
for c, v in vols.items():
    s = v["serie"]; pre = "<br>".join(map(lien, v["pre"])) or "aucun"; ali = "<br>".join(lien(a) for a in v["ali"] if a in vols) or "aucun autre volume"
    if v["la"]:
        b = ""
        if v.get("web"): b += f'<a class="btn plein" href="../livres/{v["web"]}/index.html">Lire en ligne</a>'
        b += f'<a class="btn{"" if v.get("web") else " plein"}" href="../pdf/{v["pdf"]}">PDF, {v["pages"]} pages ({f"{v[chr(109)+chr(111)]:.1f}".replace(chr(46), chr(44))} Mo)</a>'
        src = R / "telechargements" / f"{v['code']}-sources.zip"
        if src.exists(): b += f'<a class="btn" href="../telechargements/{src.name}">Sources Quarto (.zip)</a>'
        corps = f'<p class="chapo">{e(v["resume"])}</p><div class="boutons">{b}</div>'
        L = chapitres.get(c, []); p = None; l2 = ""
        for ch in L:
            if ch["n"].isdigit():
                if ch["partie"] != p:
                    l2 += ("</ul>" if p is not None else "") + f'<p class="partie">{e(ch["partie"])}</p><ul class="chaps">'; p = ch["partie"]
                nb = ch["nb"]; r = sum(nb.get(k, 0) for k in ("thm", "prp", "lem", "cor"))
                l2 += f'<li><span class="num">{ch["n"]}</span><div><a href="../livres/{v["web"]}/{ch["u"]}">{e(ch["t"])}</a>{"<p>" + e(ch["pb"]) + "</p>" if ch["pb"] else ""}</div><small>{r} résultats, {nb.get("exm", 0)} exemples<br>{nb.get("exr", 0)} exercices, {ch["fig"]} figures</small></li>'
        if l2: corps += "<h2>Les chapitres</h2>" + l2 + "</ul>"
        an = [ch for ch in L if ch["n"] and not ch["n"].isdigit()]
        if an: corps += '<p class="partie">Annexes</p><p>' + ", ".join(f'<a href="../livres/{v["web"]}/{a["u"]}">{e(a["t"])}</a>' for a in an) + ".</p>"
    else:
        corps = f'<p class="chapo">{e(v["apport"])}.</p><p>{"Ce volume est le manuel « Algèbre I ». Il est rédigé et rejoindra bientôt le rayonnage." if c == "B1" else "Ce volume est au programme de la collection, mais il n'est pas encore écrit. Il s'appuiera sur ceux qui sont indiqués à côté."}</p><div class="boutons"><a class="btn" href="../catalogue.html">Voir les volumes à lire maintenant</a><a class="btn" href="../parcours.html">Le situer dans la collection</a></div>'.replace("..</p>", ".</p>")
    page(v["url"], v["titre"], v.get("resume") or v["apport"], f"""<div class="cadre page fiche s{s}"><div><div class="couv{"" if v["la"] else " vide"}"><b>{cote(c)}</b><span>{e(v["titre"])}</span><small>{SERIES[s][0]}<br>{v["niveau"]}</small></div>
<dl class="infos"><dt>État</dt><dd>{etat(v)}</dd><dt>À lire avant</dt><dd>{pre}</dd><dt>Ouvre sur</dt><dd>{ali}</dd></dl></div><div><h1>{e(v["titre"])}</h1>{corps}</div></div>""", actif="catalogue.html")

# ---------------------------------------------------------------- parcours
cols = ""
for r in range(1, 8):
    cols += f'<div><h3>Étape {r}</h3>' + "".join(f'<button type="button" class="s{v["serie"]}{" la" if v["la"] else ""}" data-c="{c}"><b>{cote(c)}</b>{e(v["titre"].split(" : ")[0])}</button>' for c, v in ordre if v["rang"] == r and c != "B1b") + "</div>"
NIVT = {"L1": ("Première année de licence", "Aucun prérequis au-delà du lycée.", ["B1", "B1b", "C1", "A1", "F1"]),
        "L2": ("Deuxième année", "L'analyse à plusieurs variables, et les premiers textes.", ["B2", "B4", "A2"]),
        "L3": ("Troisième année", "La dualité, la théorie du choix à n biens, les annales.", ["B3", "C2", "A3", "F2", "F3", "F7"]),
        "Master": ("Master", "Jeux, information, contrats, et la microéconométrie.", ["C3", "D1", "D2", "D3", "D4", "D5", "D6", "A4", "E1", "E2", "E3", "E4", "E5", "E7", "F5", "F6", "G1", "G2", "G4"]),
        "Doctorat": ("Doctorat", "L'équilibre général démontré, la conception de marchés, les modèles structurels.", ["C4", "A5", "D7", "D8", "D9", "E6", "E8", "F4", "G3", "G5"])}
assert sorted(sum((x[2] for x in NIVT.values()), [])) == sorted(vols), set(vols) ^ set(sum((x[2] for x in NIVT.values()), []))
niv = "".join(f'<h2>{t}</h2><p>{d}</p><div class="defile"><table><tbody>' + "".join(f'<tr class="s{vols[c]["serie"]}"><td style="width:4.2rem"><span class="cote{"" if vols[c]["la"] else " vide"}">{cote(c)}</span></td><td><a href="{vols[c]["url"]}">{e(vols[c]["titre"])}</a></td><td style="width:13rem">{etat(vols[c])}</td></tr>' for c in L) + "</tbody></table></div>" for t, d, L in NIVT.values())
js = {c: {"titre": v["titre"], "pre": [p for p in v["pre"]], "ali": v["ali"], "url": v["url"]} for c, v in vols.items()}
page("parcours.html", "Parcours", "Dans quel ordre lire la collection, du lycée au doctorat.", f"""<div class="cadre page"><h1>Parcours</h1><p class="chapo">Un volume ne suppose que ceux dont il part. Choisissez celui que vous voulez atteindre : la carte montre tout ce qu'il faut lire avant, et ce qu'il ouvre ensuite.</p>
<div class="lecture"><p>Choisissez un volume dans la carte. Les cases pleines sont à lire dès maintenant.</p></div><div class="carte">{cols}</div>{niv}</div><script type="application/json" id="volumes">{json.dumps(js, ensure_ascii=False)}</script>""")

# ---------------------------------------------------------------- énoncés
tf = [("", "Tout"), ("def", "Définitions"), ("thm", "Théorèmes et propositions"), ("exm", "Exemples résolus"), ("exr", "Exercices")]
page("enonces.html", "Énoncés", "Chercher une définition, un théorème, un exemple ou un exercice dans tous les manuels.", f"""<div class="cadre page"><h1>Énoncés</h1><p class="chapo">Toutes les définitions, tous les résultats, les exemples et les exercices des manuels en ligne. Chaque ligne mène à l'endroit exact du livre, avec la démonstration ou la solution.</p>
<label class="ui" for="q">Mots à chercher</label><br><input class="champ" id="q" type="search" placeholder="élasticité, point fixe, Slutsky…" autocomplete="off">
<div class="filtres">{"".join(f'<button class="btn" type="button" data-v="{a}" aria-pressed="{"true" if not a else "false"}">{b}</button>' for a, b in tf)}</div><p class="compte" aria-live="polite">Chargement de la liste…</p><ul class="res"></ul><p><button class="btn" id="plus" type="button" hidden>Afficher la suite</button></p></div>""")

# ---------------------------------------------------------------- laboratoire
u = lambda w, f: f"../livres/{w}/chapitres/{f}.html"
PAS = '<div class="boutons"><button class="btn plein pas" type="button">Étape suivante</button>{}<button class="btn zero" type="button">Recommencer</button></div>'
LAB = [
    ("marche", "Offre, demande et taxe", "Une taxe sur le pain : qui la paie, et que perd-on ?",
     r"<p>La demande est \(D(p) = a - 2p\), l'offre \(S(p) = -30 + 3p\). Une taxe \(t\) sépare le prix payé \(p_c\) du prix reçu \(p_v = p_c - t\). L'équilibre vérifie \(D(p_c) = S(p_v)\).</p><p>À la main, pour \(a = 120\) et \(t = 10\) : \(120 - 2p_c = -30 + 3(p_c - 10)\) donne \(p_c = 36\), \(p_v = 26\), \(q = 48\). La perte sèche est \(\frac12 \times 10 \times (60 - 48) = 60\).</p>",
     "", "Avec une taxe deux fois plus forte, la perte sèche double-t-elle ? Essayez 5, 10, puis 20.", [("Offre et demande", u("micro1", "ch02-offre-demande")), ("Surplus et bien-être", u("micro1", "ch09-surplus"))]),
    ("edgeworth", "La boîte d'Edgeworth", "Deux personnes, deux biens : quels échanges acceptent-elles ?",
     r"<p>L'agent A a pour utilité \(u_A = x^\alpha y^{1-\alpha}\), l'agent B \(u_B = x^\beta y^{1-\beta}\). Il y a \(10\) unités de chaque bien. Une allocation est efficace si les deux taux marginaux de substitution sont égaux :</p><p>\[\frac{\alpha}{1-\alpha}\,\frac{y}{x} = \frac{\beta}{1-\beta}\,\frac{10 - y}{10 - x}.\]</p>",
     "", "Placez les dotations sur la courbe jaune. Que devient la zone des échanges avantageux ? Que devient l'équilibre ?", [("Échange et boîte d'Edgeworth", u("micro1", "ch11-echange"))]),
    ("choix", "Substitution et revenu", "Le prix du pain baisse. Pourquoi en achète-t-on plus ?",
     r"<p>Le consommateur maximise \(x_1x_2\) sous \(p_1x_1 + p_2x_2 = R\), avec \(p_2 = 60\). Son choix est \(x_1 = \dfrac{R}{2p_1}\), \(x_2 = \dfrac{R}{2p_2}\). On isole l'effet de substitution en lui donnant juste de quoi racheter son ancien panier (Slutsky).</p><p>À la main, pour \(R = 1\,200\), quand \(p_1\) passe de \(30\) à \(20\) : \(x_1\) passe de \(20\) à \(30\). Revenu compensé : \(20 \times 20 + 60 \times 10 = 1\,000\), donc \(25\) unités. Substitution : \(+5\) ; revenu : \(+5\).</p>",
     "", "Augmentez le prix au lieu de le baisser. Les deux effets gardent-ils le même signe ?", [("Le choix optimal", u("micro1", "ch05-choix")), ("Effets de prix et de revenu", u("micro1", "ch06-effets"))]),
    ("monopole", "Le monopole", "Un seul vendeur : combien produit-il de moins ?",
     r"<p>La demande est \(P(q) = a - \dfrac q2\), le coût marginal \(c + \dfrac q3\). Le monopole égalise recette marginale et coût marginal : \(a - q = c + \dfrac q3\).</p><p>À la main, pour \(a = 60\) et \(c = 10\) : \(q = 37{,}5\) et \(p = 41{,}25\), au lieu de \(60\) et \(30\) en concurrence. La perte sèche est \(\frac12 \times 22{,}5 \times 18{,}75 \approx 210{,}9\).</p>",
     "", "Quand le coût marginal de départ augmente d'un dinar, de combien le prix augmente-t-il ?", [("Le monopole", u("micro1", "ch10-monopole"))]),
    ("tatonnement", "Trouver un prix par tâtonnement", "Un ministère peut-il trouver le bon prix sans connaître les coûts ?",
     r"<p>Deux entreprises rejettent \(60 - \frac32\lambda\) et \(60 - 3\lambda\) tonnes quand la tonne coûte \(\lambda\). Le plafond est \(60\) tonnes. À chaque étape, le prix change selon ce qui dépasse, avec un pas \(s\) :</p><p>\[\lambda^{t+1} = \max\big(0,\ \lambda^t + s\,(\text{rejets} - \text{plafond})\big).\]</p><p>À la main : \(120 - 4{,}5\lambda = 60\) donne \(\lambda = \dfrac{40}{3} \approx 13{,}33\). Avec \(s = 0{,}1\), le prix passe de \(0\) à \(6\), puis à \(9{,}3\).</p>",
     PAS.format('<button class="btn jouer" type="button">Lancer</button>'), "Essayez le pas 0,5. Le bon prix existe toujours : pourquoi ne l'atteint-on plus ?", [("Dualité lagrangienne", u("math3", "ch07-dualite"))]),
    ("simplexe", "Le simplexe, étape par étape", "Quel programme choisir, et que vaut une heure de machine ?",
     r"<p>L'atelier maximise \(c_1q_1 + c_2q_2\) sous \(2q_1 + q_2 \le h\) (machine) et \(q_1 + 2q_2 \le w\) (travail). Le simplexe va d'un sommet à un sommet voisin qui rapporte davantage, et s'arrête quand aucun écart n'est négatif.</p><p>À la main, avec \(100\) et \(110\) heures et les marges \(5\) et \(4\) : \((0, 0)\), puis \((50, 0)\), puis \((30, 40)\), de marge \(310\). Une heure de machine vaut \(2\), une heure de travail \(1\).</p>",
     '<p class="dit" aria-live="polite"></p>' + PAS.format("") + '<div class="defile"><table class="tab"></table></div>', "Donnez à l'atelier 200 heures de machine. Que devient le prix d'une heure ?", [("Programmation linéaire", u("math3", "ch08-programmation-lineaire"))]),
]
MJ = '<script>window.MathJax={tex:{inlineMath:[["\\\\(","\\\\)"]]}}</script>'
for k, t, q, f, ctl, essai, L in LAB:
    page(f"laboratoire/{k}.html", t, q, f"""{MJ}<script src="../assets/mathjax/tex-chtml.js" defer></script><div class="cadre page"><div class="hors"><h1>{t}</h1><p class="chapo">{q}</p><div class="formule">{f}</div></div>
<button class="btn projeter" type="button">Projeter en classe</button><div class="labo" data-labo="{k}"><div><svg class="plan" role="img" aria-label="{e(t)}"></svg>{ctl if k in ("simplexe",) else ""}</div><div class="regl"><div class="curseurs"></div>{ctl if k not in ("simplexe",) else ""}<dl class="mes"></dl></div></div>
<div class="hors"><h2>À vous</h2><p>{essai}</p><h2>Dans les manuels</h2><p>{"<br>".join(f'<a href="{b}">{a}</a>' for a, b in L)}</p></div></div>""".replace('<dl class="mes"></dl>', '<dl class="mes" aria-live="polite"></dl>'), ("labo.js",), actif="laboratoire.html")
cartes = "".join(f'<a class="porte" href="laboratoire/{k}.html">{ICO["labo"]}<div><h3>{t}</h3><p>{q}</p></div></a>' for k, t, q, *_ in LAB)
page("laboratoire.html", "Laboratoire", "Six modèles de microéconomie à manipuler dans le navigateur.", f"""<div class="cadre page"><h1>Laboratoire</h1><p class="chapo">Six modèles à manipuler. Chacun commence par la formule et le calcul à la main ; on bouge ensuite les curseurs pour comprendre ce qui change. Les nombres de départ sont ceux des manuels.</p><div class="grille">{cartes}</div></div>""")

# ---------------------------------------------------------------- en classe
def expose(x):
    if "pdf" not in x:
        return f'<li><div class="vide">à venir</div><div><h3>{e(x["titre"])}</h3><p>{e(x["resume"])}</p></div></li>'
    b = f'pdf/diaporamas/{x["pdf"]}'
    n = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(R / f"{b}-imprimer.pdf")], capture_output=True, text=True).stdout)[1]
    return f'''<li><a href="{b}.pdf"><img src="assets/vignettes/{x["pdf"]}.png" alt="Première diapositive : {e(x["titre"])}" width="630" height="354" loading="lazy"></a><div><h3><a href="{b}.pdf">{e(x["titre"])}</a></h3><p>{e(x["resume"])}</p>
<p class="liens"><a class="btn plein" href="{b}.pdf">Projeter (PDF)</a> <a class="btn" href="{b}-imprimer.pdf">Imprimer ({n} pages)</a></p></div></li>'''
DIA = yaml.safe_load((D / "diaporamas.yml").read_text())
dia = "".join(f'<h3 class="chap"><a href="{c["lien"]}">{e(c["chapitre"])}</a></h3><ul class="exposes">{"".join(map(expose, c["exposes"]))}</ul>' for c in DIA)
page("classe.html", "En classe", "Modèles animés à projeter, diaporamas et films de cours.", f"""<div class="cadre page"><h1>En classe</h1><p class="chapo">Ce qui se projette devant des étudiants. Les manuels donnent la démonstration ; ici, on montre et on fait réagir.</p>
<h2>Modèles animés</h2><p>Chaque modèle a un bouton « Projeter en classe » : le texte disparaît, la figure et les curseurs occupent tout l'écran.</p><div class="grille">{cartes}</div>
<h2>Diaporamas</h2><p>Des exposés de moins de quinze minutes : le problème, la formule, le calcul à la main, puis le code. La version à projeter avance par étapes. Les <a href="telechargements/diaporamas-sources.zip">sources Quarto</a> sont à télécharger.</p>{dia}
<h2>Films</h2><p>Aucun film n'est encore en ligne. Les premiers montreront ce qu'une page imprimée montre mal : un équilibre qui se déplace, une boîte d'Edgeworth qui se remplit, un simplexe qui avance.</p></div>""")

# ---------------------------------------------------------------- histoire
bib = ""
import glob
vus = set()
for f in ["donnees/references.bib", *sorted(glob.glob(str(R / "sources/*/references.bib")))]:
    f = Path(f) if Path(f).is_absolute() else R / f
    if not f.exists(): continue
    for m in re.finditer(r"^@\w+\{([^,]+),.*?^\}", f.read_text(), re.M | re.S):
        st = re.search(r"verifstatus\s*=\s*\{(.*?)\}", m[0])
        if m[1] in vus or not st or not st[1].startswith("confirmé") or m[0].lower().startswith("@misc"): continue
        vus.add(m[1]); bib += re.sub(r",\s*(?:categorie|verifstatus|note)\s*=\s*\{(?:[^{}]|\{[^{}]*\})*\}", "", m[0]) + "\n\n"
(R / "telechargements").mkdir(exist_ok=True); (R / "telechargements/references.bib").write_text(bib)
md = "---\nnocite: '@*'\nlang: fr\n---\n"
h = subprocess.run(["quarto", "pandoc", "-f", "markdown", "-t", "html", "--citeproc", f"--bibliography={R}/telechargements/references.bib", f"--csl={R}/outils/apa.csl"], input=md, capture_output=True, text=True, check=True).stdout
refs = {d["id"][4:]: d.decode_contents() for d in BeautifulSoup(h, "html.parser").select(".csl-entry")}
page("bibliographie.html", "Références", "Les références vérifiées de la collection.", f"""<div class="cadre page"><h1>Références</h1><p class="chapo">{len(refs)} textes cités dans la collection. N'apparaissent ici que ceux dont la notice a été confirmée en ligne ; les autres attendent d'être vérifiés.</p>
<p><a class="btn" href="telechargements/references.bib">Télécharger le fichier BibTeX</a></p><label class="ui" for="fbib">Filtrer par auteur, titre ou année</label><br><input class="champ" id="fbib" type="search"><h2 class="saut">Liste</h2><div style="margin-top:1.6rem">{"".join(f'<div class="csl-entry">{x}</div>' for x in refs.values())}</div></div>""")
fr2 = ""
for r in sorted(csv.DictReader(open(D / "chronologie.csv")), key=lambda r: int(r["annee"])):
    if r["cle"] in refs: fr2 += f'<li><b>{r["annee"]}</b>{e(r["probleme_traite"])}<br><span class="q">{refs[r["cle"]]}</span></li>'
G = {}
for g in gens: G.setdefault(g["nom"], g)
cle = lambda g: re.sub(r"^(?:.* )?((?:von |Le )?[^\s]+?)(?: III)?$", r"\1", g["nom"]).lower()
pg = "".join(f'<a href="{g["u"]}">{"<img src=" + chr(34) + g["img"] + chr(34) + " alt=" + chr(34) + chr(34) + " loading=lazy>" if g["img"] else "<i>" + e(g["ini"]) + "</i>"}<span>{e(g["nom"])}<small>{e(g["dates"])}</small></span></a>' for g in sorted(G.values(), key=cle))
page("histoire.html", "Histoire", "Chronologie des textes fondateurs de la microéconomie et portraits de leurs auteurs.", f"""<div class="cadre page"><h1>Histoire</h1><p class="chapo">Chaque théorie répond à une question que la précédente laissait ouverte. La frise donne, pour chaque texte, la question qu'il traite.</p>
<h2>Les auteurs</h2><p>{len(G)} portraits, à lire dans les chapitres où leurs idées servent.</p><div class="gens">{pg}</div><h2>Les textes</h2><ol class="frise">{fr2}</ol></div>""")

# ---------------------------------------------------------------- codes
lc = ""
for w, t in (("micro1", "Microéconomie 1"), ("math2", "Mathématiques 2"), ("math3", "Mathématiques 3"), ("micro2", "Microéconomie 2"), ("micro3", "Microéconomie avancée")):
    for ext, lg in (("R", "R"), ("py", "Python")):
        for f in (f"{w}.{ext}", f"test_{w}.{ext}"):
            if (R / "telechargements/codes" / f).exists(): lc += f'<tr><td><a href="telechargements/codes/{f}">{f}</a></td><td>{lg}</td><td>{t}</td><td>{"tests" if "test" in f else "fonctions du livre"}</td></tr>'
page("codes.html", "R et Python", "Fonctions, tests et guides pour refaire les calculs de la collection en R et en Python.", f"""<div class="cadre page"><h1>R et Python</h1><p class="chapo">Un calcul se fait d'abord à la main. Le code vient ensuite, pour vérifier, puis pour aller plus loin. Chaque chapitre contient les deux langages, avec le résultat attendu.</p>
<h2>Bien commencer</h2><p><a href="livres/micro1/annexes/b-r.html">R pour Microéconomie 1</a> et <a href="livres/micro1/annexes/c-python.html">Python pour Microéconomie 1</a> partent de zéro. <a href="livres/math2/annexes/b-r.html">R pour l'analyse</a> et <a href="livres/math2/annexes/c-python.html">Python pour l'analyse</a> vont plus loin. <a href="livres/math3/annexes/b-r.html">R</a> et <a href="livres/math3/annexes/c-python.html">Python pour l'optimisation et l'équilibre</a> complètent les outils. Deux boîtes à outils suivent les volumes de microéconomie : <a href="livres/micro2/annexes/b-r.html">R</a> et <a href="livres/micro2/annexes/c-python.html">Python</a> pour Microéconomie 2, <a href="livres/micro3/annexes/b-r.html">R</a> et <a href="livres/micro3/annexes/c-python.html">Python</a> pour Microéconomie avancée.</p>
<h2>Les fichiers</h2><div class="defile"><table><thead><tr><th>Fichier</th><th>Langage</th><th>Volume</th><th>Contenu</th></tr></thead><tbody>{lc}</tbody></table></div>
<h2>Un premier essai</h2><p>Le marché du pain : la demande est 120 − 2p, l'offre −30 + 3p. À la main, 120 − 2p = −30 + 3p donne p = 30 et q = 60.</p>
<div class="formule"><pre><code># R
p &lt;- uniroot(function(p) (120 - 2*p) - (-30 + 3*p), c(0, 60))$root
c(prix = p, quantite = 120 - 2*p)      # 30 60</code></pre></div><div class="formule"><pre><code># Python
from scipy.optimize import brentq
p = brentq(lambda p: (120 - 2*p) - (-30 + 3*p), 0, 60)
print(p, 120 - 2*p)                    # 30.0 60.0</code></pre></div></div>""")

# ---------------------------------------------------------------- à propos
page("apropos.html", "À propos", "La méthode, les règles et l'auteur de la bibliothèque.", f"""<div class="cadre page"><h1>À propos</h1><p class="chapo">Cette bibliothèque pose une question : que peut réellement démontrer la théorie microéconomique, sous quelles hypothèses, et que permet-elle d'en conclure ?</p>
<h2>La méthode</h2><p style="max-width:66ch">Chaque chapitre part d'un problème économique. Il construit l'outil nécessaire, l'applique à la main, puis le vérifie en R et en Python. Un contre-exemple montre à quoi sert chaque hypothèse. Le statut de chaque résultat est écrit : démontré, démontré dans un cas, ou admis.</p>
<h2>Les sources</h2><p style="max-width:66ch">Une référence n'entre dans la <a href="bibliographie.html">liste publique</a> qu'après vérification de sa notice. Quand un texte ancien n'a pas été lu en entier, le livre le dit. Les nombres des exemples sont fictifs ; les faits observés portent leur source.</p>
<h2>L'auteur</h2><p style="max-width:66ch">Hicham Kebieche est professeur et chercheur en économie quantitative à l'Université Abderrahmane Mira de Béjaïa.</p>
<h2>Toutes les nouveautés</h2><ul class="journal">{jl(99)}</ul></div>""")
(R / ".nojekyll").write_text("")
print("portail construit :", len(list(R.glob("*.html"))) + len(list((R / "volumes").glob("*.html"))) + len(list((R / "laboratoire").glob("*.html"))), "pages")
