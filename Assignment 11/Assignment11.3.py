"""
    Description :- Accepts one number and prints sum of digits.
	Author :- Pranav R Sonawane
    Input: 123
    Output: 6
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
    