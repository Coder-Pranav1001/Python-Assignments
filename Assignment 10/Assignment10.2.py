"""
    Description :- Display sum of first N natural numbers
	Author :- Pranav R Sonawane
    Input: 5
    Output: 15
"""
def NaturalX(Value):
    iSum = 0
    for i in range(1,Value+1):
        iSum = iSum + i
    return iSum       

def main():
    print("Enter the number : ")
    No1 = int(input())

    Ret = NaturalX(No1)
    print("Summation is : ",Ret)

if __name__ == "__main__":
    main()
    