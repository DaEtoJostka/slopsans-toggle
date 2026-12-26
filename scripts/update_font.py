"""Fetch the latest Slop Sans, validate it, and write it into src/.

Prints changed=true/false (also to $GITHUB_OUTPUT). Fails without touching
src/ if the font looks broken or its licence text changed.
"""
import hashlib, io, json, os, pathlib, urllib.request
import uharfbuzz as hb
from fontTools.ttLib import TTFont

REPO = "context-dot-dev/slopsans"
ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCK = ROOT / "font.lock.json"
LICENCES = ("OFL.txt", "EcoGPT-LICENSE.txt")

def get(url):
    headers = {"User-Agent": "font-updater"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return r.read(20_000_000)

def check_font(data):
    assert data[:4] == b"wOF2" and len(data) < 5_000_000, "not a WOFF2 or too large"
    font = TTFont(io.BytesIO(data))
    assert font["name"].getDebugName(1) == "Slop Sans", "unexpected family name"
    cmap = font.getBestCmap()
    assert all(ord(c) in cmap for c in "AZaz09Яя"), "missing basic characters"
    out = io.BytesIO(); font.flavor = None; font.save(out)
    face = hb.Font(hb.Face(out.getvalue()))
    def shape(text, calt):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(face, buf, {"calt": calt})
        return [g.codepoint for g in buf.glyph_infos]
    flagged = lambda t: shape(t, True) != shape(t, False)
    assert flagged("Let that sink in."), "cliché is not underlined"
    assert not flagged("The cat sat on the mat."), "plain text is underlined"

def main():
    old = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    commit = json.loads(get(f"https://api.github.com/repos/{REPO}/commits/main"))["sha"]
    base = f"https://raw.githubusercontent.com/{REPO}/{commit}/dist/"
    files = {n: get(base + n) for n in ("SlopSans.woff2", *LICENCES)}
    sha = {n: hashlib.sha256(d).hexdigest() for n, d in files.items()}
    changed = sha["SlopSans.woff2"] != old.get("sha256", {}).get("SlopSans.woff2")
    for n in LICENCES:
        if old and sha[n] != old["sha256"][n]:
            raise SystemExit(f"{n} changed upstream: read it, then delete font.lock.json to accept")
    if changed:
        check_font(files["SlopSans.woff2"])
        for n, d in files.items():
            (ROOT / "src" / n).write_bytes(d)
        LOCK.write_text(json.dumps({"commit": commit, "sha256": sha}, indent=2) + "\n")
    line = f"changed={str(changed).lower()}"
    print(line, commit[:8])
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(line + "\n")

if __name__ == "__main__":
    main()
