"""
    Description :- Write a program which accept one number and display below pattern.
	Author :- Pranav R Sonawane 
    Input : 5
    Output :    * * * * *
                * * * * *
                * * * * *
                * * * * *
                * * * * * 
"""
def Display(No):
    for i in range(1,(No)+1):
        for j in range(No):
            print(" * ",end="")
        print()

def main():
    Value = int(input("Enter the value : "))

    Display(Value)

if __name__ == "__main__":
    main()