"""
    Description :- Write a lambda function using filter() which accepts a list of numbers and returns the count of even number
	Author :- Pranav R Sonawane
"""
EvenX = lambda Num : Num % 2 == 0

def FilterX(Task, Elements):
    Result = []

    for no in  Elements:
        Ret = EvenX(no)
        if(Ret == True):
            Result.append(no)

    return len(Result)

def main():
    Data = list()
        
    Size = int(input("How many numbers you want to store : "))
    
    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    FData = FilterX(EvenX,Data)
    print("Count of even numbers : ",FData)

if __name__ == "__main__":
    main()