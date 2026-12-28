"""
    Description :- Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
	Author :- Pranav R Sonawane
"""
SquareX = lambda No : No ** 2

def MapX(Task,Elements):
    Result = []
    
    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

def main():
    Data = list()

    Size = int(input("How many numbers you want to store : "))

    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    MData = MapX(SquareX,Data)
    print("Squares is : ",MData)

if __name__ == "__main__":
    main()