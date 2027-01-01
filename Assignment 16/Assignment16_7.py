"""
    Description :- Accept one number from user and returns true if number is divisible by 5 otherwise return false.  
	Author :- Pranav R Sonawane
    Input : 8   Output : False
    Input : 25  Output : True 
"""
def CheckDivision(No):
    if(No % 5 == 0):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckDivision(Value)

    if(Ret == True):
        print(Ret," Number is divisible by 5")
    else:
        print(Ret," Number is not divisible by 5")

if __name__ == "__main__":
    main()