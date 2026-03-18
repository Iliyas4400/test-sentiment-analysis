import os
import textwrap

import httpx
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
ANALYZE_ENDPOINT = f"{BACKEND_URL.rstrip('/')}/analyze"

st.set_page_config(page_title="AI Summary & Sentiment", page_icon="🧠", layout="centered")

st.title("AI Summary & Sentiment/Emoji Translator")
st.write("Paste your text below and get a 4-line summary, sentiment, and emoji highlights.")

with st.form("analyze_form"):
    user_text = st.text_area(
        "Input text",
        height=260,
        placeholder="Paste your 1–2 pages of content here...",
    )
    submit = st.form_submit_button("Analyze")

if submit:
    if not user_text.strip():
        st.error("Please paste some text before submitting.")
    else:
        with st.spinner("Analyzing..."):
            try:
                payload = {"text": user_text}
                resp = httpx.post(ANALYZE_ENDPOINT, json=payload, timeout=60)
                if resp.status_code >= 400:
                    detail = ""
                    try:
                        detail = resp.json().get("detail", "")
                    except Exception:  # noqa: BLE001
                        detail = resp.text
                    st.error(
                        f"Backend error ({resp.status_code}). "
                        f"{detail or 'Check backend logs.'}"
                    )
                    st.stop()
                data = resp.json()
            except Exception as exc:  # noqa: BLE001
                st.error(f"Request failed: {exc}")
                st.stop()

        summary = data.get("summary", "")
        sentiment = data.get("sentiment", "")
        highlights = data.get("highlights", [])

        st.subheader("Summary")
        if summary:
            # Ensure we render as 4 lines even if backend returns a single paragraph
            lines = [line.strip() for line in summary.splitlines() if line.strip()]
            if len(lines) <= 1:
                lines = textwrap.wrap(summary, width=80)[:4]
            st.write("\n".join(lines[:4]))
        else:
            st.write("No summary returned.")

        st.subheader("Sentiment")
        st.write(sentiment or "No sentiment returned.")

        st.subheader("Highlights (with emojis)")
        if highlights:
            for item in highlights:
                st.write(f"- {item}")
        else:
            st.write("No highlights returned.")

st.caption("Backend endpoint: " + ANALYZE_ENDPOINT)
