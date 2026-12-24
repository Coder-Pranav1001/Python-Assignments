"""
    Description :- Accepts one number and checks whether it is perfect number or not
	Author :- Pranav R Sonawane
    Input: 6
    Output: Perfect Number
"""
def CheckPerfect(No):
    iSum = 0
    for i in range(1,No,1):
        if(No % i == 0):
            iSum = iSum + i
    
    if(iSum == No):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckPerfect(Value)
    if(Ret == True):
        print(str(Value)+" Is a perfect number ")
    else:
        print(str(Value)+" Is not a perfect number")

if __name__ == "__main__":
    main()
    