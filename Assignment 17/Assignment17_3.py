"""
    Description :- Write a program which accept one number from user and return its factorial
	Author :- Pranav R Sonawane
    Input : 5  
    Output : 120 
"""
def FactorialX(No):
    iFact = 1
    for i in range(1,No+1):
        iFact = iFact * i
    return iFact

def main():
    Value = int(input("Enter number : "))

    Ret = FactorialX(Value)
    print("Factorial of "+str(Value)+" is : ",Ret)

if __name__ == "__main__":
    main()