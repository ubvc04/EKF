from __future__ import annotations

import logging
from pathlib import Path

from app.core.config import settings

logger = logging.getLogger(__name__)


def extract_text(file_path: str) -> list[dict]:
    """Return list of {page_number, section, text}."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return _extract_pdf(path)
    if suffix == ".docx":
        return _extract_docx(path)
    if suffix == ".txt":
        return _extract_txt(path)
    if suffix == ".pptx":
        return _extract_pptx(path)
    if suffix == ".xlsx":
        return _extract_xlsx(path)
    raise ValueError(f"Unsupported file type: {suffix}")


def _extract_pdf(path: Path) -> list[dict]:
    import fitz  # PyMuPDF

    pages: list[dict] = []
    with fitz.open(path) as doc:
        for i, page in enumerate(doc, start=1):
            text = page.get_text("text") or ""
            if not text.strip() and settings.ocr_enabled:
                text = _ocr_pdf_page(page)
            pages.append({"page_number": i, "section": f"Page {i}", "text": text.strip()})
    return pages


def _ocr_pdf_page(page) -> str:
    if not settings.ocr_enabled:
        return ""
    try:
        import pytesseract
        from PIL import Image
        import io

        if settings.tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = settings.tesseract_cmd
        pix = page.get_pixmap()
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        return pytesseract.image_to_string(img) or ""
    except Exception as e:
        logger.warning("OCR failed: %s", e)
        return ""


def _extract_docx(path: Path) -> list[dict]:
    from docx import Document

    doc = Document(str(path))
    paragraphs = []
    current_section = "Document"
    for p in doc.paragraphs:
        style = (p.style.name or "").lower() if p.style else ""
        text = (p.text or "").strip()
        if not text:
            continue
        if "heading" in style:
            current_section = text[:120]
        paragraphs.append((current_section, text))
    # chunk by rough pages/blocks
    blocks: list[dict] = []
    buf = []
    section = "Document"
    char_count = 0
    page = 1
    for sec, text in paragraphs:
        if sec != section and buf:
            blocks.append({"page_number": page, "section": section, "text": "\n".join(buf)})
            buf = []
            char_count = 0
            page += 1
        section = sec
        buf.append(text)
        char_count += len(text)
        if char_count > 1800:
            blocks.append({"page_number": page, "section": section, "text": "\n".join(buf)})
            buf = []
            char_count = 0
            page += 1
    if buf:
        blocks.append({"page_number": page, "section": section, "text": "\n".join(buf)})
    return blocks or [{"page_number": 1, "section": "Document", "text": ""}]


def _extract_txt(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    return [{"page_number": 1, "section": "Text Document", "text": text.strip()}]


def _extract_pptx(path: Path) -> list[dict]:
    from pptx import Presentation

    prs = Presentation(str(path))
    slides = []
    for i, slide in enumerate(prs.slides, start=1):
        texts = []
        title = f"Slide {i}"
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text:
                val = shape.text.strip()
                if val:
                    if shape == slide.shapes.title and val:
                        title = val[:120]
                    texts.append(val)
        slides.append({"page_number": i, "section": title, "text": "\n".join(texts)})
    return slides or [{"page_number": 1, "section": "Presentation", "text": ""}]


def _extract_xlsx(path: Path) -> list[dict]:
    from openpyxl import load_workbook

    wb = load_workbook(str(path), data_only=True)
    rows_out = []
    page = 1
    for sheet in wb.worksheets:
        lines = [f"Sheet: {sheet.title}"]
        for row in sheet.iter_rows(values_only=True):
            vals = [str(c).strip() for c in row if c is not None and str(c).strip()]
            if vals:
                lines.append(" | ".join(vals))
        text = "\n".join(lines)
        # split large sheets
        for part in _split_text(text, 1800):
            rows_out.append({"page_number": page, "section": sheet.title, "text": part})
            page += 1
    return rows_out or [{"page_number": 1, "section": "Workbook", "text": ""}]


def _split_text(text: str, max_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    parts = []
    start = 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        parts.append(text[start:end])
        start = end
    return parts
