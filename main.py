from models import Resume
from analyser import analyze_resume
from fastapi import FastAPI

app = FastAPI()

@app.post("/analyser")
def analyser(resume : Resume):
    result = analyze_resume(resume.content)
    return result
