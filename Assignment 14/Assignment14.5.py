"""
    Description :- Write a lambda function which accepts one number and returns True if number is even otherwise False
	Author :- Pranav R Sonawane
"""
CheckEven = lambda No : (No % 2 == 0)

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckEven(Value)
    if Ret == True:
        print(Ret, str(Value)+" is Even")
    else:
        print(Ret, str(Value)+" is Odd")

if __name__ == "__main__":
    main()