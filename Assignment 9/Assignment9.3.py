"""
    Description :- Display square of number 
	Author :- Pranav R Sonawane
    Input: 5
    Output: 25
""" 
def SquareX(Value):
    Num = Value * Value
    return Num
    
def main(): 
    print("Enter the number : ")
    No1 = int(input())

    Ret = SquareX(No1)
    print("Square of "+ str(No1) +" is :",Ret) 

if __name__ == "__main__":
    main()