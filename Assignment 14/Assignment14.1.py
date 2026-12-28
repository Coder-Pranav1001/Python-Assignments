"""
    Description :- Write a lambda function which accepts one number and returns square of that number
	Author :- Pranav R Sonawane
"""
SquareX = lambda No : No ** 2

def main():
    Value = int(input("Enter the number : "))

    Ret = SquareX(Value) 
    print("Square of "+str(Value)+" is : ",Ret)

if __name__ == "__main__":
    main()