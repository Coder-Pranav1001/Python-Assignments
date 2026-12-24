"""
    Description :- Accepts one number and prints count of digits in that number
	Author :- Pranav R Sonawane
    Input: 7521
    Output: 4
"""
def CountDigits(iNo):
    iCnt = 0
    while(iNo != 0):
        iDigit = iNo % 10
        iNo = iNo // 10
        iCnt = iCnt + 1
    return iCnt

def main():
    Value = int(input("Enter the number : "))

    Ret = CountDigits(Value)
    print("Count of digit : ",Ret)

if __name__ == "__main__":
    main()