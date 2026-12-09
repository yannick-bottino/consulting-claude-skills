# PDF Extraction Routing
<!-- Loaded on demand by SKILL.md Step 2 -->

## Step 2: Extraction routing (per page)

Routing happens **per page**, never per document. Document-level averages hide scanned pages inside text-heavy documents (measured on a real 114-PDF corpus, 1,355 pages: 35 pages with an image and no text were never sent to vision under document-level routing). The document `routing_classification` (SCANNED / TEXT-HEAVY / MIXED) stays in the manifest as a **descriptive label only**. It no longer decides anything.

### Routing matrix

| Page class | Condition (any rule) | Extractor | Tokens |
| ---------- | -------------------- | --------- | ------ |
| Difficult | (a) scan, (b) garbled text layer, (c) diagram/screenshot, (d) page of screenshots | PNG + Read tool vision | ~700 per page |
| Easy | none of the rules above (blank page without image included) | PyMuPDF text + tables (route 2b) | 0 |
| Sampled easy page | 1 easy page in 10 per document, chosen deterministically | PyMuPDF text, plus Read tool check (route 2c) | ~700 per sampled page |
| Escalated easy page | easy page of a document whose sample failed | PNG + Read tool vision, within the escalation cap | ~700 per page |
| DOCX / PPTX | n/a | python-docx / python-pptx | 0 |

A document whose pages are all difficult behaves like the former SCANNED route (route 2a): same PNGs, same instruction, same output.

### Per-page pre-analysis (Step 1c)

```python
import re, pymupdf

TOKEN_RE = re.compile(r"[0-9a-zà-öø-ÿ]{3,}")

def distinct_tokens(text):
    return set(TOKEN_RE.findall(text.lower()))

def image_cover(page):
    """Share of the page area covered by images, capped at 1.
    Sum of image rectangles clipped to the page (overlaps counted twice, hence the cap)."""
    page_area = page.rect.width * page.rect.height
    if page_area <= 0:
        return 0.0
    covered = 0.0
    for info in page.get_image_info():
        rect = pymupdf.Rect(info["bbox"]) & page.rect   # clip to page
        if not rect.is_empty:
            covered += rect.width * rect.height
    return min(1.0, covered / page_area)

def preanalyze_page(page, page_num):
    text = page.get_text("text")
    tokens = text.split()
    n_tokens = max(len(tokens), 1)
    return {
        "page": page_num,
        "words": len(tokens),
        "distinct_tokens": len(distinct_tokens(text)),
        "images": len(page.get_images()),
        "image_cover": round(image_cover(page), 3),
        "cid_share": sum(t.startswith("(cid:") for t in tokens) / n_tokens,
        "garbled_share": sum(c == "�" or (ord(c) < 32 and c not in "\n\r\t")
                             for c in text) / max(len(text), 1),
    }
```

### Difficult-page rules

A page is **difficult** (Read tool vision) if ANY of these holds:

| Rule | Condition | Targets |
| ---- | --------- | ------- |
| (a) scan | `distinct_tokens < 12` AND `image_cover >= 0.30` | Scanned page. A cover page with a small logo stays easy (low cover) |
| (b) garbled text layer | `cid_share > 0.10` OR `garbled_share > 0.05` | Fonts without Unicode mapping: text exists but is unreadable |
| (c) diagram / screenshot | `image_cover > 0.40` AND `words < 80` | Full-page diagram, chart or screenshot with a few labels |
| (d) page of screenshots | `images >= 3` AND `words < 150` AND `image_cover >= 0.20` | Former `image_heavy_pages` rule, plus a cover floor so a row of small icons does not qualify |

Otherwise the page is **easy**. A blank page without image is easy (nothing to read).

```python
def is_difficult(p):
    if p["distinct_tokens"] < 12 and p["image_cover"] >= 0.30:
        return True
    if p["cid_share"] > 0.10 or p["garbled_share"] > 0.05:
        return True
    if p["image_cover"] > 0.40 and p["words"] < 80:
        return True
    if p["images"] >= 3 and p["words"] < 150 and p["image_cover"] >= 0.20:
        return True
    return False

def preanalyze_pdf(file_path):
    doc = pymupdf.open(str(file_path))
    pages = [preanalyze_page(doc[i], i + 1) for i in range(len(doc))]
    doc.close()
    n = max(len(pages), 1)
    avg_words = sum(p["words"] for p in pages) / n
    avg_images = sum(p["images"] for p in pages) / n
    # Descriptive label only (manifest field routing_classification)
    if avg_words < 10:
        label = "SCANNED"
    elif avg_images < 25 and sum(p["images"] for p in pages) < 1500 and avg_words > 100:
        label = "TEXT-HEAVY"
    else:
        label = "MIXED"
    return {
        "page_count": len(pages),
        "classification": label,
        "avg_words_per_page": round(avg_words, 2),
        "avg_images_per_page": round(avg_images, 2),
        "difficult_pages": [p["page"] for p in pages if is_difficult(p)],
        "pages": pages,
    }
```

