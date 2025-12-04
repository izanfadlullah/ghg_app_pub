# GHG Dashboard (static snapshot)

This repository is a saved/static snapshot of a dashboard page. It is not a runnable Streamlit app out of the box — `ghg_dashboard.py` contains HTML, not Python.

What I added
- `app.py` — a minimal Streamlit viewer that reads and renders the saved HTML files using `components.html`.
- `requirements.txt` — contains `streamlit` so you can install dependencies quickly.

Quick start (Windows PowerShell):
```powershell
pip install -r .\requirements.txt
streamlit run .\app.py
```

Notes
- `app.py` will attempt to render `ghg_dashboard.py` and files under `ghg_dashboard_files/`.
- If you want a true Python/Streamlit reimplementation (interactive widgets, re-created charts), ask me and I'll scaffold a minimal `app.py` that recreates selected UI pieces.

Environment checks
- Quick PowerShell checker: run the included `check_env.ps1` to verify Python and Streamlit availability:

```powershell
.\check_env.ps1
```

- Python fallback: if you prefer to run a Python script directly (or are on another OS), run:

```powershell
python .\check_env.py
```

The PowerShell script will detect `python` or the `py` launcher, print the Python version, and report whether `streamlit` is installed, with next-step guidance.
