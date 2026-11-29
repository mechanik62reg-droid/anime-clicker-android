#!/usr/bin/env python3
"""Fail-closed, idempotent v25 patch: persistent adjustable game audio volume."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    print("Usage: patch-v25-volume.py <path-to-web-index.html>", file=sys.stderr)
    raise SystemExit(2)

path = Path(sys.argv[1])
html = path.read_text(encoding="utf-8")
MARKER = "/* v25 audio-volume patch */"
complete = [
    "volume:0.7,",
    "normalizeSavedNumber(state.volume,0.7,0)",
    'id="volumeControl"',
    "gain*Math.min(1,Math.max(0,Number(state.volume)||0))",
    "state.volume=Math.min(1,Math.max(0,Number($('volumeControl').value)||0))",
    MARKER,
]
if MARKER in html:
    if not all(x in html for x in complete):
        raise ValueError("v25 marker found but patch is incomplete; refusing to modify")
    print("v25 volume patch already applied.")
    raise SystemExit(0)

def replace_once(before: str, after: str):
    global html
    count = html.count(before)
    if count != 1:
        raise ValueError(f"Expected exactly one anchor (found {count}): {before[:80]!r}")
    html = html.replace(before, after, 1)

replace_once("music:false,enemyStage:1", "music:false,volume:0.7,enemyStage:1")
replace_once(
    "state.dailyStreak=Math.floor(normalizeSavedNumber(state.dailyStreak,0));",
    "state.dailyStreak=Math.floor(normalizeSavedNumber(state.dailyStreak,0));state.volume=Math.min(1,normalizeSavedNumber(state.volume,0.7,0));",
)
replace_once(
    "g.gain.exponentialRampToValueAtTime(gain,c.currentTime+delay+.012);",
    "g.gain.exponentialRampToValueAtTime(Math.max(.0001,gain*Math.min(1,Math.max(0,Number(state.volume)||0))),c.currentTime+delay+.012);",
)
replace_once(
    '</button><button class="pill" id="adBtn">',
    '</button><label class="volume-pill" for="volumeControl" title="Громкость звука">🔊 <span id="volumeValue">70%</span><input id="volumeControl" type="range" min="0" max="1" step="0.05" value="0.7" aria-label="Громкость звука"></label><button class="pill" id="adBtn">',
)
replace_once(
    ".stats{display:grid;",
    "/* v25 audio-volume patch */\n.volume-pill{display:flex;align-items:center;gap:4px;padding:6px 8px;background:#ffffff12;border-radius:10px;color:#f7eaff;font-size:11px;white-space:nowrap}.volume-pill input{width:64px;max-width:24vw;accent-color:#ff72b6}@media(max-width:600px){.head-actions .volume-pill{min-width:0;width:100%;box-sizing:border-box;padding:6px 4px;font-size:10px}.head-actions .volume-pill input{width:42px;max-width:none}}.stats{display:grid;",
)
replace_once(
    "$('coins').textContent=fmt(state.coins);",
    "$('volumeControl').value=state.volume;$('volumeValue').textContent=Math.round(state.volume*100)+'%';$('coins').textContent=fmt(state.coins);",
)
replace_once(
    "$('resetBtn').onclick=",
    "$('volumeControl').oninput=()=>{state.volume=Math.min(1,Math.max(0,Number($('volumeControl').value)||0));$('volumeValue').textContent=Math.round(state.volume*100)+'%'};$('volumeControl').onchange=()=>save();\n$('resetBtn').onclick=",
)
path.write_text(html, encoding="utf-8")
print("Applied v25 adjustable audio-volume patch.")
