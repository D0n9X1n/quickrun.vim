"""Exercise the real Python helper; Vim commands are recorded, never run."""
from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import sys
import tempfile
import types
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pythonx"))
sys.modules["vim"] = types.ModuleType("vim")
import quickrun


class QuickrunTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="quickrun-test-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.root)
        self.commands = []
        quickrun.vim.command = self.commands.append

    def test_present_config_sets_flag_without_running_contents(self):
        (self.root / ".quickrun").write_text("fixture command\n")
        quickrun.findConfigFile(".quickrun")
        self.assertEqual(self.commands, ["let g:hasConfigFile = 1"])

    def test_missing_config_clears_flag(self):
        quickrun.findConfigFile(".quickrun")
        self.assertEqual(self.commands, ["let g:hasConfigFile = 0"])

    def test_does_not_search_parent_directories(self):
        (self.root / ".quickrun").write_text("parent fixture\n")
        child = self.root / "child"
        child.mkdir()
        os.chdir(child)
        quickrun.findConfigFile(".quickrun")
        self.assertEqual(self.commands, ["let g:hasConfigFile = 0"])

    def test_custom_config_name_is_used_for_lookup_and_execution(self):
        (self.root / ".quickrun").write_text("ignored default\n")
        (self.root / "custom.conf").write_text("custom fixture\n")
        quickrun.findConfigFile("custom.conf")
        with redirect_stdout(io.StringIO()) as output:
            quickrun.runWithConfigFile("custom.conf")
        self.assertEqual(self.commands,
                         ["let g:hasConfigFile = 1", "!custom fixture\n"])
        self.assertEqual(output.getvalue(), str(self.root / "custom.conf") + "\n")
        (self.root / "custom.conf").unlink()
        quickrun.findConfigFile("custom.conf")
        self.assertEqual(self.commands[-1], "let g:hasConfigFile = 0")

    def test_config_contents_are_passed_exactly_with_bang_prefix(self):
        for contents in ("", "fixture", "  first fixture\nsecond fixture\t\n"):
            with self.subTest(contents=contents):
                (self.root / ".quickrun").write_text(contents)
                self.commands.clear()
                with redirect_stdout(io.StringIO()) as output:
                    quickrun.runWithConfigFile(".quickrun")
                self.assertEqual(self.commands, ["!" + contents])
                self.assertEqual(output.getvalue(), str(self.root / ".quickrun") + "\n")

    def test_missing_config_read_error_propagates_without_command(self):
        with redirect_stdout(io.StringIO()):
            with self.assertRaises(FileNotFoundError):
                quickrun.runWithConfigFile(".quickrun")
        self.assertEqual(self.commands, [])

    def test_command_is_forwarded_unchanged(self):
        self.assertIsNone(quickrun.letVimRunCommand("fixture command"))
        self.assertEqual(self.commands, ["fixture command"])

    def test_exception_and_keyboard_interrupt_are_swallowed(self):
        for error in (Exception("fixture failure"), KeyboardInterrupt()):
            with self.subTest(error=type(error).__name__):
                self.commands.clear()

                def failing_command(command):
                    self.commands.append(command)
                    raise error

                quickrun.vim.command = failing_command
                self.assertIsNone(quickrun.letVimRunCommand("fixture command"))
                self.assertEqual(self.commands, ["fixture command"])


if __name__ == "__main__":
    unittest.main()
