# JD Match

Compares a resume with a job description using the Gemini API and returns a match score, matched and missing skills, and suggestions.

## Setup

```
python -m venv .venv
.venv\Scripts\activate        # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env        # Mac/Linux: cp .env.example .env
```

Add your key from https://aistudio.google.com/apikey to `.env`.

## Web app

```
python web.py
```

Open http://127.0.0.1:5000, upload a resume PDF and paste the job description.

## Command line

```
python app.py samples/resume.txt samples/jd.txt
```

## Tests

```
python -m unittest discover -s tests -t .
```

## Notes

The score is the model's estimate, not a real ATS result.  text is sent to Google's API, so remove private details first.