from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
html = (root / "static" / "index.html").read_text(encoding="utf-8")
script = re.search(r"<script>(.*?)</script>", html, re.S)
assert script, "inline JavaScript block missing"
tmp = root / ".check.js"
tmp.write_text(script.group(1), encoding="utf-8")
result = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
tmp.unlink(missing_ok=True)
if result.returncode:
    print(result.stderr)
    raise SystemExit(result.returncode)

checks = {
    "audio enable control": 'id="btnAudioEnable"' in html,
    "audition fade bus": "AudioEngine.primeAuditionStart" in html,
    "timeline click handler": "function onTimelineClick" in html,
    "guitar asset preloader": "async prepareArrangement" in html,
    "pre-play warm-up countdown": "音频预热中" in html,
    "3.2 second look-ahead": "lookaheadSeconds: 3.2" in html,
    "80ms scheduler tick": "schedulerIntervalMs: 80" in html,
    "rolling event queue": "pendingEvents" in html,
    "lower CPU waveshaper": 'softClip.oversample = "none"' in html,
    "output headroom": "this.safetyTrim.gain.value = .32" in html,
    "static path": 'STATIC_RELATIVE_SRC = "app/static/index.html"' in (root / "app.py").read_text(encoding="utf-8"),
    "root and static copies match": (root / "index.html").read_bytes() == (root / "static" / "index.html").read_bytes(),
}
for label, ok in checks.items():
    print(("PASS" if ok else "FAIL") + " - " + label)
assert all(checks.values()), "one or more static checks failed"
print("ChordLab static checks passed.")
