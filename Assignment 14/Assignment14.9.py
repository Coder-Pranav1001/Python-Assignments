"""
    Description :- Write a lambda function which accepts two numbers and returns multiplication
	Author :- Pranav R Sonawane
"""
MultiplicationX = lambda No1,No2 : No1 * No2

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ret = MultiplicationX(Value1,Value2)
    print("Multiplication is : ",Ret)

if __name__ == "__main__":
    main()