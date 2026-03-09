from fastapi import FastAPI, UploadFile, File
from core.settings import settings
from services.file_storage import save_uploaded_file
from services.resume_parser import extract_resume_text
from orchestration.crew_runner import run_career_analysis

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Multi-Agent AI Career Workflow System",
)


@app.get("/")
def root():
    return {
        "message": "Multi-Agent AI Workflow API Running",
        "framework_mode": settings.AGENT_FRAMEWORK
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)

    resume_text = extract_resume_text(file_path)

    analysis = run_career_analysis(resume_text)

    return {
        "status": "success",
        "filename": file.filename,
        "skills_analysis": analysis["skills_analysis"],
        "skill_gap": analysis["skill_gap"],
        "roadmap": analysis["roadmap"],
        "market_analysis": analysis["market_analysis"]
    }