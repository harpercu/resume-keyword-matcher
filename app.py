import io
import pandas as pd
import streamlit as st
from pypdf import PdfReader
from matcher import analyze, SKILLS

st.set_page_config(page_title="Resume Keyword Matcher", page_icon="📄")
st.title("Resume Keyword Matcher")
st.write("Compare your resume with a job description using skill keywords.")
st.caption("Keyword coverage only — not an official ATS score.")
uploaded = st.file_uploader("Upload resume", type=["pdf", "txt"])
description = st.text_area("Job description", height=200)
extra = st.text_input("Additional skills to detect (comma separated)")
if st.button("Analyze resume", type="primary"):
    if uploaded is None or not description.strip():
        st.warning("Upload a resume and enter a job description.")
    else:
        try:
            data = uploaded.getvalue()
            if uploaded.name.lower().endswith(".pdf"):
                resume = "\n".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages)
            else:
                resume = data.decode("utf-8-sig")
            if not resume.strip():
                st.warning("No readable text found. Scanned PDFs require OCR, which is not supported.")
            else:
                skills = tuple(dict.fromkeys([*SKILLS, *(s.strip() for s in extra.split(",") if s.strip())]))
                result = analyze(resume, description, skills)
                if result["score"] is None:
                    st.warning("No known skills detected in the job description. Add custom skills above.")
                else:
                    st.metric("Keyword match", f'{result["score"]}%')
                    st.progress(result["score"] / 100)
                    a, b = st.columns(2)
                    a.metric("Matched", len(result["matched"]))
                    b.metric("Missing", len(result["missing"]))
                    st.subheader("Matched skills")
                    st.write(", ".join(result["matched"]) or "None")
                    st.subheader("Missing skills")
                    st.write(", ".join(result["missing"]) or "None")
                    st.info("Add missing skills only if you genuinely possess them. Review the job description manually.")
                    rows = [{"Skill": s, "Status": status} for status, key in [("Matched", "matched"), ("Missing", "missing")] for s in result[key]]
                    report = pd.DataFrame(rows)
                    st.dataframe(report, hide_index=True)
                    st.download_button("Download CSV report", report.to_csv(index=False), "keyword_report.csv", "text/csv")
        except Exception:
            st.error("Unable to read this file. Try an unencrypted, text-based PDF or UTF-8 TXT file.")
