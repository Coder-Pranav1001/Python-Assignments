"""
    Description :-Write a program which accept number from user and return number of digits in that number
	Author :- Pranav R Sonawane
    Input : 5187934     Output : 7 
"""
def CountDigit(No):
    iCnt = 0
    while(No != 0):
        iDigit = No % 10
        No = No // 10
        iCnt = iCnt + 1    
    return iCnt 

def main():
    Value = int(input("Enter the number : "))

    Ret = CountDigit(Value) 
    print(Ret)

if __name__ == "__main__":
    main()