"""
    Description :- Write a lambda function which accepts one number and returns True if number is odd otherwise False
	Author :- Pranav R Sonawane
"""
CheckOdd = lambda No : (No % 2 != 0)

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckOdd(Value)
    if Ret == True:
        print(Ret, str(Value)+" is Odd")
    else:
        print(Ret, str(Value)+" is Even")

if __name__ == "__main__":
    main()