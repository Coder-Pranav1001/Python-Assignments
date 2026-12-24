"""
    Description :- Accepts marks and displays grade
	Author :- Pranav R Sonawane
    Condition Example:
    • ≥ 75 → Distinction
    • ≥ 60 → First Class
    • ≥ 50 → Second Class
    • < 50 → Fail
"""
def DisplayGrade(Marks):
    if Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("Your grade is First Class")
    elif Marks >= 50:
        print("Your grade is Second Class")
    elif Marks < 50:
        print("You are Fail")
        print("Ghari ja aani STUDY kara")

def main():
    Value = int(input("Please Enter Your Marks : "))
    DisplayGrade(Value)

if __name__ == "__main__":
    main()