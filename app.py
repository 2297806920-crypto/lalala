"""ChordLab｜写歌实验室 — Streamlit Community Cloud 入口。

前端完整保留在 static/index.html 中；这里只负责全宽嵌入、隐藏
Streamlit 的默认留白，并提供静态路径在反向代理下的可选绝对 URL 降级。
"""

from __future__ import annotations

import os
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

import streamlit as st
import streamlit.components.v1  # noqa: F401 — makes st.components.v1 available

st.set_page_config(
    layout="wide",
    page_title="ChordLab｜写歌实验室",
    page_icon="🎹",
)

STATIC_RELATIVE_SRC = "app/static/index.html"


def _embed_src() -> str:
    """Return the iframe URL.

    Normal path (tested locally and supported by Community Cloud):
        /app/static/index.html

    Degradation (only needed behind a proxy that drops the app prefix):
    1. Append ?absolute_static=1 to the Streamlit app URL. The URL below is
       rebuilt from Streamlit's request headers (X-Forwarded-Host/Proto).
    2. Or set CHORDLAB_STATIC_URL to the fully-qualified static HTML URL.
    """

    override = os.environ.get("CHORDLAB_STATIC_URL", "").strip()
    if override:
        return override

    try:
        force_absolute = st.query_params.get("absolute_static") in ("1", "true", "yes")
    except Exception:
        force_absolute = False

    if force_absolute:
        try:
            headers = st.context.headers
            get = getattr(headers, "get", None)
            if get:
                host = get("x-forwarded-host") or get("host")
                if host:
                    host = str(host).split(",")[0].strip()
                    proto = get("x-forwarded-proto") or get("x-forwarded-protocol")
                    if proto:
                        proto = str(proto).split(",")[0].strip()
                        return f"{proto}://{host}/{STATIC_RELATIVE_SRC}"
                    # A protocol-relative URL follows the scheme of the page
                    # itself when a proxy does not provide X-Forwarded-Proto.
                    return f"//{host}/{STATIC_RELATIVE_SRC}"
        except Exception:
            pass

    return STATIC_RELATIVE_SRC


# Use a versioned URL so an old browser/CDN cache cannot mask a frontend update.
# Keep the URL path (and origin) unchanged for local project storage.
static_src = _embed_src()
version = sha256((Path(__file__).resolve().parent / "static" / "index.html").read_bytes()).hexdigest()[:12]
parts = urlsplit(static_src)
query = dict(parse_qsl(parts.query, keep_blank_values=True))
query["v"] = version
static_src = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))

# One full-viewport iframe, with no duplicate Streamlit titles or page margins.
# The frontend remains the only scrollable workspace.
st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"],
      [data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }
      html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        margin:0 !important; padding:0 !important; overflow:hidden !important;
        background:#0c1117 !important;
      }
      .block-container, [data-testid="stMainBlockContainer"] {
        width:100% !important; max-width:none !important; padding:0 !important; margin:0 !important;
      }
      [data-testid="stVerticalBlock"] {gap:0 !important;}
      iframe {
        position:fixed !important; inset:0 !important; z-index:1000 !important;
        display:block !important; width:100vw !important; max-width:none !important;
        height:100vh !important; height:100dvh !important; max-height:none !important;
        border:0 !important; margin:0 !important; padding:0 !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)
st.components.v1.iframe(static_src, height=920, scrolling=True)
