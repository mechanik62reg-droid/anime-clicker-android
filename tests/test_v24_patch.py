import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patch-v24.py"
GAME_HTML = os.environ.get("GAME_HTML")

class V24PatchTests(unittest.TestCase):
    def run_patch(self, source):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "index.html"
            p.write_text(source, encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(p)], capture_output=True, text=True)
            return result, p.read_text(encoding="utf-8")

    def test_progress_uses_level_span_and_safe_cap(self):
        source = "<script>prev=needed(state.level);fmt(state.total-prev)+' / '+fmt(need-prev);Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100))</script></body></html>"
        result, patched = self.run_patch(source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("const span=Math.max(0,need-prev);", patched)
        self.assertIn("const earned=state.level>=1000?span", patched)
        self.assertIn("fmt(earned)+' / '+fmt(span)", patched)
        self.assertIn("span>0?Math.min(100,Math.max(0,earned/span*100)):100", patched)

    def test_hero_filter_fallback_has_closing_parenthesis(self):
        source = "prev=needed(state.level);fmt(state.total-prev)+' / '+fmt(need-prev);Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100));||'drop-shadow(0 0 20px #ff9acb77'</body></html>"
        result, patched = self.run_patch(source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("||'drop-shadow(0 0 20px #ff9acb77)'", patched)

    def test_mission_panel_scroll_css_added(self):
        source = "prev=needed(state.level);fmt(state.total-prev)+' / '+fmt(need-prev);Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100));</body></html>"
        result, patched = self.run_patch(source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(".missions {", patched)
        self.assertIn("overflow-y: auto;", patched)
        self.assertIn("overscroll-behavior: contain;", patched)

    def test_patch_is_idempotent(self):
        source = "prev=needed(state.level);fmt(state.total-prev)+' / '+fmt(need-prev);Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100));</body></html>"
        first, patched = self.run_patch(source)
        self.assertEqual(first.returncode, 0, first.stderr)
        second, patched_twice = self.run_patch(patched)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(patched, patched_twice)

    def test_refuses_unexpected_source(self):
        source = "<html><body>unknown</body></html>"
        result, unchanged = self.run_patch(source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(unchanged, source)

    @unittest.skipUnless(GAME_HTML, "GAME_HTML is set in CI after patching the real source")
    def test_real_game_patch_and_inline_js_syntax(self):
        html = Path(GAME_HTML).read_text(encoding="utf-8")
        self.assertIn("const span=Math.max(0,need-prev);", html)
        self.assertIn("fmt(earned)+' / '+fmt(span)", html)
        self.assertIn("overflow-y: auto;", html)
        self.assertIn("||'drop-shadow(0 0 20px #ff9acb77)'", html)
        self.assertNotIn("state.total-prev)/(need-prev)", html)
        scripts = html.split("<script", 1)
        self.assertTrue(len(scripts) > 1, "No inline JavaScript found")
        inline = scripts[1].split(">", 1)[1].split("</script>", 1)[0]
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
            f.write(inline)
            f.flush()
            result = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

if __name__ == "__main__":
    unittest.main()
