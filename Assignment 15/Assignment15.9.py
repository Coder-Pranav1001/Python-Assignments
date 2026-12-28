"""
    Description :- Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
	Author :- Pranav R Sonawane
"""
Multiplication = lambda No1,No2 : No1 * No2

def ReduceX(Task,Elements):
    iMult = 1

    for no in Elements:
        iMult = Task(iMult,no)
        
    return iMult

def main():
    Data = list()
        
    Size = int(input("How many numbers you want to store : "))
    
    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    RData = ReduceX(Multiplication,Data)
    print("Product of all number is : ",RData)
    
if __name__ == "__main__":
    main()