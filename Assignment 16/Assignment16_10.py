"""
    Description :- Write a program which accept name from user and display length of its name
	Author :- Pranav R Sonawane
    Input : Marvellous  Output : 10 
"""
def CountString(Name):
    Count = 0
    for i in range(0,len(Name)+1):
        Count = i
    return Count

def main():
    Value = input("Enter the name : ")
    
    Ret = CountString(Value)
    print("Length of name is : ",Ret)

if __name__ == "__main__":
    main()