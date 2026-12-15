
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def analyze_document(document_text):

    if not API_KEY:
        raise ValueError("Gemini API key not found in .env file")

    client = genai.Client(api_key=API_KEY)

    prompt = f"""
You are an intelligent AI Operations Assistant.

Analyze the operational document carefully.

Your tasks:

1. EXECUTIVE SUMMARY
   - Give a clear summary of the document.

2. TASK DETECTION
   - Identify all tasks mentioned.
   - Separate completed tasks and pending tasks.
   - Do not invent tasks.

3. TASK PRIORITY DETECTION
   Classify each task as:
   - High
   - Medium
   - Low
   - Not specified

   Use the urgency, deadlines and importance stated in
   the document. Do not assume a priority without evidence.

4. TASK ANALYSIS TABLE

   Create a Markdown table with these columns:
   - Task Name
   - Status
   - Priority
   - Deadline

   Use "Not specified" when information is unavailable.

5. DEADLINE DETECTION
   - Identify all mentioned deadlines.
   - Highlight upcoming deadlines when dates are clear.
   - Never invent dates.

6. IMPORTANT OBSERVATIONS
   - Identify delays, risks and incomplete work.

7. RECOMMENDED NEXT ACTIONS
   - Suggest practical actions to improve operations.
   - Prioritize urgent pending tasks.

IMPORTANT:
- Use only information supported by the document.
- Do not invent facts, tasks or deadlines.
- Keep the analysis professional and easy to understand.

DOCUMENT:

{document_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
