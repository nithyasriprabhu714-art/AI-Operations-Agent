
from document_processor import extract_text_from_pdf
from ai_agent import analyze_document
from report_generator import generate_report

# Step 1: Read PDF
print("Reading PDF document...")
text = extract_text_from_pdf("documents/sample.pdf")

# Step 2: Analyze using Gemini
print("Analyzing document with Gemini AI...")
result = analyze_document(text)

# Step 3: Generate report
print("Generating operational report...")
report_path = generate_report(result)

print("\n========== AI ANALYSIS ==========\n")
print(result)

print("\n========== REPORT SAVED ==========")
print("Report location:", report_path)

