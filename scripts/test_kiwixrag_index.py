import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiwixrag_index


def write_script(directory, name, body):
    path = Path(directory) / name
    path.write_text("#!/bin/sh\n" + body + "\n")
    path.chmod(0o755)
    return str(path)


LISTING = """path: A/garden.pdf
title: How to start a vegetable garden
* mime-type: application/pdf
path: A/page.html
title: Garden page
* mime-type: text/html
path: A/notes.txt
title: Notes
* mime-type: text/plain; charset=utf-8
path: A/photo.png
title: Photo
* mime-type: image/png
"""


class ArticleListingTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.zimdump = write_script(self.dir.name, "zimdump", "cat <<'EOF'\n" + LISTING + "EOF")
        self.zim = str(Path(self.dir.name) / "book.zim")

    def test_yields_html_text_and_pdf_with_mime(self):
        self.assertEqual(
            list(kiwixrag_index.iter_articles(self.zimdump, self.zim, 0)),
            [
                ("How to start a vegetable garden", "A/garden.pdf", "application/pdf"),
                ("Garden page", "A/page.html", "text/html"),
                ("Notes", "A/notes.txt", "text/plain; charset=utf-8"),
            ],
        )

    def test_limit_counts_only_indexable_entries(self):
        entries = list(kiwixrag_index.iter_articles(self.zimdump, self.zim, 1))
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0][2], "application/pdf")


class PdfExtractionTests(unittest.TestCase):
    PDF_BYTES = b"%PDF-1.4 fake page stream"

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.zim = str(Path(self.dir.name) / "book.zim")
        self.received = Path(self.dir.name) / "stdin.pdf"
        self.zimdump = write_script(
            self.dir.name, "zimdump", "printf '%s' '%PDF-1.4 fake page stream'"
        )

    def pdftotext(self, body):
        return write_script(self.dir.name, "pdftotext", body)

    def test_streams_pdf_bytes_and_returns_text(self):
        tool = self.pdftotext(
            f"cat > '{self.received}'\n"
            "printf '%s\\n' 'biennials are plants that bloom in their second year'"
        )
        text = kiwixrag_index.read_pdf(self.zimdump, self.zim, "A/garden.pdf", tool)
        self.assertIn("bloom in their second year", text)

    def test_pdftotext_receives_the_raw_pdf(self):
        tool = self.pdftotext(f"cat > '{self.received}'\nprintf '%s\\n' 'text'")
        kiwixrag_index.read_pdf(self.zimdump, self.zim, "A/garden.pdf", tool)
        self.assertEqual(self.received.read_bytes(), self.PDF_BYTES)

    def test_reports_a_pdf_without_a_text_layer(self):
        tool = self.pdftotext("cat > /dev/null\nexit 0")
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            text = kiwixrag_index.read_pdf(self.zimdump, self.zim, "A/garden.pdf", tool)
        self.assertEqual(text, "")
        self.assertIn("no text extracted", stderr.getvalue())
        self.assertIn("no text layer", stderr.getvalue())

    def test_reports_pdftotext_failure(self):
        tool = self.pdftotext("cat > /dev/null\necho 'Syntax Error: Couldnot read' >&2\nexit 1")
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            text = kiwixrag_index.read_pdf(self.zimdump, self.zim, "A/garden.pdf", tool)
        self.assertEqual(text, "")
        self.assertIn("Syntax Error", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
