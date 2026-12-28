"""
    Description :- Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
	Author :- Pranav R Sonawane
"""
Addition = lambda A,B : A+B 

def ReduceX(Task,Elements):
    Sum = 0
    for no in Elements:
        Sum = Task(Sum,no)

    return Sum

def main():
    Data = list()
        
    Size = int(input("How many numbers you want to store : "))
    
    print("Enter the numbers")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Data is : ",Data)

    RData = ReduceX(Addition,Data)
    print("Addition is : ",RData)

if __name__ == "__main__":
    main()




