"""
    Description :- Write a program which contains one function If number is even then it should display “Even number” otherwise display “Odd number” on console. 
	Author :- Pranav R Sonawane
    Input : 11  Output : Odd Number
    Input : 8   Output : Even Number 
"""
def ChkNum(No):
    if No % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

def main():
    Value = int(input("Enter the number : "))

    ChkNum(Value)

if __name__ == "__main__":
    main()