
from evaluation import evaluate_response, run_evaluation_tests


source_document = """
AI Operations Report

Department: Operations

Completed Tasks:
1. Document verification completed.
2. Customer records updated.

Pending Tasks:
1. Final quality review.
2. Management approval.
"""


test_cases = [
    {
        "answer": "The pending tasks are final quality review and management approval.",
        "source": source_document,
        "expected_keywords": [
            "final quality review",
            "management approval"
        ]
    },
    {
        "answer": "The department is Finance.",
        "source": source_document,
        "expected_keywords": ["Operations"]
    }
]


print("STARTING AI RESPONSE EVALUATION\n")

results = run_evaluation_tests(test_cases)

for result in results:

    print(f"TEST CASE {result['test_case']}")

    evaluation = result["evaluation"]

    print("Status:", evaluation["status"])
    print("Relevance Score:", evaluation["relevance_score"])
    print("Grounding Score:", evaluation["grounding_score"])
    print("Keyword Coverage:", evaluation["keyword_coverage"])

    print("Warnings:")

    for warning in evaluation["warnings"]:
        print("-", warning)

    print("-" * 45)


print("\nEVALUATION TESTING COMPLETED")
