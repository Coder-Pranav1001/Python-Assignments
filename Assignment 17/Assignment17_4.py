"""
    Description :- Write a program which accept one number form user and return addition of its factors. 
	Author :- Pranav R Sonawane
    Input : 12 
    Output : 16 (1+2+3+4+6) 
"""
def FactorsX(No):
    iFact = 0
    for i in range(1,No+1//2):
        if(No % i == 0):
            iFact = iFact + i
    return iFact

def main():
    Value = int(input("Enter the number : "))
    Ret = FactorsX(Value)
    print("Addition of factors is : ",Ret)

if __name__ == "__main__":
    main()