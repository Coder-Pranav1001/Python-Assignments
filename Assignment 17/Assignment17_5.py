"""
    Description :- Write a program which accept one number for user and check whether number is prime or not.  
	Author :- Pranav R Sonawane
    Input : 5 
    Output : It is Prime Number 
"""
def CheckPrime(No):
    for i in range(2,No):
        if(No % i == 0):
            return False
        
    return True

def main():
    Value = int(input("Enter the number : "))

    Ret = CheckPrime(Value)
    if(Ret == True):
        print(str(Value)+" is Prime Number")
    else:
        print(str(Value)+" is not Prime Number")

if __name__ == "__main__":
    main()