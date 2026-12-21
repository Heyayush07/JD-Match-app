# JD Match

A command-line tool that compares a resume with a job description using the Gemini API. It returns a match score, matched and missing skills, and suggestions as JSON.

## Setup
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env           # Windows: copy .env.example .env
     web.py
Add your key from https://aistudio.google.com/apikey to `.env`.

## Run
    python app.py samples/resume.txt samples/jd.txt

## Test
    python -m unittest discover -s tests -t .

## Notes
The score is the model's estimate, not a real ATS result. Your text is sent to Google's API, so remove private details first.
