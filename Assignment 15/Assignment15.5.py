"""
    Description :- Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element
	Author :- Pranav R Sonawane
"""
Maximum = lambda No1, No2 : No1 if No1 > No2 else No2

def ReduceX(Task,Elements):
    Ret = Elements[0]
    for no in Elements:
        Ret = Task(Ret,no)

    return Ret

def main():
    Data = list()
       
    Size = int(input("How many numbers you want to store : "))
    
    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    iMax = ReduceX(Maximum,Data)
    print("Maximum element is : ",iMax)

if __name__ == "__main__":
    main()