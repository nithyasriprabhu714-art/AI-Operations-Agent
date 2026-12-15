
from agent_tools import run_agent

sample_document = """
AI Operations Report

Department: Operations
Date: 12-12-2026

Completed Tasks:
1. Document verification completed.
2. Customer records updated.

Pending Tasks:
1. Final quality review.
2. Management approval.
"""

print("Starting AI Operations Agent...")

try:
    result = run_agent(sample_document)

    print("\nAGENT EXECUTION SUCCESSFUL")

    print("\nSelected Tools:")
    print(result["plan"]["tools"])

    print("\nExecution Results:")
    print(result["results"])

    print("\nGenerated Report:")
    print(result["report"])

    print("\nReport Location:")
    print(result["report_path"])

except Exception as error:
    print("\nAGENT EXECUTION FAILED:")
    print(error)
