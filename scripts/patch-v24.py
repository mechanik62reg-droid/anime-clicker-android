from pathlib import Path
import sys

path = Path(sys.argv[1])
html = path.read_text(encoding="utf-8")
MARKER = "/* v24 mission-progress patch */"

if MARKER in html:
    required = [
        "const span=Math.max(0,need-prev);",
        "const earned=state.level>=1000?span:",
        "span>0?Math.min(100,Math.max(0,earned/span*100)):100",
        "overflow-y: auto;",
    ]
    if not all(item in html for item in required):
        raise ValueError("v24 marker exists but patch is incomplete; refusing to modify")
    print("v24 mission/progress patch already applied.")
    sys.exit(0)

def replace_once(before, after):
    global html
    if html.count(before) != 1:
        raise ValueError(f"Expected exactly one source anchor: {before[:55]!r}")
    html = html.replace(before, after)

# Support both a clean v22 source and the older v24 patch from this branch.
if "prev=needed(state.level);" in html:
    replace_once("prev=needed(state.level);", """prev=state.level===1?0:needed(state.level);
const span=Math.max(0,need-prev);
const earned=state.level>=1000?span:Math.min(span,Math.max(0,state.total-prev));""")
elif "const span=need-prev;" in html:
    replace_once("const span=need-prev;", "const span=Math.max(0,need-prev);")
    replace_once("(earned/span*100)", "(span>0?Math.min(100,Math.max(0,earned/span*100)):100)")
else:
    raise ValueError("Unexpected progress source; refusing to patch unknown game HTML")

# Repair the fallback filter string: the original omitted its closing parenthesis.
filter_anchor = "||'drop-shadow(0 0 20px #ff9acb77'"
if filter_anchor in html:
    replace_once(filter_anchor, "||'drop-shadow(0 0 20px #ff9acb77)'")

# The original text/percent anchors may already be changed by the older v24 patch.
if "fmt(state.total-prev)+' / '+fmt(need-prev)" in html:
    replace_once("fmt(state.total-prev)+' / '+fmt(need-prev)", "fmt(earned)+' / '+fmt(span)")
if "Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100))" in html:
    replace_once("Math.min(100,Math.max(0,(state.total-prev)/(need-prev)*100))", "(span>0?Math.min(100,Math.max(0,earned/span*100)):100)")

if "Keep the mission heading visible while the cards scroll inside the panel." in html:
    replace_once("Keep the mission heading visible while the cards scroll inside the panel.", "v24 mission-progress patch; keep mission header visible while cards scroll.")
else:
    replace_once("</body></html>", """<style>
/* v24 mission-progress patch */
.right > .panel:last-child {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: min(88px, 36%);
  flex-basis: 32%;
}
.right > .panel:last-child .subnav {
  flex: none;
  flex-wrap: wrap;
  column-gap: 8px;
  align-items: baseline;
}
.right > .panel:last-child .missions {
  min-height: 0;
  overflow-y: auto;
  overscroll-behavior: contain;
  align-content: start;
}
</style>
</body></html>""")

path.write_text(html, encoding="utf-8")
print("Applied v24 mission/progress layout patch.")
