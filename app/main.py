from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import TaskRequest
from agents.graph import run_chief_of_staff
from reports.report_generator import save_markdown_report, save_pdf_report

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to the AI Chief of Staff API!"} 


@app.post("/run")
def run_task(request: TaskRequest):
    result = run_chief_of_staff(request.objective)
    final_report = result["final_report"]

    # Save reports
    markdown_report_path = save_markdown_report(final_report)
    pdf_report_path = save_pdf_report(final_report)

    return {
        "objective": result["objective"],
        "plan": result["plan"],
        "review_notes": result["review_notes"],
        "final_report": final_report,
        "markdown_report": markdown_report_path,
        "pdf_report": pdf_report_path
    }