"""
    Description :- Display multiplication table of number
	Author :- Pranav R Sonawane
    Input: 4
    Output: 4 8 12 16 20 24 28 32 36 40 
"""
def TableX(Value):
    iMult = 0
    print("Multiplication Table of ",Value)
    for i in range(Value,(Value*11),Value):
        iMult = iMult + Value
        print(iMult, end=" ")

def main():
    print("Enter the number : ")
    No1 = int(input())

    TableX(No1)

if __name__ == "__main__":
    main()