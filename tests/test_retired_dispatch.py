"""Exact dispatch regression; no collectors, clients or network are executed."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RetiredDispatch(unittest.TestCase):
    def test_explicit_retired_request_is_rejected_without_collector(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, XDG_STATE_HOME=tmp)
            result = subprocess.run(['bash', str(ROOT / 'bin/update'), 'opencode'],
                                    env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn('retired client', result.stderr)
            self.assertFalse(list(Path(tmp).rglob('*.json')))

    def test_default_dispatch_excludes_retired_and_keeps_grok(self):
        text = (ROOT / 'bin/update').read_text()
        self.assertIn('declare -A excluded=([opencode]=1 [omp]=1)', text)
        line = next(line for line in text.splitlines() if line.startswith('for agent in grok '))
        self.assertNotIn('opencode', line)
        self.assertNotIn(' omp ', line)
        self.assertIn('grok antigravity hermes cursor devin', line)
        self.assertIn('stock_exclusions+=(--except "$agent")', text)


if __name__ == '__main__':
    unittest.main()
