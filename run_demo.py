from rag.ingest import ingest_documents
from agents.graph import run_chief_of_staff
from reports.report_generator import save_markdown_report, save_pdf_report

if __name__ == "__main__":
    objective = "Analyze the AI coding assistant market."
    
    print(f"Ingesting internal documents...")
    ingest_documents()

    print(f"Running Chief of Staff for objective: {objective}")
    report_content = run_chief_of_staff(objective)

    print(f"Report generated successfully. Saving reports...")
    result = run_chief_of_staff(objective)
    # Save the report in both Markdown and PDF formats
    markdown_path = save_markdown_report(report_content, filename="executive_report.md")
    pdf_path = save_pdf_report(report_content, filename="executive_report.pdf")
    
    print(f"Report saved as Markdown at: {markdown_path}")
    print(f"Report saved as PDF at: {pdf_path}")

    print("\nAI Chief of Staff Complete")
    print("--------------------------------")
    print("Objective:", result["objective"])
    print("Markdown Report Path:", markdown_path)
    print("PDF Report Path:", pdf_path)
    print("Review Notes:", result["review_notes"])
