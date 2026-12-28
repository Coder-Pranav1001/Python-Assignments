"""
    Description :- Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
	Author :- Pranav R Sonawane
"""
DivisionX = lambda Value : Value % 3 == 0 and Value % 5 == 0

def filterX(Task,Element):
    Result = []

    for no in Element:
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

    FData = list(filterX(DivisionX,Data))
    print("list is : ",FData)

if __name__ == "__main__":
    main()