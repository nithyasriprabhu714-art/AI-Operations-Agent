
from datetime import datetime
import os


def generate_report(ai_analysis):

    os.makedirs("outputs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"outputs/operations_report_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("AI OPERATIONS REPORT\n")
        file.write("=" * 50 + "\n\n")
        file.write(ai_analysis)

    return filename
