"""
    Description :- Accepts one number and prints its factors.
	Author :- Pranav R Sonawane
    Input: 12
    Output: 1 2 3 4 6 12
"""
def DislayFactors(No):
    print("Factors of "+str(No)+" are : ")
    for i in range(1,No+1):
        if(No % i == 0):
            print(i,end=" ")

def main():
    iValue = int(input("Enter the number : "))

    DislayFactors(iValue)

if __name__ == "__main__":
    main()