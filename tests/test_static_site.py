from pathlib import Path
from html.parser import HTMLParser
import unittest


ROOT = Path(__file__).parents[1]

class ContactPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

class StaticSiteTests(unittest.TestCase):
    def test_pages_have_document_and_local_asset_contract(self):
        pages = list(ROOT.glob("*.html"))
        self.assertGreaterEqual(len(pages), 2)
        for page in pages:
            html = page.read_text(encoding="utf-8")
            self.assertRegex(html.lower(), r"<!doctype html>", page.name)
            self.assertRegex(html, r'<html[^>]+lang=', page.name)
            self.assertRegex(html, r"<title>[^<]+</title>", page.name)

    def test_contact_fields_cannot_be_serialized_into_the_url(self):
        html = (ROOT / "fale_conosco.html").read_text(encoding="utf-8")
        page = ContactPage()
        page.feed(html)
        forms = [attrs for tag, attrs in page.tags if tag == "form"]
        self.assertEqual(forms, [{"id": "contato", "name": "formulario"}])
        inputs = [attrs for tag, attrs in page.tags if tag in {"input", "textarea"}]
        self.assertTrue(inputs)
        self.assertTrue(all("name" not in attrs for attrs in inputs))
        self.assertIn(("script", {"defer": None, "src": "js/complemento.js"}), page.tags)


if __name__ == "__main__":
    unittest.main()
