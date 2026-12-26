"""L'encodage réparti d'extract_pdf doit donner exactement le rendu sur un cœur."""
import io
import sys
from pathlib import Path

import pytest

pymupdf = pytest.importorskip("pymupdf")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import extract_pdf  # noqa: E402


@pytest.fixture
def pdf(tmp_path):
    doc = pymupdf.open()
    for n in range(15):
        page = doc.new_page(width=300 + n, height=200)
        page.insert_text((20, 40), f"Page {n + 1}")
        page.set_rotation(90 * (n % 4))
    doc.save(tmp_path / "doc.pdf")
    return tmp_path / "doc.pdf"


def rendre(monkeypatch, pdf, coeurs, pages=None):
    """Rend le PDF comme sur une machine à `coeurs` cœurs : (rapport, fichiers)."""
    monkeypatch.setattr(extract_pdf.os, "cpu_count", lambda: coeurs)
    sortie = pdf.parent / f"sortie-{coeurs}"
    rapport = extract_pdf.extract_pages(str(pdf), str(sortie), pages)
    for ligne in rapport:
        ligne["file"] = Path(ligne["file"]).relative_to(sortie)
    return rapport, {f.name: f.read_bytes() for f in sortie.iterdir()}


@pytest.fixture
def repartis(monkeypatch):
    """Nombre de pages acceptées du rendu réparti, à chaque appel."""
    vus, vrai = [], extract_pdf.render_parallel

    def suivre(*a):
        rendu = vrai(*a)
        vus.append(len(rendu))
        return rendu

    monkeypatch.setattr(extract_pdf, "render_parallel", suivre)
    return vus


@pytest.mark.parametrize("coeurs", [2, 4])
@pytest.mark.parametrize("pages, nb", [(None, 15), ([14, *range(12), 99], 13)])
def test_reparti_identique_au_sequentiel(monkeypatch, pdf, repartis, coeurs, pages, nb):
    attendu = rendre(monkeypatch, pdf, 1, pages)
    assert rendre(monkeypatch, pdf, coeurs, pages) == attendu
    assert repartis == [0, nb]


def test_message_mupdf_garde_sa_place(monkeypatch, pdf, repartis):
    doc = pymupdf.open(pdf)
    doc.update_stream(doc[7].get_contents()[0], b"/Absente Do")
    doc.saveIncr()
    messages = io.StringIO()
    monkeypatch.setattr(pymupdf, "_g_out_message", messages)
    attendu = rendre(monkeypatch, pdf, 1)
    assert messages.getvalue().count("MuPDF error") == 1
    assert rendre(monkeypatch, pdf, 2) == attendu
    assert messages.getvalue().count("MuPDF error") == 2
    assert repartis[1] <= 7


def test_erreur_d_ecriture_meme_message_memes_fichiers(monkeypatch, pdf):
    erreurs = []
    for coeurs in (1, 2):
        sortie = pdf.parent / f"sortie-{coeurs}"
        (sortie / "page-006.png" / "x").mkdir(parents=True)  # la page 6 ne pourra pas être écrite
        with pytest.raises(Exception) as e:
            rendre(monkeypatch, pdf, coeurs)
        erreurs.append((e.type, str(e.value).replace(str(sortie), ""), sorted(f.name for f in sortie.iterdir())))
    assert erreurs[0] == erreurs[1]
    assert erreurs[0][2] == [f"page-{n:03d}.png" for n in range(1, 7)]


def test_fichiers_existants_remplaces(monkeypatch, pdf):
    attendu = rendre(monkeypatch, pdf, 1)
    ailleurs = pdf.parent / "ailleurs.png"
    ailleurs.write_bytes(b"intact")
    (pdf.parent / "sortie-2").mkdir()
    (pdf.parent / "sortie-2" / "page-003.png").symlink_to(ailleurs)
    (pdf.parent / "sortie-2" / "page-004.png").write_bytes(b"ancien")
    assert rendre(monkeypatch, pdf, 2) == attendu
    assert ailleurs.read_bytes() == b"intact"
