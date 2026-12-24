"""tools/source_copies.py: what is copied and what is taken out first (ADR-0020 D2). No network, no closed repository."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import archive_sources as A
import source_copies as C

URL = "https://example.org/a"
BODY = "The study reports one result. " * 20
PAGE = (f"<html><head><title>A title</title><link rel=license href='https://creativecommons.org/licenses/by/4.0/'></head><body><nav>menu</nav><article><p>{BODY}</p>"
        "<img src=x alt=face><p>Write to jane.doe" + "@" + "example.com or +7 701 " + "123 45 67.</p><div class='post-comments'><b>Commenter Name</b><p>rude<br>words</p></div>"
        "<p>Last line.</p></article><section id=disqus_thread>more</section></body></html>").encode()


class Net:
    def __init__(self, body=PAGE, robots=True, **kw):
        self.answer, self.robots = {"http": 200, "next": None, "media_type": "text/html", "body": body, **kw}, robots

    def hop(self, url):
        return self.answer

    def allowed(self, url):
        return self.robots


def record(**kw):
    check = {"taken": "2026-12-24T10:00:00Z", "text_sha256": "a" * 64, "text_recipe": A.RECIPE}
    return {"url": URL, "class": "page", "state": "live", "checks": [{**check, **kw.pop("check", {})}], **kw}


class T(unittest.TestCase):
    sites = A.Sites()

    def test_redaction(self):
        r = C.redact(PAGE)
        for gone in ("jane", "701", "Commenter", "rude", "menu", "more", "face"):
            self.assertNotIn(gone, r["text"])
        self.assertIn("Last line.", r["text"])
        self.assertEqual((r["title"], r["removed"], r["licence"]), ("A title", {"email": 1, "phone": 1}, "https://creativecommons.org/licenses/by/4.0/"))

    def test_numbers_that_are_not_phones_stay(self):
        text = "n = 355, 2020-07-17, 10.3389/fpsyg.2020.01746, 0009-0004-6680-7349, 1 234 567"
        self.assertEqual(C.PHONE.findall(text), [])

    def test_make(self):
        row, data = C.make(URL, Net(), self.sites, "2026-12-24T10:00:00Z")
        self.assertEqual((row["state"], row["file_sha256"]), ("kept", A.sha(data)))
        self.assertNotIn(b"Commenter", data)
        for net in (Net(robots=False), Net(robots=None), Net(http=403), Net(media_type="application/pdf"), Net(body=b"<p>short"), Net(robots_tag="noindex, noarchive"),
                    Net(body=PAGE.replace(b"<title>", b"<meta name=robots content=noarchive><title>")),
                    Net(http=302, next="https://www.researchgate.net/publication/1")):
            self.assertIsNone(C.make(URL, net, self.sites, "x")[0])
        self.assertIsNone(C.make("https://habr.com/ru/articles/1/", Net(), self.sites, "x")[0])

    def test_wanted(self):
        w = lambda r, index=(), cited=(URL,): C.wanted({r["url"]: r}, index, self.sites, cited)
        self.assertEqual(w(record()), [URL])
        kept = {"url": URL, "state": "kept", "page_text_sha256": "a" * 64}
        self.assertEqual(w(record(), [kept]), [])
        self.assertEqual(w(record(check={"text_sha256": "b" * 64}), [kept]), [URL])
        self.assertEqual(w(record(check={"text_sha256": "b" * 64}), [kept, {**kept, "state": "deleted"}]), [])
        for r in (record(**{"class": "doi"}), record(state="gone"), record(state="refused"), record(check={"text_recipe": "file"}), record(check={"text_sha256": None})):
            self.assertEqual(w(r), [])
        self.assertEqual(w(record(), cited=()), [])
        self.assertEqual(C.outdated([kept, {**kept, "state": "deleted"}], ()), [kept])


if __name__ == "__main__":
    unittest.main()
