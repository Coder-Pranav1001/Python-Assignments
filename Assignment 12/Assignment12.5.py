"""
    Description :- Accepts one number and prints that many numbers in reverse order
	Author :- Pranav R Sonawane
    Input: 5
    Output: 5 4 3 2 1
"""
def NumberX(No):
    for i in range(No,0,-1):
        print(i,end=" ")

def main():
    Value = int(input("Enter the number : "))

    NumberX(Value)

if __name__ == "__main__":
    main()