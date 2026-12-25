import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check  # noqa: E402


class Text(unittest.TestCase):
    def test_every_neuron_of_a_sentence_is_checked_once(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "rules").mkdir()
            (root / "brain/facts").mkdir(parents=True)
            (root / "rules/speech.yaml").write_text("[]\n")
            (root / "brain/entities.yaml").write_text(
                "- {id: one, name: Alphaname, aliases: [Alphaname study]}\n- {id: two, name: Betaname}\n")
            for n in ("one", "two"):
                (root / f"brain/facts/{n}.yaml").write_text(
                    f"entity: {n}\nfacts:\n- {{id: {n}.x, status: open, claim: Crystals changed growth.}}\n")
            (root / "t.md").write_text("The Alphaname study and Betaname report that crystals changed growth.\n")
            out = io.StringIO()
            with mock.patch.object(check, "ROOT", root), contextlib.redirect_stdout(out):
                check.text([str(root / "t.md")])
            self.assertEqual([out.getvalue().count(f"open fact {n}.x") for n in ("one", "two")], [1, 1])


if __name__ == "__main__":
    unittest.main()
