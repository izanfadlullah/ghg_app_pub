import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path


st.set_page_config(page_title="GHG Dashboard (static)", layout="wide")
st.title("GHG Dashboard — Static snapshot viewer")

base = Path(__file__).parent

sources = {
    "ghg_dashboard.py (HTML)": base / "ghg_dashboard.py",
    "saved_resource.html": base / "ghg_dashboard_files" / "saved_resource.html",
    "bscframe.html": base / "ghg_dashboard_files" / "bscframe.html",
}

choice = st.selectbox("Choose a source to render", list(sources.keys()))
path = sources[choice]

if not path.exists():
    st.error(f"File not found: {path}")
    st.stop()

raw = path.read_text(encoding="utf-8", errors="replace")

# Some saved files may have been captured with leading code fences (read_file previews).
if raw.lstrip().startswith("```"):
    # strip leading ``` and optional language tag lines
    parts = raw.splitlines()
    # remove first line (```...)
    if parts:
        parts = parts[1:]
    # drop trailing ``` if present
    if parts and parts[-1].strip().startswith("```"):
        parts = parts[:-1]
    raw = "\n".join(parts)

st.markdown(f"**Rendering:** `{path.relative_to(base)}`")

# Give a height control for convenience
height = st.sidebar.slider("Height (px)", min_value=300, max_value=3000, value=900, step=100)

components.html(raw, height=height, scrolling=True)

st.sidebar.markdown("---")
st.sidebar.write("If you want a runnable Streamlit app instead of the static snapshot, choose 'Convert' below and I can create a minimal Python app that recreates key UI pieces.")
