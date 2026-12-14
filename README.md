# Resume Keyword Matcher

A Python and Streamlit educational prototype for comparing resume skills against a job description.

## Features
- PDF and UTF-8 TXT upload
- Case-insensitive skill detection with regular expressions
- Matched and missing skills, percentage coverage, custom keywords
- Downloadable CSV report

## Run locally
```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed by Streamlit.

## Example
Upload sample_resume.txt and paste sample_job_description.txt into the job description field. Expected coverage: 5 of 8 skills (62.5%).

## Algorithm
Detect skills from a predefined vocabulary plus optional custom terms. Use set intersection for matched skills and set difference for missing skills. Coverage = 100 × matched / detected job skills. If no skills are detected, no score is reported.

## Tests
```
python -m unittest -v
```

## Limitations
This is keyword coverage, not an official ATS score. It does not evaluate experience, proficiency, context or synonyms. Scanned PDFs are unsupported. Resume text is processed in the running application; avoid uploading sensitive documents to public deployments. No database or paid API is used.

AI-assisted educational prototype. Review and run the code before presenting it as a demonstration of your own skills.
