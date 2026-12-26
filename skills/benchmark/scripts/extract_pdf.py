#!/usr/bin/env python3
"""
extract_pdf.py — Extract PDF/PPTX pages as high-res PNG images for multimodal reading.

Uses PyMuPDF (fitz) to convert each page to a PNG image at 2x zoom,
enabling Claude's multimodal vision to read tables, charts, images,
and complex layouts that text-only extractors (Docling, pdfplumber) miss.

Usage:
  python scripts/extract_pdf.py <input.pdf> <output_dir> [--pages 1-10] [--zoom 2.0]
  python scripts/extract_pdf.py <input.pptx> <output_dir> [--pages 1-10] [--zoom 2.0]

Output:
  <output_dir>/page-001.png
  <output_dir>/page-002.png
  ...

Requires: pip install pymupdf
"""

import sys
import os
import argparse
import io
import shutil
import tempfile

# Windows UTF-8 fix
if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# En dessous, démarrer des processus coûte plus que le rendu réparti ne gagne.
PARALLEL_MIN_PAGES = 12


def parse_page_range(page_str: str, total_pages: int) -> list[int]:
    """Parse a page range string like '1-10' or '5' or '1-5,8,10-12' into 0-indexed list."""
    pages = []
    for part in page_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            start = max(1, int(start))
            end = min(total_pages, int(end))
            pages.extend(range(start - 1, end))
        else:
            p = int(part) - 1
            if 0 <= p < total_pages:
                pages.append(p)
    return sorted(set(pages))


def render_page(doc, page_num: int, output_dir: str, mat) -> dict:
    """Écrit une page en PNG et rend sa ligne de rapport."""
    page = doc[page_num]
    pix = page.get_pixmap(matrix=mat)
    filename = f"page-{page_num + 1:03d}.png"
    filepath = os.path.join(output_dir, filename)
    pix.save(filepath)
    return {
        "page": page_num + 1,
        "file": filepath,
        "width": pix.width,
        "height": pix.height
    }


def render_share(input_path: str, output_dir: str, pages: list[int], zoom: float) -> list[dict]:
    """Rend une part des pages dans un processus dédié. S'arrête, et arrête les autres parts, à la
    première page qui lève une erreur ou fait parler MuPDF : cette page n'est pas rendue."""
    stop = os.path.join(output_dir, "stop")
    rendered = []
    try:
        import pymupdf
        messages = io.StringIO()
        pymupdf.set_messages(stream=messages)
        with pymupdf.open(input_path) as doc:
            for page_num in pages:
                row = render_page(doc, page_num, output_dir, pymupdf.Matrix(zoom, zoom))
                if messages.getvalue() or os.path.exists(stop):
                    break
                rendered.append(row)
    except Exception:
        pass  # la page est rejouée par le processus principal, qui lèvera la même erreur
    if len(rendered) < len(pages):
        open(stop, "w").close()
    return rendered


def render_parallel(input_path: str, output_dir: str, pages: list[int], zoom: float) -> list[dict]:
    """Répartit les pages sur les cœurs et rend celles du début rendues sans incident. L'appelant
    reprend les suivantes une à une : messages et erreurs restent ceux d'un rendu séquentiel."""
    workers = min(4, os.cpu_count() or 1)
    if workers < 2 or len(pages) < PARALLEL_MIN_PAGES:
        return []
    rendered = []
    try:
        from concurrent.futures import ProcessPoolExecutor
        # Dossier provisoire : les pages rendues après un incident disparaissent avec lui.
        with tempfile.TemporaryDirectory() as tmp:
            with ProcessPoolExecutor(workers) as pool:
                shares = list(pool.map(render_share, [input_path] * workers, [tmp] * workers,
                                       [pages[i::workers] for i in range(workers)], [zoom] * workers))
            for i in range(len(pages)):
                share = shares[i % workers]
                if i // workers >= len(share):
                    break
                row = share[i // workers]
                filepath = os.path.join(output_dir, os.path.basename(row["file"]))
                if os.path.lexists(filepath):
                    os.remove(filepath)  # comme MuPDF : un lien symbolique est remplacé, pas suivi
                shutil.copyfile(row["file"], filepath)
                rendered.append({**row, "file": filepath})
    except Exception:
        pass  # processus indisponibles ou tués : le rendu séquentiel prend la suite
    return rendered


def extract_pages(input_path: str, output_dir: str, pages: list[int] | None = None, zoom: float = 2.0):
    """Extract PDF/PPTX pages as PNG images."""
    try:
        import fitz
    except ImportError:
        print("ERROR: PyMuPDF not installed. Run: pip install pymupdf", file=sys.stderr)
        sys.exit(1)

    if not os.path.exists(input_path):
        print(f"ERROR: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(input_path)
    total = doc.page_count

    if pages is None:
        pages = list(range(total))

    mat = fitz.Matrix(zoom, zoom)
    pages = [p for p in pages if p < total]

    # PDF seulement : chaque processus rouvre le document, et un PPTX serait remis en page à chaque fois.
    extracted = render_parallel(input_path, output_dir, pages, zoom) if doc.is_pdf else []
    for page_num in pages[len(extracted):]:
        extracted.append(render_page(doc, page_num, output_dir, mat))

    doc.close()
    return extracted


def main():
    parser = argparse.ArgumentParser(description="Extract PDF/PPTX pages as PNG images")
    parser.add_argument("input", help="Path to PDF or PPTX file")
    parser.add_argument("output_dir", help="Directory to save PNG images")
    parser.add_argument("--pages", help="Page range (e.g., '1-10', '5', '1-5,8,10-12'). Default: all pages", default=None)
    parser.add_argument("--zoom", type=float, default=2.0, help="Zoom factor for image quality (default: 2.0)")

    args = parser.parse_args()

    # Detect total pages first
    try:
        import fitz
    except ImportError:
        print("ERROR: PyMuPDF not installed. Run: pip install pymupdf", file=sys.stderr)
        sys.exit(1)

    doc = fitz.open(args.input)
    total = doc.page_count
    doc.close()

    # Parse page range
    pages = None
    if args.pages:
        pages = parse_page_range(args.pages, total)

    # Extract
    results = extract_pages(args.input, args.output_dir, pages, args.zoom)

    # Report
    print(f"Extracted {len(results)} pages from {os.path.basename(args.input)}")
    print(f"Output: {args.output_dir}")
    print(f"Total pages in document: {total}")
    for r in results:
        print(f"  page-{r['page']:03d}.png ({r['width']}x{r['height']})")


if __name__ == "__main__":
    main()