### Vision budget

Maximum number of pages sent to the Read tool in one invocation: **300 by default**, overridable by the user in the invocation ("budget vision 150 pages", "no vision budget" for unlimited). Recorded in the manifest as `vision_budget` and `vision_pages_used`.

Spending order inside a document: (1) difficult pages, (2) sample, (3) escalation. Documents are processed in folder order. Pages already parsed in incremental mode (UNCHANGED files) cost nothing. Once the budget is reached, continue with free extraction for everything left and list the affected pages in `unverified_pages` (difficult pages not read by vision, sampled pages not checked, and easy pages left out of an escalation). A document that ends with unread difficult pages gets status PARTIAL.

### 2a. Difficult-page route (vision)

For each difficult page, convert the page to PNG and use Claude's native Read tool (multimodal vision). A document whose pages are all difficult is the former SCANNED route.

```python
import pymupdf

def render_pages(file_path, page_numbers, output_root):
    """Convert the given pages (1-based) to PNG and return their paths for Read tool processing."""
    doc = pymupdf.open(str(file_path))
    png_dir = output_root / "_vision_queue" / safe_folder_name(str(file_path))
    png_dir.mkdir(parents=True, exist_ok=True)

    png_paths = {}
    for n in page_numbers:
        png_path = png_dir / f"page_{n:03d}.png"
        if not png_path.exists():
            pix = doc[n - 1].get_pixmap(dpi=150)
            pix.save(str(png_path))
        png_paths[n] = png_path

    doc.close()
    return png_paths
```

Then, for each PNG, use the Read tool with this instruction:
> Transcribe ALL text visible on this page: titles, body text, tables, lists, dates, names, numbers, amounts, signatures, stamps, logos. For tables use Markdown table format. For charts/diagrams describe type, axes, values, trends. Do not summarize — transcribe faithfully.

Merge the transcriptions into the final .md, page by page, with `## Page N` headers (transcription for difficult pages, PyMuPDF text and tables for easy pages).

**Parallelization**: For large batches of difficult pages, group them into batches of ~15-20 pages and process in parallel subagents. Each subagent reads its assigned PNGs and writes the transcriptions. Count the pages against the vision budget before dispatch.

### 2b. PyMuPDF text route (easy pages)

Adaptation note (2026-07-28 source cleanup): this route previously used a third-party PDF-to-markdown extractor. PyMuPDF is now the sole PDF text extractor, so this route uses the same full text+table extraction shown in the Fallback route below (2d): what was a fallback for that extractor's failures is now the primary implementation.

```python
import pymupdf

doc = pymupdf.open(str(file_path))
md_parts = []

for page_num in range(len(doc)):
    if (page_num + 1) in vision_pages:   # difficult or escalated pages: transcription from route 2a
        continue
    page = doc[page_num]
    md_parts.append(f"## Page {page_num + 1}\n\n")

    tables = page.find_tables()
    if tables.tables:
        for tab in tables.tables:
            rows = tab.extract()
            if rows:
                header = rows[0]
                md_parts.append("| " + " | ".join(str(c) if c else "" for c in header) + " |\n")
                md_parts.append("| " + " | ".join("---" for _ in header) + " |\n")
                for row in rows[1:]:
                    md_parts.append("| " + " | ".join(str(c) if c else "" for c in row) + " |\n")
                md_parts.append("\n")

    text = page.get_text("text")
    md_parts.append(text + "\n")

doc.close()
md = "\n".join(md_parts)   # in practice, merge by page number with the route 2a transcriptions
```

Output: markdown with tables, page anchors, and body text. Zero tokens consumed.

### 2c. Sample check of the free extraction

PyMuPDF can return text that is present but incomplete (text embedded in screenshots, partial layers). Document-level averages and the page rules above cannot see it. A sample check reads a few easy pages with vision and compares.

**Sample selection** (deterministic, per document):
- Eligible pages: easy pages with `distinct_tokens >= 12`.
- Sample every 10th eligible page (eligible indices 0, 10, 20, ...). At least one page (the first eligible) per document if any eligible page exists. No eligible page: `sample_check = "skipped"`.

**Comparison**: read the sampled page with the Read tool (same instruction as 2a), then compare the transcription with the PyMuPDF text of that page:

```python
def compare_sample(pymupdf_text, transcription):
    ref = distinct_tokens(pymupdf_text)
    got = distinct_tokens(transcription)
    recall = len(ref & got) / len(ref) if ref else 1.0
    added = got - ref
    added_share = len(added) / len(got) if got else 0.0
    failed = (1 - recall) > 0.35 or (added_share > 0.30 and len(added) >= 20)
    return {"recall": recall, "added": len(added), "added_share": added_share, "failed": failed}
```

- recall = share of PyMuPDF distinct tokens found in the transcription.
- added = transcription distinct tokens absent from PyMuPDF text.
- The sample **fails** if `(1 - recall) > 0.35` OR (`added_share > 0.30` AND `added >= 20`). One failed sampled page fails the document's check.

