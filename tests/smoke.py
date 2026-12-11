"""Check a few supported shell behaviors in a disposable working directory."""

from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest


MINISHELL = Path(__file__).resolve().parents[1] / "minishell"


class MinishellSmokeTests(unittest.TestCase):
    def test_pipeline_redirection_expansion_and_status(self):
        with TemporaryDirectory() as workspace:
            result = subprocess.run(
                [MINISHELL],
                input=(
                    "echo hello | tr a-z A-Z\n"
                    "export CHECK=smoke\n"
                    "echo \"$CHECK with spaces\" > result.txt\n"
                    "cat < result.txt\n"
                    "cat <<EOF\nheredoc content\nEOF\n"
                    "exit 23\n"
                ),
                cwd=workspace,
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
            self.assertEqual(result.returncode, 23, result.stderr)
            output = result.stdout.splitlines()
            self.assertIn("HELLO", output)
            self.assertIn("smoke with spaces", output)
            self.assertIn("heredoc content", output)
            self.assertEqual(
                (Path(workspace) / "result.txt").read_text(encoding="utf-8"),
                "smoke with spaces\n",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
