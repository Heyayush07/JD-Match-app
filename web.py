"""Browser interface for JD Match."""
import os

from dotenv import load_dotenv
from flask import Flask, render_template_string, request
from pypdf import PdfReader

from app import analyze

load_dotenv()
os.environ.setdefault("GEMINI_MODEL", "gemini-3.5-flash-lite")
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>JD Match</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,800&display=swap" rel="stylesheet">
<style>
:root{--ink:#14213d;--blue:#2f43d0;--paper:#fff;--bg:#e9ecfb;--yes:#c8f26a;--no:#ffc4d1}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Bricolage Grotesque",system-ui,sans-serif}
header{background:var(--blue);color:#fff;padding:36px 20px 90px}
header div,main{max-width:900px;margin:auto}
h1{font-size:clamp(2.2rem,6vw,3.6rem);font-weight:800;line-height:1.05;margin:0 0 8px}
main{padding:0 20px 40px;margin-top:-60px}
form,.result{background:var(--paper);border:2px solid var(--ink);border-radius:14px;padding:24px;box-shadow:7px 7px 0 var(--ink);margin-bottom:28px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin-bottom:18px}
label{display:block;font-weight:800;margin-bottom:8px}
input[type=file],textarea{width:100%;border:2px dashed #9aa4d8;border-radius:10px;padding:14px;font:inherit}
textarea{height:210px;border-style:solid;resize:vertical}
button{background:var(--yes);color:var(--ink);border:2px solid var(--ink);border-radius:10px;padding:12px 28px;font:800 1rem inherit;cursor:pointer}
:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.score{font-size:4.5rem;font-weight:800;line-height:1}
progress{width:100%;height:16px;accent-color:var(--blue)}
.tag{display:inline-block;padding:3px 12px;border-radius:6px;margin:0 6px 8px 0}
.yes{background:var(--yes)}.no{background:var(--no)}
</style></head><body>
<header><div><h1>Does your resume fit the job?</h1><p>Upload your resume, paste the job description, and see what matches and what is missing.</p></div></header>
<main>
<form method="post" enctype="multipart/form-data">
<div class="cols">
<div><label for="pdf">Resume (PDF)</label><input id="pdf" type="file" name="pdf" accept=".pdf" required><p>Up to 5 MB. Its text is sent to Google's Gemini API.</p></div>
<div><label for="jd">Job description</label><textarea id="jd" name="jd" required>{{ jd }}</textarea></div>
</div>
<button>Check my match</button>
</form>
{% if error %}<div class="result" role="alert">{{ error }}</div>{% endif %}
{% if result %}
<div class="result">
<div class="score">{{ result.match_score }}<small>/100</small></div>
<progress max="100" value="{{ result.match_score }}"></progress>
<h2>Matched skills</h2>{% for s in result.matched_skills %}<span class="tag yes">{{ s }}</span>{% endfor %}
<h2>Missing skills</h2>{% for s in result.missing_skills %}<span class="tag no">{{ s }}</span>{% endfor %}
<h2>What to improve</h2><ul>{% for s in result.suggestions %}<li>{{ s }}</li>{% endfor %}</ul>
</div>
{% endif %}
</main></body></html>"""


def pdf_text(file):
    return "\n".join(page.extract_text() or "" for page in PdfReader(file).pages).strip()


@app.route("/", methods=["GET", "POST"])
def home():
    jd = request.form.get("jd", "")
    result = error = None
    if request.method == "POST":
        try:
            resume = pdf_text(request.files["pdf"])
            if not resume:
                error = "No text found in this PDF. Export it from Word or Docs, not as a scanned image."
            else:
                result = analyze(resume, jd)
        except Exception:
            app.logger.exception("Analysis failed")
            error = "Could not analyze this. Check that the file is a PDF, then see the terminal for details."
    return render_template_string(PAGE, jd=jd, result=result, error=error)


if __name__ == "__main__":
    app.run()
