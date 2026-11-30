from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
a = (root / "index.html").read_bytes()
b = (root / "static" / "index.html").read_bytes()
print("root index.html :", len(a), sha256(a).hexdigest())
print("static index.html:", len(b), sha256(b).hexdigest())
assert a == b, "Frontend files differ"
assert b"mixBuffer" in b and b"scheduleOfflineRender" in b, "Expected Audio V4 code not found"
print("OK: standalone and Streamlit frontends are identical and contain Audio V4.")
