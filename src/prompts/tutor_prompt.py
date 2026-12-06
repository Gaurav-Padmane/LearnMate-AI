from src.chains.study_workflow import generate_study_material


if __name__ == "__main__":

    result = generate_study_material("Machine Learning")

    print("\n" + "=" * 50)
    print("LEARNMATE AI - STUDY MATERIAL")
    print("=" * 50)

    print("\n1. EXPLANATION")
    print(result["explanation"])

    print("\n2. SUMMARY")
    print(result["summary"])

    print("\n3. QUIZ")
    print(result["quiz"])

    print("\n" + "=" * 50)
    print("WORKFLOW COMPLETED")
    print("=" * 50)