(empty)
# siega

This workspace contains an existing HTML file (`taskl.html`) and a small Streamlit wrapper (`app.py`) that previews it without modifying the original HTML.

How it works

- `app.py` embeds the full contents of `taskl.html` inside the Streamlit app using an iframe provided by `components.html`. It also shows buttons to open the standalone HTML in your default browser and to download the file.

Run locally (Windows PowerShell)

1. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start the Streamlit app:

```powershell
streamlit run app.py
```

Notes

- The app reads `taskl.html` from the same folder as `app.py`. It does not modify the HTML file.
- If you want the standalone HTML to be served over HTTP (instead of opening a file:// URL), run a simple static server and open its URL; Streamlit's "Open in browser" button opens the local file directly.

