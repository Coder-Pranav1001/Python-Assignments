"""
    Description :- Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
	Author :- Pranav R Sonawane
"""
LengthX = lambda name : len(name) > 5 

def filterX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if Ret == True:
            Result.append(no)

    return Result

def main():
    Data = list()
        
    Size = int(input("How many name you want to store : "))
    
    print("Enter the name")
    for i in range(Size):
        No = input()
        Data.append(No)

    print("Data is : ",Data)

    FData = list(filterX(LengthX,Data))
    print("List is : ",FData)    

if __name__ == "__main__":
    main()