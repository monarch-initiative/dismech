"""Supplement transcription must preserve visible text and omit field code."""

import io
import zipfile

from scripts.extract_literature_supplements import extract_docx_text, extract_pdf_text


def test_visible_runs_and_table_cells_keep_document_order():
    document = io.BytesIO()
    xml = """<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
    <w:body>
      <w:p><w:r><w:t>CRADD </w:t></w:r><w:r><w:t>p.Arg170His</w:t></w:r></w:p>
      <w:p><w:r><w:instrText>EN.CITE hidden database content</w:instrText></w:r>
        <w:r><w:t>Published citation 13</w:t></w:r></w:p>
      <w:tbl><w:tr><w:tc><w:p><w:r><w:t>FIN38</w:t></w:r></w:p></w:tc>
        <w:tc><w:p><w:r><w:t>Järvelä</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
      <w:p/>
    </w:body></w:document>"""
    with zipfile.ZipFile(document, "w") as archive:
        archive.writestr("word/document.xml", xml)
    assert extract_docx_text(document.getvalue()) == (
        "CRADD p.Arg170His\n\nPublished citation 13\n\nFIN38\n\nJärvelä\n"
    )


def _one_page_pdf(*lines: str) -> bytes:
    """A minimal PDF with one page whose text layer holds ``lines``."""
    content = (
        "BT /F1 12 Tf 72 720 Td 14 TL "
        + " ".join(f"({line}) Tj T*" for line in lines)
        + " ET"
    )
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            "/Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>"
        ),
        f"<< /Length {len(content)} >>\nstream\n{content}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    body, offsets = b"%PDF-1.4\n", []
    for number, obj in enumerate(objects, start=1):
        offsets.append(len(body))
        body += f"{number} 0 obj\n{obj}\nendobj\n".encode()
    xref = len(body)
    body += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    body += "".join(f"{offset:010d} 00000 n \n" for offset in offsets).encode()
    body += (
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
        f"startxref\n{xref}\n%%EOF\n"
    ).encode()
    return body


def test_pdf_text_layer_is_kept_as_extracted_under_a_page_heading():
    text = extract_pdf_text(_one_page_pdf("action tremor in both", "upper limbs, dia-"))
    assert text.startswith("## Page 1\n\n")
    # Line-end hyphenation is left for the reader, not rejoined.
    assert "dia-" in text
    assert "action tremor in both" in text
