"""Practical 17: Eligibility checker (simplified rules for India)."""

def check(age, has_licence_test, qualification):
    return {
        "Voting": age >= 18,
        "Driving (car)": age >= 18 and has_licence_test,
        "Graduate-level job": age >= 18 and qualification == "graduate",
    }

age = int(input("Age: "))
test = input("Passed driving test? (y/n): ").lower() == "y"
qual = input("Qualification (school/graduate): ").lower()
for name, ok in check(age, test, qual).items():
    print(f"{name}: {'Eligible' if ok else 'Not eligible'}")
