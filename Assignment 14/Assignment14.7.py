"""
    Description :- Write a lambda function which accepts one number and returns True if divisible by 5.
	Author :- Pranav R Sonawane
"""
CheckDivision = lambda No : (No % 5 == 0)

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckDivision(Value)

    if Ret == True:
        print(Ret, str(Value)+" is Divisible by 5")
    else:
        print(Ret, str(Value)+" is Not Divisible by 5")

if __name__ == "__main__":
    main()
    