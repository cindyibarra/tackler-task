import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import webbrowser


st.set_page_config(page_title="Task Tackler Preview", layout="wide")

HTML_PATH = Path(__file__).parent / "taskl.html"

st.title("Task Tackler — Preview")

st.write("This app embeds your existing `taskl.html` without modifying it. Use the actions to open or download the original file.")

col1, col2 = st.columns([3, 1])

with col2:
    st.header("Actions")
    if HTML_PATH.exists():
        if st.button("Open standalone HTML in browser"):
            # Open the local file in the default browser (works for local development)
            webbrowser.open(HTML_PATH.as_uri())

        st.download_button(
            label="Download HTML file",
            data=HTML_PATH.read_bytes(),
            file_name="taskl.html",
            mime="text/html",
        )

        st.write("File:")
        st.code(str(HTML_PATH))
    else:
        st.error(f"Cannot find {HTML_PATH}. Make sure `taskl.html` is in the same folder as `app.py`.")

with col1:
    st.subheader("In-app preview")
    if HTML_PATH.exists():
        html = HTML_PATH.read_text(encoding="utf-8")
        # Embed the full HTML. scripts and styles will run inside the iframe created by components.html
        components.html(html, height=900, scrolling=True)
    else:
        st.warning("`taskl.html` not found. Place the file next to `app.py` and reload this page.")
