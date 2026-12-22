"""
    Description :- Check whether number is divisible by 3 or 5
	Author :- Pranav R Sonawane
    Input: 15
    Output: Divisible by 3 and 5 
"""
def ChkDivision(Value):
    if(Value <= 0):
        return False
    
    if((Value % 3 == 0)and(Value % 5 == 0)):
        return True
    else:
        return False

def main():
    print("Enter the number :")
    No1 = int(input())

    Ret = ChkDivision(No1)
    if(Ret == True):
        print(str(No1)+" is Divisible by 3 and 5")
    else:
        print(str(No1)+" is Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()

