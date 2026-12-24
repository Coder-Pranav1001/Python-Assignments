"""
    Description :- Accepts one number and prints reverse of that number
	Author :- Pranav R Sonawane
    Input: 123
    Output: 321
"""
def DisplayReverse(iNo):
    iRev = 0
    while(iNo != 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10
    return iRev

def main():
    Value = int(input("Enter the number : "))

    Ret = DisplayReverse(Value)
    print("Reverse number is : ",Ret)

if __name__ == "__main__":
    main()