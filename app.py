"""ChordLab｜写歌实验室 — Streamlit Community Cloud 入口。

前端完整保留在 static/index.html 中；这里只负责全宽嵌入、隐藏
Streamlit 的默认留白，并提供静态路径在反向代理下的可选绝对 URL 降级。
"""

from __future__ import annotations

import os
from html import escape as html_escape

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


st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"],
      [data-testid="stToolbar"], [data-testid="stDecoration"] {
        display: none !important;
      }
      [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        overflow-x: hidden !important;
      }
      .block-container {
        max-width: 100% !important;
        padding: .55rem .9rem .25rem .9rem !important;
      }
      .stMarkdown h3 {
        margin: 0 0 .1rem 0 !important;
        font-size: 1.15rem !important;
      }
      .stMarkdown p, [data-testid="stCaptionContainer"] {
        margin: 0 0 .35rem 0 !important;
      }
      iframe {
        width: 100% !important;
        display: block;
        border: 0;
      }
      @media (max-width: 700px) {
        .block-container { padding: .4rem .35rem .2rem .35rem !important; }
        .stMarkdown h3 { font-size: 1.03rem !important; }
        [data-testid="stCaptionContainer"] { font-size: .78rem !important; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("### 🎹 ChordLab｜写歌实验室")
st.caption("八小节写歌工作台：和弦、旋律、保存与导出都在下方工作区完成。")

# Web Audio is tied to the lifetime/focus of its browsing context. Opening the
# static app in a normal tab is the most reliable option when users switch
# Streamlit/host workspaces or when an embedded iframe is backgrounded.
static_src = _embed_src()
st.markdown(
    f"""
    <div style="margin:.15rem 0 .45rem;display:flex;align-items:center;gap:.55rem;flex-wrap:wrap">
      <a href="{html_escape(static_src, quote=True)}" target="_blank" rel="noopener noreferrer"
         style="display:inline-block;padding:.35rem .65rem;border:1px solid #3c6f6b;border-radius:7px;
                color:#73d9ca;text-decoration:none;font-size:.86rem">
        ↗ 在独立标签页打开 ChordLab（推荐，音频更稳定）
      </a>
      <span style="color:#8a9aaa;font-size:.78rem">
        切换浏览器标签或工作区后，若声音暂停，回到页面点击「启用声音」或「播放」即可恢复。
      </span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.components.v1.iframe(static_src, height=920, scrolling=True)
