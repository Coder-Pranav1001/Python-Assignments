"""
    Description :- Accepts one number and checks whether it is prime or not
	Author :- Pranav R Sonawane
    Input: 11
    Output: Prime Number
"""
def CheckPrime(Value):  
    for i in range(2,Value):
        if(Value % i == 0):
            return False
    return True

def main():
    No = int(input("Enter the number : "))

    Ret = CheckPrime(No)
    if(Ret == True):
        print(str(No)+" is prime number")
    else:
        print(str(No)+" is not prime number")

if __name__ == "__main__":
    main()
    