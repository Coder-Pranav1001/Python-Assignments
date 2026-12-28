"""
    Description :- Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.
	Author :- Pranav R Sonawane
"""
EvenX = lambda no : (no % 2 == 0)

def filterX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if Ret == True:
            Result.append(no)
            
    return Result

def main():
    Data = list()
    
    Size = int(input("How many numbers you want to store : "))
    
    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    FData = filterX(EvenX,Data)
    print("Even Elements are : ",FData)

if __name__ == "__main__":
    main()