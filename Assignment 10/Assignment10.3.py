"""
    Description :- Display factorial
	Author :- Pranav R Sonawane
    Input: 5
    Output: 120
"""
def FactorialX(Value):
    iMult = 1
    for i in range(1,Value+1):
        iMult = iMult * i
    return iMult

def main():
    print("Enter the number : ")
    No1 = int(input())

    Ret = FactorialX(No1)
    print("Factorial of "+str(No1)+" is : ",Ret)

if __name__ == "__main__":
    main()