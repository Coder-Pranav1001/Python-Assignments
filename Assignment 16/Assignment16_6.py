"""
    Description :- Write a program which accept number from user and check whether that number is positive or negative or zero. 
	Author :- Pranav R Sonawane
    Input : 11   Output : Positive Number
    Input : -8   Output : Negative Number
    Input : 0    Output : Zero  
"""
def CheckNumber(No):
    if(No == 0):
        print("Zero")
    elif(No > 0):
        print("Positive Number")
    elif(No < 0):
        print("Negative Number")

def main():
    Value = int(input("Enter the number : "))

    CheckNumber(Value)

if __name__ == "__main__":
    main()