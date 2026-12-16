"""
    Description :- Accept two number from user and return multiplication
	Author :- Pranav R Sonawane
"""
def Multiplication(iValue1,iValue2):
    iMult = iValue1 * iValue2 # Business Logic
    return iMult

def main():
    print("Enter first number :")
    No1 = int(input())

    print("Enter second number :")
    No2 = int(input())

    Ans = Multiplication(No1,No2)
    print("Multiplication is :",Ans)

if __name__ == "__main__":
    main()