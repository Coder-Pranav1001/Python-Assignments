"""
    Description :- Accepts one number and checks whether it is palindrome or not
	Author :- Pranav R Sonawane
    Input: 121
    Output: Palindrome
"""
def CheckPalindrome(No1):
    No2 = No1
    iRev = 0
    while(No1 != 0):
        iDigit = No1 % 10
        iRev = (iRev * 10) + iDigit
        No1 = No1 // 10
    
    if(No2 == iRev):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckPalindrome(Value)

    if(Ret == True):
        print(str(Value)+" is palindrome number")
    else:
        print(str(Value)+" is not palindrome number") 

if __name__ == "__main__":
    main()
