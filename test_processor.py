
from document_processor import process_document
from io import BytesIO

print("Testing document intelligence pipeline...")

try:
    with open("documents/sample.pdf", "rb") as file:
        uploaded_file = BytesIO(file.read())
        uploaded_file.name = "sample.pdf"

        result = process_document(uploaded_file)

    print("\nDOCUMENT PROCESSING SUCCESSFUL")

    print("\nMetadata:")
    for key, value in result["metadata"].items():
        print(f"{key}: {value}")

    print("\nCharacter count:", result["character_count"])
    print("Word count:", result["word_count"])
    print("Status:", result["status"])

except Exception as error:
    print("\nTEST FAILED:", error)

