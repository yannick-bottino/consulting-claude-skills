#!/usr/bin/env python3
"""
latence.py : banc de latence et garde-fou des scripts Python du dépôt.

Rejoue le même corpus synthétique (généré à graine fixe, aucun réseau, aucune clé)
sur deux versions du code : une référence git (« avant ») et l'arbre de travail
(« après »). Affiche la médiane par étape, puis compare les sorties octet par octet
(fichiers produits, stdout, stderr, code retour). Tout écart fait échouer le banc.

Usage :
  python3 bancs/latence.py                      # référence : dernier commit avant l'audit
  python3 bancs/latence.py --avant main         # comparer une future modification à main
  python3 bancs/latence.py --passages 5 --pages 40
  python3 bancs/latence.py --capture            # ajoute capture.py (Playwright + Chromium)

Codes retour : 0 = sorties identiques, 1 = au moins un écart.
Nécessite : pymupdf (et playwright, pillow avec --capture).
"""
import argparse
import collections
import functools
import http.server
import io
import json
import os
import random
import re
import shutil
import statistics
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
REFERENCE = "33bf745"  # dernier commit avant l'audit de latence
MOTS = ("the Seller agrees to sell and the Purchaser shall pay the aggregate "
        "consideration for the Sale Shares under this Agreement").split()


# --------------------------------------------------------------------------- #
# Corpus                                                                       #
# --------------------------------------------------------------------------- #
def phrase(alea, n):
    return " ".join(alea.choice(MOTS) for _ in range(n))


