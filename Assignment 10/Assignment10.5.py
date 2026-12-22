"""
    Description :- Display Odd Number
	Author :- Pranav R Sonawane
    Input: 10
    Output: 1 3 5 7 9
"""


def DisplayOdd(Value):
    for i in range(1,Value+1):
        if(i % 2 != 0):
            print(i,end=" ")

def main():
    print("Enter the number : ")
    No1 = int(input())

    DisplayOdd(No1)

if __name__ == "__main__":
    main()
    