**Calibration** (real run, 2026-12-09): clean native pages added 0 to 17 % of tokens (at most 17 words) with recall 1.0. Pages whose text sat in screenshots added 56 to 83 %. The thresholds sit between these two groups.

**Use of the transcription**: when the sample passes, the PyMuPDF text stays as page text and the transcription is discarded. When it fails, the transcription replaces the PyMuPDF text for that page.

**Escalation on failure**: set `escalated = true`. The document's remaining easy pages go to vision (route 2a), in page order, as long as the document's escalation spend stays at or below **20 % of the run's vision budget** (60 pages for the default 300) and the run budget is not reached. Easy pages left unread are recorded in `unverified_pages` and keep their PyMuPDF text.

### Manifest fields written by this step

Per file: `difficult_pages`, `sampled_pages`, `sample_check` (`passed` / `failed` / `skipped`), `escalated`, `vision_pages_read`, `unverified_pages`. Per run: `vision_budget`, `vision_pages_used`. See [manifest-schema.md](manifest-schema.md).

### 2d. Fallback route

Adaptation note (2026-07-28 source cleanup): this section previously documented the fallback used when the prior third-party extractor raised an exception. It is retained as the reference implementation for PyMuPDF's own text+table extraction (now shared by 2b and 2c above), and still applies verbatim if PyMuPDF itself raises an exception on a specific PDF:

```python
import pymupdf

doc = pymupdf.open(str(file_path))
md_parts = []

for page_num in range(len(doc)):
    page = doc[page_num]
    md_parts.append(f"## Page {page_num + 1}\n\n")

    # Tables
    tables = page.find_tables()
    if tables.tables:
        for tab in tables.tables:
            rows = tab.extract()
            # Format as markdown table
            if rows:
                header = rows[0]
                md_parts.append("| " + " | ".join(str(c) if c else "" for c in header) + " |\n")
                md_parts.append("| " + " | ".join("---" for _ in header) + " |\n")
                for row in rows[1:]:
                    md_parts.append("| " + " | ".join(str(c) if c else "" for c in row) + " |\n")
                md_parts.append("\n")

    # Text
    text = page.get_text("text")
    md_parts.append(text + "\n")

    # Images (detect only, cannot describe without Read tool)
    images = page.get_images()
    if images:
        md_parts.append(f"\n[{len(images)} image(s) detected on this page - use Read tool for descriptions]\n\n")

doc.close()
md = "\n".join(md_parts)
```

### 2e. DOCX extraction

```python
from docx import Document

doc = Document(str(file_path))
md_parts = []

for para in doc.paragraphs:
    if para.style.name.startswith("Heading"):
        level = int(para.style.name[-1]) if para.style.name[-1].isdigit() else 2
        md_parts.append(f"{'#' * level} {para.text}\n\n")
    elif para.text.strip():
        md_parts.append(f"{para.text}\n\n")

for table in doc.tables:
    rows = []
    for row in table.rows:
        cells = [cell.text.strip() for cell in row.cells]
        rows.append(cells)
    if rows:
        md_parts.append("| " + " | ".join(rows[0]) + " |\n")
        md_parts.append("| " + " | ".join("---" for _ in rows[0]) + " |\n")
        for row in rows[1:]:
            md_parts.append("| " + " | ".join(row) + " |\n")
        md_parts.append("\n")

md = "\n".join(md_parts)
```

### 2f. PPTX extraction

```python
from pptx import Presentation

prs = Presentation(str(file_path))
md_parts = []

for slide_num, slide in enumerate(prs.slides, 1):
    md_parts.append(f"## Slide {slide_num}\n\n")

    for shape in slide.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                if para.text.strip():
                    md_parts.append(f"{para.text}\n\n")
        if shape.has_table:
            table = shape.table
            rows = []
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                rows.append(cells)
            if rows:
                md_parts.append("| " + " | ".join(rows[0]) + " |\n")
                md_parts.append("| " + " | ".join("---" for _ in rows[0]) + " |\n")
                for row in rows[1:]:
                    md_parts.append("| " + " | ".join(row) + " |\n")
                md_parts.append("\n")

    # Speaker notes
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        notes = slide.notes_slide.notes_text_frame.text.strip()
        if notes:
            md_parts.append(f"**Speaker notes**: {notes}\n\n")

md = "\n".join(md_parts)
```

### Output format (.md files)

Every generated .md file starts with a metadata header:

```markdown
# [Original filename]
<!-- Parsed: [ISO date] | Extractor: [pymupdf/pymupdf+read_tool/read_tool_vision/python-docx/python-pptx] | Pages: [N] | Words: [N] | Classification: [TEXT-HEAVY/MIXED/SCANNED/N/A] | Vision pages: [N] -->
<!-- Source: [full original path] -->

## Page 1
[Content: PyMuPDF text, or Read tool transcription for vision pages]
```
