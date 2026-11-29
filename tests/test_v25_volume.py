import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patch-v25-volume.py"
GAME_HTML = os.environ.get("GAME_HTML")

class V25VolumePatchTests(unittest.TestCase):
    def run_patch(self, source):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.html"
            path.write_text(source, encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)
            return result, path.read_text(encoding="utf-8")

    def fixture(self):
        return ("<style>.stats{display:grid;}</style>"
                "<script>let state={music:false,enemyStage:1};"
                "function load(){state.dailyStreak=Math.floor(normalizeSavedNumber(state.dailyStreak,0));}"
                "function tone(freq,dur=.12,type='sine',gain=.045,delay=0,slide=0){"
                "g.gain.exponentialRampToValueAtTime(gain,c.currentTime+delay+.012);}"
                "function renderTop(){$('coins').textContent=fmt(state.coins);}"
                "$('musicBtn').onclick=()=>{};$('resetBtn').onclick=()=>{};"
                "</script><header><button id=musicBtn></button></button><button class=\"pill\" id=\"adBtn\"></button></header>"
                "<body></body></html>")

    def test_volume_control_is_inserted_and_accessible(self):
        result, patched = self.run_patch(self.fixture())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('id="volumeControl"', patched)
        self.assertIn('aria-label="Громкость звука"', patched)
        self.assertIn('id="volumeValue"', patched)

    def test_volume_defaults_and_legacy_save_normalization(self):
        result, patched = self.run_patch(self.fixture())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('music:false,volume:0.7,enemyStage:1', patched)
        self.assertIn('state.volume=Math.min(1,normalizeSavedNumber(state.volume,0.7,0))', patched)

    def test_audio_gain_scaled_by_volume_and_clamped(self):
        result, patched = self.run_patch(self.fixture())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('gain*Math.min(1,Math.max(0,Number(state.volume)||0))', patched)

    def test_input_updates_volume_and_persists_on_change(self):
        result, patched = self.run_patch(self.fixture())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("$('volumeControl').oninput=", patched)
        self.assertIn("$('volumeControl').onchange=()=>save()", patched)
        self.assertIn("Math.round(state.volume*100)+'%'", patched)

    def test_patch_is_idempotent(self):
        first, patched = self.run_patch(self.fixture())
        self.assertEqual(first.returncode, 0, first.stderr)
        second, patched_twice = self.run_patch(patched)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(patched, patched_twice)

    def test_refuses_unknown_source(self):
        source = '<html><body>unknown</body></html>'
        result, unchanged = self.run_patch(source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(unchanged, source)

    @unittest.skipUnless(GAME_HTML, "GAME_HTML points to extracted APK HTML for integration check")
    def test_real_game_patch_and_inline_javascript_syntax(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.html"
            path.write_text(Path(GAME_HTML).read_text(encoding="utf-8"), encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            patched = path.read_text(encoding="utf-8")
            for marker in ['id="volumeControl"', 'state.volume=Math.min(1,normalizeSavedNumber(state.volume,0.7,0))', 'gain*Math.min(1,Math.max(0,Number(state.volume)||0))']:
                self.assertIn(marker, patched)
            inline = patched.split('<script', 1)[1].split('>', 1)[1].split('</script>', 1)[0]
            jsfile = Path(tmp) / "inline.js"
            jsfile.write_text(inline, encoding="utf-8")
            check = subprocess.run(["node", "--check", str(jsfile)], capture_output=True, text=True)
            self.assertEqual(check.returncode, 0, check.stderr)

if __name__ == '__main__':
    unittest.main()
