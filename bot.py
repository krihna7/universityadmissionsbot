"""
University Admissions Bot (Demo Version)
ScaleDown Challenge Project

This is a simple command-line based chatbot that demonstrates
the core idea of personalized university admission guidance.
"""

def greet_user():
    print("🎓 Welcome to the University Admissions Bot!")
    print("I can help you explore universities and courses based on your profile.\n")

def get_student_profile():
    name = input("Enter your name: ")
    interest = input("Preferred field of study (e.g., Engineering, Medicine, Arts): ")
    score = input("Entrance exam score / percentage: ")

    return {
        "name": name,
        "interest": interest,
        "score": score
    }

def recommend_university(profile):
    print("\n📌 Personalized Recommendation")
    print(f"Hello {profile['name']} 👋")

    if profile["interest"].lower() == "engineering":
        print("Suggested universities:")
        print("- IITs / NITs")
        print("- State Technical Universities")
    elif profile["interest"].lower() == "medicine":
        print("Suggested universities:")
        print("- AIIMS")
        print("- Government Medical Colleges")
    else:
        print("Suggested universities:")
        print("- Central Universities")
        print("- Private Universities")

    print("\n⚠️ Note: This is a demo recommendation for the ScaleDown Challenge.")

def main():
    greet_user()
    profile = get_student_profile()
    recommend_university(profile)

if __name__ == "__main__":
    main()
