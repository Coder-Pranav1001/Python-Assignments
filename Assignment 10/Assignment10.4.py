"""
    Description :- Display Even Number
	Author :- Pranav R Sonawane
    Input: 10
    Output: 2 4 6 8 10
"""
def DisplayEven(Value):
    for i in range(1,Value+1):
        if(i % 2 == 0):
            print(i,end=" ")

def main():
    print("Enter the number : ")
    No1 = int(input())

    DisplayEven(No1)

if __name__ == "__main__":
    main()
    