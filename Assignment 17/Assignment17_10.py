"""
    Description :-Write a program which accept number from user and return addition of digits in that number
	Author :- Pranav R Sonawane
    Input : 5187934     Output : 37
"""
def DigitSum(iNo):
    iSum = 0
    while(iNo != 0):
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    return iSum

def main():
    Value = int(input("Enter the number : "))

    Ret = DigitSum(Value)
    print("Sum of digits is : ",Ret)

if __name__ == "__main__":
    main()