"""Convertit un livre Quarto de la collection (PDF, figures TikZ) en livre web.

    python3 outils/livre_web.py math3 [--source DOSSIER] [--sans-rendu]

1. copie le livre dans un dossier de travail ;
2. compile toutes les figures TikZ avec LuaLaTeX, une page par figure, et les
   convertit en SVG (mêmes polices et mêmes couleurs que le PDF) ;
3. adapte les fichiers .qmd et la configuration au format HTML ;
4. lance `quarto render --to html` et copie le résultat dans livres/<code>/.
"""
import hashlib, os, re, shutil, subprocess, sys
from pathlib import Path
import yaml

RACINE = Path(__file__).resolve().parent.parent
TRAVAIL = Path(os.environ.get("TRAVAIL", "/tmp/livres-web"))


def preambule_figures(tex):
    """Du préambule du livre, ne garde que ce qui sert aux figures."""
    t = Path(tex).read_text()
    couleurs = "\n".join(re.findall(r"^\s*\\(?:definecolor|colorlet).*$", t, re.M))
    couleurs = "\n".join(l.split("%")[0] for l in couleurs.split("\n"))
    tikz = t[t.index(r"\usepackage{tikz}"):t.index("% ---- Système d'encadrés")]
    tikz = re.sub(r"\\AddToHook\{env/longtable.*|\\usepackage\{fvextra\}", "", tikz)
    reste = t[t.index("% ---- Notations"):]
    styles = "\n".join(re.findall(r"^\\tikzset\{.*?^\}", reste, re.M | re.S))
    notations = "\n".join(re.findall(r"^\\newcommand\{\\[NZQR]\}.*$", reste, re.M))
    return r"""\documentclass[11pt]{article}
\PassOptionsToPackage{dvipsnames,svgnames,x11names}{xcolor}
\usepackage{amsmath,amssymb,xcolor,fontspec,unicode-math}
\usepackage{polyglossia}\setdefaultlanguage{french}
\setmainfont{Libertinus Serif}\setmathfont{Libertinus Math}
\setsansfont{Inter}[Scale=0.9]\newfontfamily\titrefont{Inter}[Scale=0.9]
""" + couleurs + "\n" + tikz + "\n" + notations + "\n" + styles + r"""
\usepackage[active,tightpage]{preview}\PreviewEnvironment{tikzpicture}\PreviewBorder=3pt
\setlength{\textwidth}{15.4cm}\setlength{\parindent}{0pt}\pagestyle{empty}
\begin{document}
"""


def numeros(livre, fichiers):
    """Numéros des chapitres et des sections, pour les renvois dans les figures."""
    n, ch = {}, 0
    for f in fichiers:
        s = re.sub(r"```.*?```", "", (livre / f).read_text(), flags=re.S)
        annexe = f.startswith("annexes/")
        sec = 0
        for m in re.finditer(r"^(#{1,2}) (.*?)(?:\{(.*?)\})?\s*$", s, re.M):
            if ".unnumbered" in (m[3] or ""):
                continue
            if m[1] == "#":
                ch += 1; sec = 0; num = str(ch)
            elif "#sec-" in (m[3] or ""):                      # les ## des énoncés n'ont pas de #sec-
                sec += 1; num = f"{ch}.{sec}"
            else:
                continue
            i = re.search(r"#([\w-]+)", m[3] or "")
            if i and not annexe:
                n[i[1]] = num
    return n


