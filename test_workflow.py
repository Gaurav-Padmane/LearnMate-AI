from src.chains.study_workflow import generate_study_material

if __name__ == "__main__":

    topic = "Machine Learning"

    print("\nGenerating study material...")

    result = generate_study_material(topic)

    print("\n========== EXPLANATION ==========")
    print(result["explanation"])

    print("\n========== SUMMARY ==========")
    print(result["summary"])

    print("\n========== QUIZ ==========")
    print(result["quiz"])

    print("\n========== WORKFLOW COMPLETED ==========")
    