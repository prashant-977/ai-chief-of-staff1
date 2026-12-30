async function runAgent() {
  const objective = document.getElementById("objective").value;
  const status = document.getElementById("status");
  const report = document.getElementById("report");

  status.textContent = "Running agents...";
  report.textContent = "";

  try {
    const response = await fetch("http://127.0.0.1:8000/run", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ objective })
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || `Request failed with status ${response.status}`);
    }

    status.textContent = JSON.stringify({
      plan: data.plan,
      review_notes: data.review_notes,
      markdown_report: data.markdown_report,
      pdf_report: data.pdf_report
    }, null, 2);

    report.textContent = data.final_report || "No final report was returned.";
  } catch (error) {
    status.textContent = `Error: ${error.message}`;
    report.textContent = "";
  }
}