def corpus_pdf(dossier, nb_pages):
    """Contrat, deck illustré et PDF abîmé, plus le Markdown du contrat."""
    import pymupdf
    alea = random.Random(20261226)

    contrat, sommaire, md = pymupdf.open(), [], ["# contrat.pdf\n"]
    for n in range(1, 188):  # 187 pages : le SPA de examples/sample_manifest.json
        page, texte = contrat.new_page(), phrase(alea, 230)
        page.insert_textbox((72, 72, 520, 760), texte, fontsize=10)
        md.append(f"## Page {n}\n")
        if n % 12 == 1:
            sommaire.append([1, f"Clause {n}", n])
            md.append(f"# Clause {n}\n")
        if n % 4 == 1:
            sommaire.append([2, f"Sous-clause {n}", n])
            md.append(f"## Sous-clause {n}\n")
        md.append(texte + "\n")
    contrat.set_toc(sommaire)
    contrat.save(dossier / "contrat.pdf")
    (dossier / "contrat.md").write_text("\n".join(md), encoding="utf-8")

    deck = pymupdf.open()
    for n in range(nb_pages):
        page = deck.new_page(width=960, height=540)
        page.insert_text((40, 50), f"Diapositive {n + 1}", fontsize=28)
        page.insert_textbox((40, 80, 460, 500), phrase(alea, 90), fontsize=12)
        for barre in range(8):
            page.draw_rect((500 + barre * 50, 500 - alea.randint(50, 380), 540 + barre * 50, 500),
                           color=(0, 0, 0), fill=(alea.random(), alea.random(), alea.random()))
        if n % 5 == 0:  # image bruitée, la moins compressible
            image = pymupdf.Pixmap(pymupdf.csRGB, 160, 90, alea.randbytes(160 * 90 * 3), False)
            page.insert_image((40, 300, 360, 480), pixmap=image)
    deck.save(dossier / "deck.pdf")

    # Flux de page invalide : MuPDF écrit une erreur sur stdout, elle doit rester identique.
    abime = pymupdf.open(dossier / "deck.pdf")
    abime.update_stream(abime[nb_pages // 2].get_contents()[0], b"q 1 0 0 1 0 0 cm /Absente Do ( Q")
    abime.save(dossier / "abime.pdf")


def corpus_json(dossier):
    metriques = [{"name": f"m{i}", "unit": "EUR"} for i in range(12)]
    dimension = {k: "Abonnement à 49 EUR par mois" for k in
                 ("description", "content", "targets_tov", "pricing")}
    acteurs = [{"id": f"a{i}", "name": f"Acteur {i}", "category": "direct", "target": "B2C",
                "dimensions": {f"d{d}": dimension for d in range(8)}, "a_retenir": "Une phrase.",
                "insights_positive": ["x"], "insights_negative": ["y"],
                "sources": [{"url": "https://exemple.test"}]} for i in range(30)]
    comparables = [{"id": f"c{i}", "actor": f"Acteur {i % 30}", "metric": f"m{i % 12}", "value": i,
                    "confidence": "observed" if i % 7 else "absent"} for i in range(1000)]
    (dossier / "benchmark.json").write_text(json.dumps({
        "schema_version": "3.0", "mission": {"name": "Test"}, "actors": acteurs,
        "dimensions": [{"id": f"d{d}"} for d in range(8)],
        "scope": {"actors": [a["name"] for a in acteurs]},
        "comparability": {"metrics": metriques}, "comparables": comparables}), encoding="utf-8")


def corpus_page_web(dossier):
    """Markdown d'une page de 250 ko dont la moitié est une déclaration de cookies."""
    alea = random.Random(7)
    lignes = [f"Cookie HTTP | votre état actuel | {phrase(alea, 12)}" for _ in range(1000)]
    lignes += [phrase(alea, 15) for _ in range(1500)]
    (dossier / "page.md").write_text("\n".join(lignes), encoding="utf-8")


# --------------------------------------------------------------------------- #
# Exécution d'une version                                                      #
# --------------------------------------------------------------------------- #
# scrape.py sans réseau : curl est remplacé par la page témoin.
SCRAPE_SIMULE = """
import asyncio, subprocess, sys
sys.path.insert(0, sys.argv.pop(1))
import scrape
page = open(sys.argv.pop(1), encoding="utf-8").read()
scrape.check_crawl4ai = lambda: False
scrape.subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a, 0, page, "")
asyncio.run(scrape.main())
"""

ARBRE = """
import shutil, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import tree_builder as t
source, sortie = Path(sys.argv[2]), Path(sys.argv[3])
shutil.copy(source / "contrat.md", sortie)
print(t.build_tree_for_file(source_path=source / "contrat.pdf", md_path=sortie / "contrat.md",
      page_count=187, output_root=sortie, config=t.DEFAULT_TREE_CONFIG))
"""


def scripts(code, skill):
    """Dossier scripts/ d'un skill, avant (skills/) ou après (plugins/*/skills/) le découpage en plugins."""
    trouves = [*code.glob(f"skills/{skill}/scripts"), *code.glob(f"plugins/*/skills/{skill}/scripts")]
    if len(trouves) != 1:
        sys.exit(f"{skill} : un dossier scripts/ attendu dans {code}, {len(trouves)} trouvé(s)")
    return trouves[0]


def commandes(code, corpus, sortie):
    """Une commande par script, telle que le SKILL.md la lance."""
    py, extract = sys.executable, scripts(code, "benchmark") / "extract_pdf.py"
    return {
        "extract_pdf (deck)": [py, extract, corpus / "deck.pdf", sortie],
        "extract_pdf (3 pages)": [py, extract, corpus / "deck.pdf", sortie, "--pages", "1-3"],
        "extract_pdf (PDF abîmé)": [py, extract, corpus / "abime.pdf", sortie],
        "tree_builder (187 pages)": [py, "-c", ARBRE, scripts(code, "folder-analyzer-optimizer"), corpus, sortie],
        "scrape (250 ko, simulé)": [py, "-c", SCRAPE_SIMULE, scripts(code, "benchmark"),
                                    corpus / "page.md", "https://exemple.test"],
        "validate_benchmark": [py, scripts(code, "benchmark") / "validate_benchmark.py", "benchmark",
                               corpus / "benchmark.json"],
        "retrieve (sans moteur)": [py, scripts(code, "deep-research") / "retrieve.py", "search", "test"],
        "build_filename": [py, scripts(code, "file-naming-standard") / "build_filename.py", "--mission", "M",
                           "--deliverable", "Diagnostic", "--date", "20261226"],
    }


def executer(commande, code, sortie):
    """Lance la commande et rend (durée, tout ce qu'elle a produit)."""
    shutil.rmtree(sortie, ignore_errors=True)
    sortie.mkdir()
    env = {k: v for k, v in os.environ.items()
           if k not in ("SEARXNG_URL", "BRAVE_API_KEY", "TAVILY_API_KEY", "FIRM_NAME")}
    env["PYTHONHASHSEED"] = "0"  # validate_benchmark itère sur des ensembles
    debut = time.perf_counter()
    r = subprocess.run([str(c) for c in commande], capture_output=True, env=env)
    duree = time.perf_counter() - debut
    traces = {nom: flux.replace(str(code).encode(), b"<code>")
              for nom, flux in (("stdout", r.stdout), ("stderr", r.stderr))}
    fichiers = {str(f.relative_to(sortie)): f.read_bytes() for f in sortie.rglob("*") if f.is_file()}
    for nom in fichiers:  # seul champ horodaté des sorties
        if nom.endswith(".tree.json"):
            fichiers[nom] = re.sub(rb'"generated_at": "[^"]*"', b"", fichiers[nom])
    return duree, {"code retour": r.returncode, **traces, **fichiers}


def etapes_extract(corpus):
    """Décompose le rendu d'un deck sur un seul cœur : ouverture, tramage, encodage PNG."""
    import pymupdf
    temps = collections.Counter()

    def mesurer(etape, f, *a, **k):
        debut = time.perf_counter()
        r = f(*a, **k)
        temps[etape] += time.perf_counter() - debut
        return r

    with tempfile.TemporaryDirectory() as tmp:
        doc = mesurer("ouverture", pymupdf.open, corpus / "deck.pdf")
        for page in doc:
            pix = mesurer("tramage", page.get_pixmap, matrix=pymupdf.Matrix(2, 2))
            mesurer("encodage PNG et écriture", pix.save, os.path.join(tmp, "p.png"))
    return temps


# --------------------------------------------------------------------------- #
# capture.py (option) : Chromium réel, site local                              #
# --------------------------------------------------------------------------- #
PROFIL_CAPTURE = """
import collections, json, sys, time
sys.path.insert(0, sys.argv.pop(1))
import capture
from playwright.sync_api import Locator, Page
temps = collections.Counter()
def suivre(objet, nom, etape):
    f = getattr(objet, nom)
    def g(*a, **k):
        debut = time.perf_counter()
        try:
            return f(*a, **k)
        finally:
            temps[etape(a) if callable(etape) else etape] += time.perf_counter() - debut
    setattr(objet, nom, g)
suivre(Page, "goto", "navigation")
suivre(Page, "wait_for_load_state", "attente réseau inactif")
suivre(Page, "wait_for_timeout", "pauses fixes")
suivre(Page, "evaluate", lambda a: "défilement (pauses de 120 ms)" if a[1] == capture.LAZY_LOAD_JS else "autres scripts de page")
suivre(Page, "screenshot", "capture d'écran")
suivre(Locator, "count", "recherche du bandeau")
suivre(capture, "make_derivative", "dérivé JPEG")
debut = time.perf_counter()
capture.main()
temps["total"] = time.perf_counter() - debut
print("PROFIL" + json.dumps(temps))
"""


def profiler_capture(code, tmp):
    site = tmp / "site"
    site.mkdir(exist_ok=True)
    corps = "".join(f"<h2>Offre {i}</h2><p>{'Abonnement mensuel avec assurance incluse. ' * 15}</p>"
                    for i in range(20))
    bandeau = ("<div id='didomi-host'><button id='didomi-notice-agree-button' "
               "onclick='this.parentNode.remove()'>OK</button></div>")
    pages = {"simple": corps, "bandeau": bandeau + corps, "perdue": "<h1>Page introuvable</h1>" + corps}
    for nom, html in pages.items():
        (site / f"{nom}.html").write_text(f"<meta charset=utf-8><body>{html}</body>", encoding="utf-8")

    class Muet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    serveur = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Muet, directory=site))
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{serveur.server_port}"
    cibles = [{"actor_slug": "a", "intent": n, "url": f"{base}/{n}.html"} for n in (*pages, "absente")]
    cibles.append({"actor_slug": "a", "intent": "entiere", "url": f"{base}/simple.html", "full_page": True})
    plan = tmp / "plan.json"
    plan.write_text(json.dumps({"targets": cibles}), encoding="utf-8")
    try:
        r = subprocess.run([sys.executable, "-c", PROFIL_CAPTURE, str(scripts(code, "benchmark")),
                            "--plan", str(plan), "--out", str(tmp / "captures"), "--force"],
                           capture_output=True, text=True)
    finally:
        serveur.shutdown()
    if "PROFIL" not in r.stdout:
        sys.exit("capture.py n'a pas pu tourner :\n" + r.stderr[-800:])
    return json.loads(r.stdout.split("PROFIL")[1])


# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(description="Banc de latence avant / après, sorties comparées.")
    ap.add_argument("--avant", default=REFERENCE, help="référence git (défaut : %(default)s)")
    ap.add_argument("--passages", type=int, default=5)
    ap.add_argument("--pages", type=int, default=40, help="pages du deck témoin")
    ap.add_argument("--capture", action="store_true", help="profiler aussi capture.py")
    args = ap.parse_args()
    if args.pages < 12 or (os.cpu_count() or 1) < 2:
        ap.error("il faut 12 pages et 2 cœurs au moins, sinon le rendu réparti n'est pas comparé")

    ecarts = []
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        corpus, avant = tmp / "corpus", tmp / "avant"
        corpus.mkdir()
        archive = subprocess.run(["git", "-C", str(RACINE), "archive", args.avant],
                                 capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(avant, filter="data")
        corpus_pdf(corpus, args.pages)
        corpus_json(corpus)
        corpus_page_web(corpus)

        sortie = tmp / "sortie"
        cmd_avant, cmd_apres = (commandes(c, corpus, sortie) for c in (avant, RACINE))
        print(f"{os.cpu_count()} cœurs, médiane de {args.passages} passages, avant = {args.avant}\n")
        print(f"{'commande':<28}{'avant':>10}{'après':>10}{'écart':>8}  sorties")
        for nom in cmd_avant:
            temps = {"avant": [], "apres": []}
            vus = []
            for _ in range(args.passages):  # alternés : la charge de la machine pèse autant sur les deux
                for version, code, cmd in (("avant", avant, cmd_avant), ("apres", RACINE, cmd_apres)):
                    duree, produit = executer(cmd[nom], code, sortie)
                    temps[version].append(duree)
                    vus.append(produit)
            differents = sorted({k for p in vus for k in vus[0].keys() | p.keys() if vus[0].get(k) != p.get(k)})
            if differents:
                ecarts.append(f"{nom} : {', '.join(differents[:5])}")
            a, b = statistics.median(temps["avant"]), statistics.median(temps["apres"])
            print(f"{nom:<28}{a * 1000:>7.0f} ms{b * 1000:>7.0f} ms{(b - a) / a:>+8.0%}  "
                  f"{'ÉCART' if differents else 'identiques'} ({len(vus[0]) - 3} fichiers)")

        print("\nÉtapes de extract_pdf sur un cœur")
        etapes = etapes_extract(corpus)
        for etape, s in etapes.most_common():
            print(f"  {etape:<32}{s * 1000:>7.0f} ms{s / etapes.total():>6.0%}")

        if args.capture:
            print("\nÉtapes de capture.py (arbre de travail, 5 cibles locales)")
            profils = [profiler_capture(RACINE, tmp) for _ in range(args.passages)]
            total = statistics.median(p["total"] for p in profils)
            medianes = {e: statistics.median(p.get(e, 0) for p in profils) for e in profils[0]}
            for etape, s in sorted(medianes.items(), key=lambda x: -x[1]):
                print(f"  {etape:<32}{s * 1000:>7.0f} ms{s / total:>6.0%}")

    if ecarts:
        print("\nÉCHEC, sorties différentes :\n  " + "\n  ".join(ecarts), file=sys.stderr)
        return 1
    print("\nOK : toutes les sorties sont identiques.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
