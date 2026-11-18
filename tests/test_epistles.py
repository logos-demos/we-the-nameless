"""Exercise full/subset epistle discovery without compiling any book."""
import importlib.machinery
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bin"))
loader = importlib.machinery.SourceFileLoader("epistle_subset", str(ROOT / "bin/book-subset"))
spec = importlib.util.spec_from_loader(loader.name, loader)
subset = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = subset
loader.exec_module(subset)


class EpistlesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_lua_lists_each_immediate_directory(self):
        directory = self.root / "10-epistles"
        (directory / "1-preparations" / "nested").mkdir(parents=True)
        (directory / "1-jephesians").mkdir()
        (directory / "1-jephesians" / "01.tex").write_text("Manuscript")
        (directory / "README.md").write_text("Not a collection.")
        script = self.root / "check.lua"
        script.write_text(
            f'local e = dofile("{ROOT}/bin/epistles.lua")\n'
            'tex = {sprint = function(s) print(s) end}\n'
            'e.directory_entries("10-epistles", "EpistlePlaceholderSection")\n'
        )
        result = subprocess.run(
            ["texlua", str(script)], cwd=self.root, check=True, text=True, capture_output=True
        )
        self.assertEqual(result.stdout.splitlines(), [
            r"\EpistlePlaceholderSection{1-jephesians}{1 Jephesians}",
            r"\EpistlePlaceholderSection{1-preparations}{1 Preparations}",
        ])

    def test_dudetheyreontome_subset_keeps_contents_without_epistle_text(self):
        subset.build_target("dudetheyreontome", self.root)
        entrypoint = (self.root / "10-dudetheyreontome.tex").read_text()
        body = entrypoint.split(r"\begin{document}", 1)[1]
        self.assertEqual(body.count(r"\EpistlesPlaceholder"), 1)
        self.assertNotIn(r"\EpistleBook", body)
        self.assertFalse((self.root / "chapters/10-epistles").exists())

    def test_editorial_comments_and_mixed_blocks_survive_subset_parsing(self):
        source = self.root / "mixed.tex"
        text = (
            "% Always use \\Verse here; \\Sentence elsewhere.\n"
            "\\Chapter{1}\n"
            "\\Verse{7}{original}{English}{Fixed source number.}\n"
            "% source: 2 Esdras 14:22\n"
            "\\Sentence{original}{English}{A {nested} comment.}\n"
            "\\Chapter{2}\n"
            "\\Sentence{}{}{Next chapter.}\n"
        )
        source.write_text(text)
        target = subset.Target("dudetheyreontome", "Dudetheyreontome", "test")
        result, count, chapter = subset.transform_chapter(
            source, target, "10-epistles/1-jephesians/01"
        )
        self.assertEqual(result, text)
        self.assertEqual(count, 3)
        self.assertEqual(chapter, "1")


if __name__ == "__main__":
    unittest.main()
