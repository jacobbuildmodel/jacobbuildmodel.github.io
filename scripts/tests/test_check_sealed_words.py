"""A sealed word that changes must fail, and a sentence nobody sealed must fail."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_sealed_words import USE, filled, flat, problems  # noqa: E402

FILES = {
    "r/a/T.md": 'Result sentence:\n"Prices [rose|fell] by\n[W] per cent. The title covers five launches."\nNot scored text.',
    "r/b/h.txt": "TITLE: x\nRESULT: Prices rose by 0.26 per cent.\nT2: The title covers five launches.\n",
}
RAW = "Prices [[rose]] by [[0.26]] per cent. The title covers five launches."


def entry(raw, **more):
    return dict({"wording": "r/a/T.md", "filled": "r/b/h.txt", "md5": hashlib.md5(filled(flat(raw)).encode()).hexdigest()}, **more)


class Sealed(unittest.TestCase):
    def run_on(self, raw, e=None):
        return problems("p", raw, e or entry(raw), FILES.__getitem__)

    def test_true_text_passes(self):
        self.assertEqual(self.run_on(RAW), [])

    def test_changed_word_fails_the_md5(self):
        self.assertIn("md5", self.run_on(RAW.replace("covers", "includes"), entry(RAW))[0])

    def test_changed_word_and_md5_still_fails(self):
        self.assertTrue(self.run_on(RAW.replace("covers", "includes")))

    def test_changed_number_and_md5_still_fails(self):
        self.assertTrue(self.run_on(RAW.replace("0.26", "0.36")))

    def test_sealed_word_shown_as_filled_later_fails(self):
        self.assertTrue(self.run_on(RAW.replace("five", "[[five]]")))

    def test_quote_must_be_in_the_file(self):
        self.assertEqual(self.run_on("Not scored text."), [])
        self.assertTrue(self.run_on("Not scored words."))

    def test_missing_entry_fails(self):
        self.assertTrue(problems("p", RAW, None, FILES.__getitem__))

    def test_shortcode_is_found(self):
        self.assertEqual(USE.findall('{{< sealed id="x" >}}\nA b.\n{{< /sealed >}}'), [("x", "\nA b.\n")])


if __name__ == "__main__":
    unittest.main()