def main(code, source, rendre=True):
    livre = TRAVAIL / code
    if livre.exists():
        shutil.rmtree(livre)
    shutil.copytree(source, livre, ignore=shutil.ignore_patterns("_book", ".quarto", "_notes", "__pycache__", "*_files"))
    conf = yaml.safe_load((livre / "_quarto.yml").read_text())
    fichiers = []
    for c in conf["book"]["chapters"] + (conf["book"].get("appendices") or []):
        fichiers += c.get("chapters", []) if isinstance(c, dict) else [c]
    num = numeros(livre, [f for f in fichiers if f not in ("index.qmd", "references.qmd")])

    # --- figures
    (livre / "fig").mkdir()
    figures = {}
    for f in fichiers:
        p = livre / f; s = p.read_text(); prof = "../" * f.count("/")

        def rempl(m):
            b = m[1]
            if "tikzpicture" not in b:
                if "\\hangindent" in b:                      # index des notions
                    L = []
                    for l in b.split("\n"):
                        t = re.search(r"\\color\{encre\}(\w)\}", l); u = re.search(r"\\hangindent=1em (.*)\\par", l)
                        if t: L.append(f"\n### {t[1]} {{.unnumbered .unlisted}}\n")
                        elif u:
                            x = re.sub(r"\\pageref\{([\w-]+)\}", r"@\1", u[1]); L.append("- " + x.replace("\\", ""))
                    return "::: {.index-notions}\n" + "\n".join(L) + "\n:::\n"
                return ""
            b = re.sub(r"\\ref\*?\{([\w-]+)\}", lambda r: num.get(r[1], "??"), b)
            h = hashlib.md5(b.encode()).hexdigest()[:10]
            figures[h] = b
            return f"![]({prof}fig/{h}.svg)\n"
        s = re.sub(r"```\{=latex\}\n(.*?)```", rempl, s, flags=re.S)
        s = re.sub(r"`[^`\n]*`\{=latex\}", "", s)
        # les commandes de mise en page n'ont pas de sens à l'écran
        s = re.sub(r"^\\(?:clearpage|newpage|needspace\{.*?\}|vspace\{.*?\})\s*$", "", s, flags=re.M)
        p.write_text(s)

    manquantes = {}
    cache = TRAVAIL / "cache-svg"; cache.mkdir(parents=True, exist_ok=True)
    pre = preambule_figures(livre / "tex/preambule.tex"); sceau = hashlib.md5(pre.encode()).hexdigest()[:6]
    for h, b in figures.items():
        if not (cache / f"{sceau}-{h}.svg").exists():
            manquantes[h] = b
    if manquantes:
        d = TRAVAIL / "tikz"; d.mkdir(exist_ok=True); L = list(manquantes.items())
        for k in range(0, len(L), 60):
            lot = L[k:k + 60]; nom = f"{code}-{k}"
            (d / f"{nom}.tex").write_text(pre + "\n\n".join(b for _, b in lot) + "\n\\end{document}\n")
            r = subprocess.run(["lualatex", "-interaction=nonstopmode", f"{nom}.tex"], cwd=d, capture_output=True, text=True, errors="replace")
            err = [l for l in r.stdout.split("\n") if l.startswith("!")]
            if err: print("LaTeX :", err[:5])
            info = subprocess.run(["pdfinfo", f"{nom}.pdf"], cwd=d, capture_output=True, text=True).stdout
            pages = int(re.search(r"Pages:\s+(\d+)", info)[1])
            if pages != len(lot): sys.exit(f"{nom} : {pages} pages pour {len(lot)} figures")
            for i, (h, _) in enumerate(lot, 1):
                subprocess.run(["pdftocairo", "-svg", "-f", str(i), "-l", str(i), f"{nom}.pdf", str(cache / f"{sceau}-{h}.svg")], cwd=d, check=True)
    for h in figures:
        svg = (cache / f"{sceau}-{h}.svg").read_text()         # un peu plus grand qu'à l'impression
        svg = re.sub(r'(<svg[^>]*?) (width|height)="([\d.]+)(?:pt)?"', lambda m: f'{m[1]} {m[2]}="{float(m[3])*1.75:.0f}"', svg, count=1)
        svg = re.sub(r'(<svg[^>]*?) (height)="([\d.]+)(?:pt)?"', lambda m: f'{m[1]} {m[2]}="{float(m[3])*1.75:.0f}"', svg, count=1)
        (livre / "fig" / f"{h}.svg").write_text(svg)
    print(code, ":", len(figures), "figures")

    # --- configuration HTML
    b = conf["book"]
    b["title"] = f"{b['title']}"
    b.pop("cover-image", None)
    b["sidebar"] = {"style": "docked", "search": True, "collapse-level": 1}
    b["page-navigation"] = True
    b["search"] = True
    conf["filters"] = ["encadres-web.lua"]
    conf["lang"] = "fr"
    conf["format"] = {"html": {
        "theme": ["default", "livre.scss"], "toc": True, "toc-title": "Dans ce chapitre", "toc-depth": 3,
        "number-sections": True, "number-depth": 3, "html-math-method": {"method": "mathjax", "url": "RACINE_SITE/assets/mathjax/tex-chtml.js"}, "code-copy": True,
        "fig-align": "center", "grid": {"sidebar-width": "290px", "body-width": "800px", "margin-width": "250px"},
        "include-in-header": "entete.html", "include-before-body": "bandeau.html", "link-external-newwindow": True, "crossrefs-hover": True, "citations-hover": True}}
    shutil.copy(RACINE / "outils/encadres-web.lua", livre); shutil.copy(RACINE / "outils/livre.scss", livre)
    serie = {"math": "b", "comp": "b", "micr": "c", "jeux": "d", "info": "d", "indu": "d", "cont": "d", "equi": "c"}.get(code[:4], "f")
    (livre / "bandeau.html").write_text((RACINE / "outils/bandeau.html").read_text().replace("CODE", code).replace("SERIE", serie))
    (livre / "entete.html").write_text('<link rel="stylesheet" href="RACINE_SITE/assets/livre.css">\n<link rel="icon" href="RACINE_SITE/assets/icone.svg" type="image/svg+xml">\n<script src="RACINE_SITE/assets/livre.js" defer></script>\n')
    yaml.safe_dump(conf, open(livre / "_quarto.yml", "w"), allow_unicode=True, sort_keys=False)
    for f in fichiers:                                        # Python déjà installé
        p = livre / f; s = p.read_text(); p.write_text(re.sub(r"^reticulate::py_require\(.*\)$", "invisible(NULL)", s, flags=re.M))
    if not rendre:
        return
    env = {**os.environ, "RETICULATE_PYTHON": sys.executable, "LC_ALL": "C.UTF-8"}
    r = subprocess.run(["quarto", "render", "--to", "html"], cwd=livre, env=env, capture_output=True, text=True)
    (TRAVAIL / f"{code}.log").write_text(r.stdout + r.stderr)
    if r.returncode: sys.exit(f"{code} : échec du rendu, voir {TRAVAIL}/{code}.log")
    dest = RACINE / "livres" / code
    if dest.exists(): shutil.rmtree(dest)
    shutil.copytree(livre / "_book", dest)
    for h in dest.rglob("*.html"):                            # chemins relatifs vers le site
        haut = "../" * (len(h.relative_to(RACINE).parts) - 1)
        texte = re.sub(r'<script src="https://cdnjs[^>]*polyfill[^>]*></script>', "", h.read_text())
        h.write_text(re.sub(r"(?:\.\./|\./)*RACINE_SITE/", haut, texte))
    print(code, "->", dest)


if __name__ == "__main__":
    code = sys.argv[1]
    src = sys.argv[sys.argv.index("--source") + 1] if "--source" in sys.argv else RACINE / "sources" / code
    main(code, Path(src), "--sans-rendu" not in sys.argv)
