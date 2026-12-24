"""tools/source_copies.py: what is copied, what is taken out first, and the store (ADR-0020 D2). No network, no closed repository."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import archive_sources as A
import source_copies as C

URL = "https://example.org/a"
BODY = "The study reports one result. " * 20
AT = "@"
PAGE = (f"<html><head><title>A title</title><link rel=license href='https://creativecommons.org/licenses/by/4.0/'></head><body><nav>menu</nav><article><p>{BODY}</p>"
        "<img src=x alt=face><p>Write to jane.doe" + AT + "example.com or +7 701 " + "123 45 67.</p><div class='post-comments'><b>Commenter Name</b><p>rude<br>words</p></div>"
        "<p hidden>secret part</p><p>Last line.</p></article><section id=disqus_thread>more</section></body></html>")


class Net:
    def __init__(self, body=PAGE, robots=True, **kw):
        self.answer, self.robots = {"http": 200, "next": None, "media_type": "text/html", "body": body.encode(), **kw}, robots

    def hop(self, url):
        return self.answer

    def allowed(self, url):
        return self.robots


class Remote:
    """The closed repository in memory. `fail` names the call that breaks."""

    def __init__(self):
        self.text, self.files, self.fail, self.log = "", {}, None, []

    def step(self, name):
        self.log.append(name)
        if self.fail == name:
            self.fail = None
            raise SystemExit("broken")

    def read_index(self):
        return [json.loads(l) for l in self.text.splitlines()]

    def push_index(self, text):
        self.step("push")
        self.text = text

    def assets(self):
        return set(self.files)

    def upload(self, name, data):
        self.step("upload")
        self.files[name] = data

    def delete(self, name):
        self.step("delete")
        del self.files[name]


def record(**kw):
    check = {"taken": "2026-12-24T10:00:00Z", "final_url": URL, "text_sha256": "a" * 64, "text_recipe": A.RECIPE}
    return {"url": URL, "class": "page", "state": "live", "checks": [{**check, **kw.pop("check", {})}], **kw}


def wanted(r, index=(), cited=(URL,)):
    return C.wanted({r["url"]: r}, index, A.Sites(), cited)


def made(url=URL, now="2026-12-24T10:00:00Z", sha="a" * 64):
    return C.make(url, sha, Net(), A.Sites(), now)


class Redaction(unittest.TestCase):
    def test_page(self):
        r = C.redact(PAGE.encode())
        for gone in ("jane", "701", "Commenter", "rude", "menu", "more", "face", "secret"):
            self.assertNotIn(gone, r["text"])
        self.assertIn("Last line.", r["text"])
        self.assertEqual((r["title"], r["removed"], r["licence"], r["unclear"]), ("A title", {"email": 1, "phone": 1}, "https://creativecommons.org/licenses/by/4.0/", False))

    def test_comment_sections(self):
        for open_, close in (("<div class=CommentsList>", "</div>"), ("<div class=commentsSection>", "</div>"), ("<div data-testid=comments>", "</div>"),
                             ("<custom-comments>", "</custom-comments>"), ("<p itemprop=comment>", "</p>"), ("<div role=comment>", "</div>"),
                             ("<div class=testimonial>", "</div>"), ("<ul class=liked-by>", "</ul>"), ("<ul class=attendees>", "</ul>"), ("<div class=reviews>", "</div>"),
                             ("<div class=review-list>", "</div>"), ("<div id=hypercomments_widget>", "</div>"), ("<div data-comment-id=5>", "</div>")):
            r = C.redact(f"<article>{BODY}{open_}Commenter Name{close} After.</article>".encode())
            self.assertNotIn("Commenter", r["text"], open_)
            self.assertIn("After.", r["text"], open_)

    def test_unclear_pages_are_not_copied(self):
        for body in (f"<article>{BODY}<h3>Comments (3)</h3><p>Commenter Name</p></article>", f"<div class=comments-enabled><article>{BODY}</article></div>",
                     f"<article>{BODY}<h2>Комментарии</h2><p>Имя</p></article>"):
            self.assertEqual(C.make(URL, "a", Net(body), A.Sites(), "x"), (None, "comments cannot be told from the text"))
        self.assertFalse(C.redact(f"<article class='peer-review review-article'>{BODY}</article>".encode())["unclear"])

    def test_personal_data(self):
        for s in ("jane at " + "example dot com", "jane [at] " + "example [dot] com", "@jane_doe", "https://t.me" + "/jane", "WhatsApp 8701" + "1234567", "Telegram: @jane", "020 7946 0958",
                  "+1\u2011202\u2011555\u20110100", "8701" + "1234567", "born 12 March 1980", "Date of birth: 12.03.1980", "passport N1234567", "192.168.10.20",
                  "https://example.org/x?utm_source=a&uid=7", "Telegram @jane_d", "WhatsApp +7 701 " + "1234567", "Signal: +7 701 " + "1234567", "Instagram: jane_doe", "Skype: jane.smith", "Skype: live:jane", "Instagram: jane.doe_k",
                  "8 (7172) 55-44-33", "(020) 7946-0958", "12.03.1980 г.р."):
            left = C.take_out(f"Before {s} after", {})
            self.assertIn("removed]", left, s)
            for part in ("jane", "7011", "0958", "0100", "1980", "1234567", "192", "uid", "7172"):
                self.assertNotIn(part, left, s)

    def test_evidence_stays(self):
        for s in ("EEG signal processing was used", "signal-to-noise ratio", "signal amplitude 2020", "Signal analysis", "Telegram channels", "a skype-based protocol",
                  "peaked at 9.5 Hz", "at p.001", "at 0.05 level", "at 10.5 kHz", "shown at Fig.2", "published at doi.org", "born between 2001 and 2003",
                  "signal 12 dB at 40 Hz", "the Instagram study", "Telegram: channels spread the news", "Viber 5 000 000 users"):
            self.assertEqual(C.take_out(s, {}), s)
        s = "n = 355, 2020-07-17, 10.3389/fpsyg.2020.01746, 0009-0004-6680-7349, 1 234 567, p < 0.001, 16.5 %, looked at the data. In 2020 we"
        self.assertEqual(C.take_out(s, {}), s)


class Selection(unittest.TestCase):
    def test_make(self):
        row, data = made()
        self.assertEqual((row["state"], row["file_sha256"], row["record_sha256"]), ("uploading", A.sha(data), "a" * 64))
        self.assertNotIn(b"Commenter", data)
        for net in (Net(robots=False), Net(robots=None), Net(http=403), Net(media_type="application/pdf"), Net("<p>short"), Net(robots_tag="nofollow, noarchive"),
                    Net(PAGE.replace("<title>", "<meta name=robots content=noarchive><title>")), Net(http=302, next="https://www.researchgate.net/publication/1")):
            self.assertIsNone(C.make(URL, "a", net, A.Sites(), "x")[0])
        self.assertIsNone(C.make("https://habr.com/ru/articles/1/", "a", Net(), A.Sites(), "x")[0])

    def test_redirect_to_a_removed_page(self):
        net = Net()
        other = "https://example.org/b"
        net.hop = lambda u: {"http": 302, "next": other} if u == URL else net.answer
        self.assertEqual(C.make(URL, "a", net, A.Sites(), "x")[0]["final_url"], other)
        self.assertIsNone(C.make(URL, "a", net, A.Sites(), "x", C.never_copied([{"url": other, "state": "never"}]))[0])

    def test_removal_request_as_people_write_it(self):
        recs = {URL: record()}
        for u in (URL + "#comment-5", URL + "?utm_source=x", "http://www.example.org/A/"):
            self.assertEqual(C.requested(u, recs, []), URL)
        with self.assertRaises(SystemExit):
            C.requested("https://example.org/unknown", recs, [])

    def test_wanted(self):
        kept = {"url": URL, "state": "kept", "record_sha256": "a" * 64}
        new = record(check={"text_sha256": "b" * 64})
        self.assertEqual(wanted(record()), [URL])
        self.assertEqual(wanted(record(), [kept]), [])
        self.assertEqual(wanted(new, [kept]), [URL])
        self.assertEqual(wanted(record(), [{**kept, "state": "retired"}]), [URL])
        for never in (URL, "http://www.example.org/A/"):
            self.assertEqual(wanted(new, [{"url": never, "state": "never"}]), [])
        self.assertEqual(wanted(record(check={"final_url": "https://example.org/b"}), [{"url": "https://example.org/b", "state": "never"}]), [])
        for r in (record(**{"class": "doi"}), record(state="gone"), record(state="refused"), record(check={"text_recipe": "file"}), record(check={"text_sha256": None})):
            self.assertEqual(wanted(r), [])
        self.assertEqual(wanted(record(), cited=()), [])


class Storing(unittest.TestCase):
    def setUp(self):
        self.remote = Remote()

    def states(self):
        return [i["state"] for i in self.remote.read_index()]

    def test_add_and_remove(self):
        s, (row, data) = C.Store(self.remote), made()
        s.add(row, data)
        self.assertEqual((self.states(), len(self.remote.files)), (["kept"], 1))
        self.assertEqual(s.remove("http://www.example.org/a/"), 1)
        self.assertEqual((set(self.states()), self.remote.files), ({"never"}, {}))
        self.assertEqual(wanted(record(check={"text_sha256": "b" * 64}), self.remote.read_index()), [])

    def test_request_before_any_copy_is_remembered(self):
        self.assertEqual(C.Store(self.remote).remove(URL), 0)
        self.assertEqual(wanted(record(), self.remote.read_index()), [])

    def test_crash_at_any_step_heals(self):
        for call, then in (("upload", []), ("push", None)):
            self.remote = Remote()
            s, (row, data) = C.Store(self.remote), made()
            self.remote.fail = call
            with self.assertRaises(SystemExit):
                s.add(row, data)
            C.Store(self.remote)
            self.assertEqual(self.states(), [], call)
            self.assertEqual(self.remote.files, {}, call)

    def test_crash_after_upload_keeps_the_copy_findable(self):
        s, (row, data) = C.Store(self.remote), made()
        upload = self.remote.upload

        def then_break(name, d):
            upload(name, d)
            self.remote.fail = "push"
        self.remote.upload = then_break
        with self.assertRaises(SystemExit):
            s.add(row, data)
        self.assertEqual((self.states(), len(self.remote.files)), (["uploading"], 1))
        self.assertEqual(C.Store(self.remote).remove(URL), 1)
        self.assertEqual(self.remote.files, {})

    def test_removal_is_written_before_the_file_goes(self):
        s, (row, data) = C.Store(self.remote), made()
        s.add(row, data)
        self.remote.fail = "delete"
        with self.assertRaises(SystemExit):
            s.remove(URL)
        self.assertEqual(self.states(), ["never"])
        C.Store(self.remote)
        self.assertEqual(self.remote.files, {})

    def test_file_unknown_to_the_index_is_deleted(self):
        self.remote.files["f.txt"] = b"x"
        C.Store(self.remote)
        self.assertEqual(self.remote.files, {})

    def test_prune_and_changed_text(self):
        s, (row, data) = C.Store(self.remote), made()
        with self.assertRaises(SystemExit):
            s.add(row, data + b"x")
        s.add(row, data)
        self.assertEqual(len(s.prune({URL})), 0)
        self.assertEqual(len(s.prune(set())), 1)
        self.assertEqual((self.states(), self.remote.files), (["retired"], {}))
        self.assertEqual(wanted(record(), self.remote.read_index()), [URL])


if __name__ == "__main__":
    unittest.main()
